#!/usr/bin/env python3
"""Afrikaanse, plaaslike DAW-pluginbestuurder. Python 3.10+; geen derdeparty-modules."""
import argparse
import csv
import ctypes
import hashlib
import html
import json
import os
import platform
import plistlib
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
import time
import uuid
from datetime import datetime
from pathlib import Path, PurePosixPath
from typing import Any, Iterator

class ConfigurationManager:
    """Lees opsionele JSON; veilige verstekke werk sonder enige konfigurasie."""

    def __init__(self, path: Path | None = None) -> None:
        self.home = Path.home()
        self.platform = platform.system()
        self.data: dict[str, Any] = {
            "language": "af", "startup_action": "menu", "scan_default_locations": True,
            "scan_external_volumes": True, "additional_scan_paths": [],
            "backup_locations": [str(self.home / "Downloads")],
            "backup_format": "7z", "verify_backup": True, "safe_mode": True,
            "dry_run": True, "use_colors": True, "use_emojis": True,
            "report_formats": ["html", "csv", "json", "markdown"],
        }
        if self.platform == "Darwin":
            self.data["backup_locations"].insert(0, "/Volumes/data1/backups")
        self.path = path or Path(__file__).with_name("config.json")
        if self.path.is_file():
            incoming = json.loads(self.path.read_text(encoding="utf-8"))
            if not isinstance(incoming, dict):
                raise ValueError("Konfigurasie moet 'n JSON-objek wees.")
            self.data.update(incoming)
        for key in ("additional_scan_paths", "backup_locations", "report_formats"):
            if not isinstance(self.data[key], list) or not all(isinstance(s, str) for s in self.data[key]):
                raise ValueError(f"Ongeldige lys: {key}")
        # Veiligheidsinvariante is nie afskakelbaar via JSON nie.
        self.data.update({"safe_mode": True, "verify_backup": True, "backup_format": "7z"})

class TerminalUI:
    """Kleurvolle uitvoer wat ook na 'n gewone tekslog kan gaan."""

    def __init__(self, config: ConfigurationManager) -> None:
        self.color = bool(config.data["use_colors"] and sys.stdout.isatty() and not os.getenv("NO_COLOR"))
        self.emoji = bool(config.data["use_emojis"])

    def say(self, text: str, color: str = "0") -> None:
        """Druk 'n boodskap; verwyder terminale beheerkodes uit lêername."""
        safe = "".join(c if c in "\n\t" or ord(c) >= 32 and ord(c) != 127 else "?" for c in text)
        print(f"\033[{color}m{safe}\033[0m" if self.color else safe, flush=True)

    def confirm(self, prompt: str, phrase: str) -> bool:
        """Vereis 'n eksplisiete presiese bevestiging vir enige skryfaksie."""
        if not sys.stdin.isatty():
            return False
        return input(f"{prompt}\nTik {phrase}: ").strip() == phrase

    def menu(self) -> None:
        """Toon die volledige Afrikaanse hoofspyskaart."""
        items = [
            ("🔎", "01", "Skandeer alle pluginliggings"), ("📁", "02", "Skandeer spesifieke gids"),
            ("📋", "03", "Wys duplikaatplugins"), ("☑️", "04", "Kies individuele plugins"),
            ("✅", "05", "Kies alle presiese duplikate"), ("❎", "06", "Ontkies alles"),
            ("💾", "07", "Maak slegs 'n rugsteun"), ("📦", "08", "Verskuif na kwarantyn"),
            ("🛡️", "09", "Rugsteun + kwarantyn (aanbeveel)"),
            ("🗑️", "10", "Rugsteun + permanente verwydering"),
            ("⚠️", "11", "Verwyder sonder rugsteun"), ("♻️", "12", "Herstel vanuit rugsteun"),
            ("📂", "13", "Herstel vanuit kwarantyn"), ("📊", "14", "Voer verslag uit"),
            ("📈", "15", "Wys statistiek"), ("⚙️", "16", "Verander programinstellings"),
            ("🩺", "17", "Selfdiagnose"), ("🧪", "18", "Ingeboude veiligheidstoetse"),
            ("❓", "19", "Hulp"), ("🚪", "00", "Verlaat program"),
        ]
        self.say("\n════════ DAW PLUGIN DUPLICATE MANAGER v1.0 ════════", "1;36")
        for icon, number, title in items:
            color = "31" if number == "11" else "33" if number == "10" else "32" if number in ("07", "08", "09", "12", "13") else "36"
            self.say(f"[{number}] {icon if self.emoji else ' '} {title}", color)

class PlatformDetector:
    """Bepaal bekende pluginliggings sonder om alle stelsellêers te deursoek."""

    def __init__(self, config: ConfigurationManager) -> None:
        self.config = config

    def roots(self) -> list[Path]:
        """Ontdek bekende en ekstra pluginliggings; volg nie volume-skakels nie."""
        home = self.config.home
        roots: list[Path] = []
        if self.config.data["scan_default_locations"]:
            if self.config.platform == "Darwin":
                roots += [home / "Library/Audio/Plug-Ins", Path("/Library/Audio/Plug-Ins"),
                          Path("/System/Library/Components"), Path("/System/Library/Audio/Plug-Ins"),
                          Path("/Library/Application Support/Avid/Audio/Plug-Ins"),
                          home / "Library/Application Support/Avid/Audio/Plug-Ins"]
                # AUv3-uitbreidings bly in hul gasheertoepassings. Inventariseer
                # slegs bekende app-uitbreidingsgidse; moenie hele apps as plugins lees nie.
                for applications in (Path("/Applications"), home / "Applications"):
                    if applications.is_dir():
                        for pattern in ("*.app", "*/*.app"):
                            for app in applications.glob(pattern):
                                if not app.is_symlink():
                                    roots += [app / "Contents/PlugIns", app / "Contents/Extensions"]
                if self.config.data["scan_external_volumes"] and Path("/Volumes").is_dir():
                    for volume in Path("/Volumes").iterdir():
                        if not volume.is_symlink() and volume.is_dir():
                            roots += [volume / "Library/Audio/Plug-Ins", volume / "Library/Audio",
                                      volume / "VSTPlugins", volume / "VST3", volume / "CLAP"]
            elif self.config.platform == "Windows":
                for env in ("ProgramFiles", "ProgramFiles(x86)", "CommonProgramFiles", "CommonProgramFiles(x86)"):
                    value = os.getenv(env)
                    if value:
                        base = Path(value)
                        roots += [base / p for p in ("VSTPlugins", "VST3", "CLAP", "Avid/Audio/Plug-Ins",
                                                     "Common Files/VST3", "Common Files/CLAP", "Common Files/Avid/Audio/Plug-Ins")]
                local = Path(os.getenv("LOCALAPPDATA", str(home / "AppData/Local")))
                roots += [local / "Programs/Common/VST3", local / "Programs/Common/CLAP", home / "VSTPlugins"]
            else:
                roots += [home / p for p in (".vst", ".vst3", ".clap", ".lv2", ".ladspa", ".dssi",
                                             ".local/lib/vst", ".local/lib/vst3", ".local/lib/clap", ".local/lib/lv2")]
                for base in (Path("/usr/lib"), Path("/usr/local/lib"), Path("/usr/lib64")):
                    roots += [base / p for p in ("vst", "vst3", "clap", "lv2", "ladspa", "dssi")]
                    if base.is_dir():
                        for folder in base.glob("*-linux-gnu"):
                            roots += [folder / p for p in ("vst", "vst3", "clap", "lv2", "ladspa", "dssi")]
        roots += [Path(os.path.expandvars(p)).expanduser() for p in self.config.data["additional_scan_paths"]]
        result = []
        for root in roots:
            if root.is_dir() and not root.is_symlink():
                resolved = root.resolve()
                if resolved not in result and resolved != Path(resolved.anchor):
                    result.append(resolved)
        return sorted(result, key=lambda p: (len(p.parts), str(p)))

    def protected(self, path: Path, kind: str) -> bool:
        """Beskerm stelsel-, AUv3-, Linux-pakket- en beheerde AAX-liggings."""
        p = str(path).lower().replace("\\", "/")
        return (kind == "AUv3" or p.startswith(("/system/", "/usr/", "/lib/", "/opt/"))
                or "/contents/plug-ins/" in p or "/contents/plugins/" in p
                or "/avid/audio/plug-ins/" in p or "/audio/plug-ins/hal/" in p)

class PluginAnalyzer:
    """Lees slegs metadata en bytes; laai nooit uitvoerbare pluginkode nie."""

    def __init__(self, detector: PlatformDetector) -> None:
        self.detector = detector
        self.kinds = {".component": "AU", ".vst": "VST2", ".vst3": "VST3", ".clap": "CLAP",
                      ".lv2": "LV2", ".aaxplugin": "AAX", ".appex": "AUv3", ".dll": "VST2"}

    def kind(self, path: Path) -> str | None:
        """Identifiseer formate; .so/.dll alleen binne gepaste plugingidse."""
        ext = path.suffix.lower()
        parts = {p.lower().lstrip(".") for p in path.parts[:-1]}
        if ext == ".dll" and not any("vst" in p for p in parts):
            return None
        if ext == ".so":
            for folder, kind in (("ladspa", "LADSPA"), ("dssi", "DSSI"), ("vst", "VST2"), ("vst3", "VST3"), ("clap", "CLAP"), ("vstplugins", "VST2")):
                if folder in parts:
                    return kind
            return None
        if ext == ".appex" and path.is_dir():
            try:
                info = plistlib.loads((path / "Contents/Info.plist").read_bytes())
                if "audio" not in str(info.get("NSExtension", {})).lower():
                    return None
            except (OSError, ValueError):
                return None
        return self.kinds.get(ext)

    def entries(self, path: Path) -> Iterator[tuple[str, Path]]:
        """Loop deterministies oor 'n bundel, sonder om skakels te volg."""
        yield ".", path
        if path.is_dir() and not path.is_symlink():
            for child in sorted(path.iterdir(), key=lambda p: p.name):
                for rel, item in self.entries(child):
                    yield child.name if rel == "." else child.name + "/" + rel, item

    def hash(self, path: Path, metadata: bool = False) -> tuple[str, int, bool]:
        """Hash relatiewe paaie, tipe, bytes en skakelteikens; geen skakelteiken word gelees nie."""
        digest = hashlib.sha256()
        total = 0
        unsafe = False
        root = path.resolve()
        for rel, item in self.entries(path):
            before = item.lstat()
            mode = before.st_mode
            entry_type = "link" if stat.S_ISLNK(mode) else "dir" if stat.S_ISDIR(mode) else "file" if stat.S_ISREG(mode) else "other"
            digest.update(json.dumps([rel, entry_type, stat.S_IMODE(mode) & 0o111 if entry_type == "file" else 0], ensure_ascii=True).encode() + b"\0")
            if metadata:
                digest.update(json.dumps([stat.S_IMODE(mode), before.st_uid, before.st_gid, before.st_mtime_ns if entry_type == "file" else 0]).encode() + b"\0")
                # Linux xattrs en macOS xattrs word by rugsteun eksplisiet gekontroleer.
                if hasattr(os, "listxattr"):
                    for name in sorted(os.listxattr(item, follow_symlinks=False)):
                        digest.update(name.encode() + b"\0" + hashlib.sha256(os.getxattr(item, name, follow_symlinks=False)).digest())
                elif self.detector.config.platform == "Darwin":
                    args = ["xattr", "-s"] if item.is_symlink() else ["xattr"]
                    names = subprocess.run(args + [str(item)], capture_output=True, check=True).stdout.splitlines()
                    for name in sorted(names):
                        value = subprocess.run(args + ["-px", os.fsdecode(name), str(item)], capture_output=True, check=True).stdout
                        digest.update(name + b"\0" + hashlib.sha256(value).digest())
            if entry_type == "link":
                target = os.readlink(item)
                digest.update(os.fsencode(target) + b"\0")
                try:
                    unsafe |= item == path or not (item.parent / target).resolve().is_relative_to(root) or os.path.isabs(target)
                except (OSError, RuntimeError):
                    unsafe = True
            elif entry_type == "file":
                total += before.st_size
                fhash = hashlib.sha256()
                with item.open("rb") as stream:
                    for block in iter(lambda: stream.read(1024 * 1024), b""):
                        fhash.update(block)
                digest.update(fhash.digest())
                after = item.lstat()
                if (before.st_size, before.st_mtime_ns, before.st_ino, before.st_dev) != (after.st_size, after.st_mtime_ns, after.st_ino, after.st_dev):
                    raise OSError(f"Lêer het tydens lees verander: {item}")
                if before.st_nlink > 1:
                    unsafe = True
            elif entry_type == "other":
                unsafe = True
        return digest.hexdigest(), total, unsafe

    def analyze(self, path: Path, kind: str) -> dict[str, Any]:
        """Lees Apple Info.plist indien aanwesig, en hash die volledige bundel."""
        row: dict[str, Any] = {"path": str(path), "name": path.stem, "type": kind, "version": "",
                               "vendor": "", "plugin_id": "", "architecture": "Onbekend",
                               "size": 0, "sha256": "", "status": "Uniek", "group": "", "error": "",
                               "protected": self.detector.protected(path, kind), "selected": False,
                               "identity": "", "unsafe": False}
        try:
            st = path.lstat()
            row["identity"] = f"{st.st_dev}:{st.st_ino}"
            if path.is_symlink() or getattr(st, "st_file_attributes", 0) & 0x400:
                row.update(status="Simboliese skakel", protected=True, unsafe=True)
                return row
            executable = path if path.is_file() else None
            info_path = path / "Contents/Info.plist"
            if path.is_dir() and info_path.is_file() and info_path.resolve().is_relative_to(path.resolve()):
                info = plistlib.loads(info_path.read_bytes())
                row["plugin_id"] = str(info.get("CFBundleIdentifier", ""))
                row["version"] = str(info.get("CFBundleShortVersionString", info.get("CFBundleVersion", "")))
                row["vendor"] = str(info.get("NSHumanReadableCopyright", ""))
                binary = info.get("CFBundleExecutable")
                if isinstance(binary, str) and Path(binary).name == binary:
                    executable = path / "Contents/MacOS" / binary
            moduleinfo = path / "Contents/Resources/moduleinfo.json"
            if path.is_dir() and moduleinfo.is_file() and moduleinfo.resolve().is_relative_to(path.resolve()):
                try:
                    info = json.loads(moduleinfo.read_text(encoding="utf-8"))
                    row["version"] = row["version"] or str(info.get("Version", ""))
                    row["vendor"] = row["vendor"] or str(info.get("Factory Info", {}).get("Vendor", ""))
                    ids = sorted(str(c.get("CID", "")) for c in info.get("Classes", []) if c.get("CID"))
                    if ids and not row["plugin_id"]:
                        row["plugin_id"] = ",".join(ids)
                except (OSError, ValueError, TypeError, AttributeError):
                    pass
            if executable and executable.is_file() and (executable == path or executable.resolve().is_relative_to(path.resolve())) and shutil.which("file"):
                desc = subprocess.run(["file", "-b", str(executable)], capture_output=True, text=True, timeout=15).stdout.lower()
                arm = any(part in desc for part in ("arm64", "aarch64"))
                intel = any(part in desc for part in ("x86-64", "x86_64", "80386", "intel 386"))
                row["architecture"] = "Universal" if arm and intel else "ARM64" if arm else "Intel" if intel else "ARM32" if "arm" in desc else "Onbekend"
            row["sha256"], row["size"], row["unsafe"] = self.hash(path)
            row["protected"] |= row["unsafe"]
            if row["protected"]:
                row["status"] = "Beskermd"
        except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
            row.update(status="Onleesbaar", protected=True, error=str(exc))
        return row

class PluginScanner:
    """Inventariseer plugins met bundelgrense en sigbare voortgang."""

    def __init__(self, analyzer: PluginAnalyzer, ui: TerminalUI) -> None:
        self.analyzer, self.ui = analyzer, ui
        self.errors: list[str] = []
        self.visited: set[str] = set()

    def scan(self, roots: list[Path]) -> list[dict[str, Any]]:
        """Skandeer slegs aangeduide wortels; slaan rugsteun- en samplegidse oor."""
        self.errors, self.visited = [], set()
        rows = []
        candidates: list[tuple[Path, str]] = []
        reserved = {"backups", "backup", "quarantine", "kwarantyn", "daw-plugin-backups",
                    "daw-plugin-quarantine", "samples", "sounds", "apple loops", "impulse responses",
                    "presets", ".git", "node_modules", ".trash", "hal", "scripts"}
        def walk_error(exc: OSError) -> None:
            self.errors.append(str(exc))
        for root in roots:
            self.ui.say(f"🔎 Soek: {root}", "36")
            for folder, dirs, files in os.walk(root, followlinks=False, onerror=walk_error):
                here = Path(folder)
                if str(here) in self.visited:
                    dirs[:] = []
                    continue
                self.visited.add(str(here))
                for name in sorted(dirs + files):
                    path = here / name
                    kind = self.analyzer.kind(path)
                    if kind:
                        candidates.append((path, kind))
                        if name in dirs:
                            dirs.remove(name)
                    elif name in dirs and (name.lower() in reserved or path.is_symlink() or (hasattr(os.path, "isjunction") and os.path.isjunction(path)) or name.lower().endswith((".app", ".bundle", ".framework"))):
                        dirs.remove(name)
        start = time.monotonic()
        for i, (path, kind) in enumerate(candidates, 1):
            rows.append(self.analyzer.analyze(path, kind))
            if i == 1 or i % 20 == 0 or i == len(candidates):
                self.ui.say(f"  [{i}/{len(candidates)} | {100*i//len(candidates)}% | {time.monotonic()-start:.0f}s] {path.name}", "36")
        return rows

class DuplicateDetector:
    """Groepeer volgens formaat plus identiteit/in-houd, en behou 'n veilige kopie."""

    def classify(self, rows: list[dict[str, Any]]) -> None:
        """Presiese inhoud is nodig; dieselfde naam alleen is nooit genoeg nie."""
        buckets: dict[tuple[str, str, str, str], list[dict[str, Any]]] = {}
        for row in rows:
            if row["sha256"]:
                buckets.setdefault((row["type"], row["name"].casefold(), row["plugin_id"], row["sha256"]), []).append(row)
        for (kind, name, plugin_id, digest), group in buckets.items():
            if len(group) < 2:
                continue
            # Behou bekende aktiewe gidse bo spieëls, argiewe of stashes. Beskermde
            # kopieë bly beskerm ongeag hoe hulle gerangskik word.
            def active_rank(row: dict[str, Any]) -> tuple[int, bool, int, str]:
                """Rangskik bekende aktiewe liggings eerste; nie 'n DAW-konfigurasie-inspeksie nie."""
                path = Path(row["path"])
                text = str(path).lower().replace("\\", "/")
                if platform.system() == "Darwin":
                    active_dirs = ("components", "vst", "vst3", "clap", "lv2", "aax", "au")
                    parents = (Path("/Library/Audio/Plug-Ins"), Path.home() / "Library/Audio/Plug-Ins")
                    rank = 0 if any(path.parent.parent == root and path.parent.name.lower() in active_dirs for root in parents) else 2 if text.startswith("/volumes/") else 1
                elif platform.system() == "Linux":
                    rank = 0 if text.startswith(("/usr/lib/", "/usr/local/lib/")) or path.is_relative_to(Path.home()) else 1
                else:
                    rank = 0 if "program files" in text or "appdata" in text else 1
                return rank, not row["protected"], len(row["path"]), row["path"]
            group.sort(key=active_rank)
            keeper = group[0]
            key = hashlib.sha256(f"{kind}:{name}:{plugin_id}:{digest}".encode()).hexdigest()[:16]
            for row in group:
                row["group"] = key
                if row["protected"] or row["identity"] == keeper["identity"] and row is not keeper:
                    row["protected"] = True
                    row["status"] = "Beskermd" if row is keeper else "Fisiese alias / beskermd"
                else:
                    row["status"] = "Behou" if row is keeper else "Presies"
        families: dict[str, list[dict[str, Any]]] = {}
        for row in rows:
            families.setdefault(row["name"].casefold(), []).append(row)
        for group in families.values():
            if len(group) < 2:
                continue
            for row in group:
                if row["status"] != "Uniek":
                    continue
                similar = [r for r in group if r is not row and r["type"] == row["type"]]
                if similar:
                    row["status"] = ("Argitektuurverskil" if any(r["architecture"] != row["architecture"] and "Onbekend" not in (r["architecture"], row["architecture"]) for r in similar)
                                     else "Weergaweverskil" if any(r["version"] and row["version"] and r["version"] != row["version"] for r in similar)
                                     else "Onseker")
                else:
                    row["status"] = "Ander formaat"

class DependencyManager:
    """7-Zip en tar; installeer slegs na eksplisiete toestemming."""

    def __init__(self, ui: TerminalUI) -> None:
        self.ui = ui

    def seven(self) -> str | None:
        """Vind die platform se 7-Zip uitvoerbare lêer."""
        for name in ("7zz", "7z", "7za"):
            binary = shutil.which(name)
            if binary:
                return binary
        for path in ("/opt/homebrew/bin/7zz", "/usr/local/bin/7zz", r"C:\Program Files\7-Zip\7z.exe"):
            if Path(path).is_file():
                return path
        return None

    def ensure(self) -> str | None:
        """Bied die amptelike pakketbestuurder aan, sonder stil installasies."""
        binary = self.seven()
        if binary:
            return binary
        if not self.ui.confirm("7-Zip ontbreek. Installeer deur jou pakketbestuurder?", "INSTALLEER"):
            return None
        system = platform.system()
        command: list[str] = []
        if system == "Darwin":
            brew = shutil.which("brew") or next((p for p in ("/opt/homebrew/bin/brew", "/usr/local/bin/brew") if Path(p).is_file()), None)
            if not brew:
                if not self.ui.confirm("Homebrew ontbreek. Laai die amptelike Homebrew-installeerder af en voer dit uit?", "HOMEBREW"):
                    return None
                with tempfile.TemporaryDirectory() as temp:
                    script = Path(temp) / "install.sh"
                    subprocess.run(["curl", "--fail", "--location", "--proto", "=https", "--tlsv1.2",
                                    "https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh", "-o", str(script)], check=True)
                    subprocess.run(["/bin/bash", str(script)], check=True)
                brew = shutil.which("brew") or next((p for p in ("/opt/homebrew/bin/brew", "/usr/local/bin/brew") if Path(p).is_file()), None)
            if brew:
                command = [brew, "install", "sevenzip", "zip"]
        elif system == "Windows" and shutil.which("winget"):
            command = ["winget", "install", "--id", "7zip.7zip", "--exact", "--source", "winget"]
        elif shutil.which("apt-get"):
            command = (["sudo"] if hasattr(os, "geteuid") and os.geteuid() != 0 else []) + ["apt-get", "install", "p7zip-full", "zip"]
        if not command:
            raise RuntimeError("Geen ondersteunde pakketbestuurder gevind nie.")
        subprocess.run(command, check=True)
        return self.seven()

class BackupManager:
    """Maak een 7z-argief met afsonderlike metadata-behoudende tar-lede en manifest."""

    def __init__(self, config: ConfigurationManager, analyzer: PluginAnalyzer, deps: DependencyManager, ui: TerminalUI) -> None:
        self.config, self.analyzer, self.deps, self.ui = config, analyzer, deps, ui

    def destination(self, total: int) -> Path:
        """Kies 'n beskikbare rugsteunligging; moenie 'n afwesige volume naboots nie."""
        for value in self.config.data["backup_locations"]:
            base = Path(os.path.expandvars(value)).expanduser()
            try:
                if str(base).startswith("/Volumes/") and not Path(*base.parts[:3]).is_mount():
                    # APFS-volumes kan as 'n gewone mount verskyn; vereis minstens 'n werklike volume.
                    vol = Path(*base.parts[:3])
                    if not vol.is_dir() or vol.stat().st_dev == vol.parent.stat().st_dev:
                        continue
                base.mkdir(parents=True, exist_ok=True)
                if shutil.disk_usage(base).free < total * 3 + 32 * 1024**2:
                    continue
                folder = base / "DAW-Plugin-Backups" / (datetime.now().strftime("%Y%m%d-%H%M%S") + "-" + uuid.uuid4().hex[:8])
                folder.mkdir(parents=True, mode=0o700)
                return folder
            except OSError as exc:
                self.ui.say(f"Rugsteunligging onbeskikbaar: {base}: {exc}", "33")
        raise OSError("Geen rugsteunligging met genoeg beskikbare spasie nie.")

    def tar_command(self, create: bool, archive: Path, folder: Path, name: str = "") -> list[str]:
        """Gebruik die platform se tar om metadata te bewaar."""
        tar = shutil.which("tar")
        if not tar:
            raise RuntimeError("tar ontbreek; rugsteun is geblokkeer.")
        command = [tar, "-cf" if create else "-xpf", str(archive)]
        if self.config.platform == "Darwin":
            command += ["--mac-metadata", "--acls", "--xattrs", "--fflags"]
        elif self.config.platform == "Linux":
            command += ["--acls", "--xattrs", "--selinux"]
        command += ["-C", str(folder)]
        if create:
            command += ["--format", "pax", "--", name]
        return command

    def validate_tar(self, archive: Path, name: str) -> None:
        """Verwerp padontsnapping, spesiale lêers en skakels buite die bundel."""
        with tarfile.open(archive, "r:*") as stream:
            for member in stream:
                p = PurePosixPath(member.name)
                if p.is_absolute() or ".." in p.parts or not p.parts or p.parts[0] not in (name, "._" + name) or "\\" in member.name:
                    raise ValueError(f"Onveilige tar-inskrywing: {member.name}")
                if not (member.isfile() or member.isdir() or member.issym() or member.islnk()):
                    raise ValueError("Spesiale tar-lêer geblokkeer.")
                if member.issym() or member.islnk():
                    target = PurePosixPath(member.linkname)
                    if target.is_absolute() or "\\" in member.linkname:
                        raise ValueError("Onveilige skakelteiken.")
                    components = list(p.parent.parts) if member.issym() else []
                    for part in target.parts:
                        if part == "..":
                            if not components:
                                raise ValueError("Skakel ontsnap uit bundel.")
                            components.pop()
                        elif part != ".":
                            components.append(part)
                    if not components or components[0] != name:
                        raise ValueError("Skakel ontsnap uit bundel.")

    def extract_member(self, seven: str, archive: Path, member: str, output: Path) -> None:
        """Onttrek net een bekende lid na 'n selfgekose pad, nie 'n argiefpad nie."""
        with output.open("xb") as dest:
            subprocess.run([seven, "x", "-so", "-y", str(archive), member], stdout=dest,
                           stderr=subprocess.PIPE, check=True)

    def make(self, rows: list[dict[str, Any]]) -> Path:
        """Bewys herstelbaarheid voordat enige lewende plugin verskuif mag word."""
        if self.config.platform == "Windows":
            raise RuntimeError("Windows ACL/ADS-herstel is nog nie geverifieer nie; rugsteun en mutasie is geblokkeer.")
        seven = self.deps.ensure()
        if not seven:
            raise RuntimeError("7-Zip ontbreek; geen lêers is verander nie.")
        dest = self.destination(sum(r["size"] for r in rows))
        archive = dest / "plugins.7z"
        manifest: dict[str, Any] = {"schema": 1, "created": datetime.now().astimezone().isoformat(), "platform": self.config.platform, "plugins": []}
        with tempfile.TemporaryDirectory(dir=dest) as temp:
            stage = Path(temp)
            for i, row in enumerate(rows):
                path = Path(row["path"])
                name = f"plugin-{i:05d}.tar"
                packed = stage / name
                metadata, _, unsafe = self.analyzer.hash(path, metadata=True)
                if unsafe or self.analyzer.hash(path)[0] != row["sha256"]:
                    raise RuntimeError(f"Veranderde/onveilige plugin: {path}")
                self.ui.say(f"💾 Rugsteun {i+1}/{len(rows)}: {path.name}", "32")
                subprocess.run(self.tar_command(True, packed, path.parent, path.name), check=True)
                self.validate_tar(packed, path.name)
                with tempfile.TemporaryDirectory(dir=stage) as verify:
                    subprocess.run(self.tar_command(False, packed, Path(verify)), check=True)
                    restored = Path(verify) / path.name
                    if self.analyzer.hash(restored, metadata=True)[0] != metadata:
                        raise RuntimeError(f"Metadata of inhoud kon nie herstel word nie: {path}")
                manifest["plugins"].append({"path": str(path), "name": path.name, "member": name,
                                            "type": row["type"], "sha256": row["sha256"], "metadata_sha256": metadata,
                                            "tar_sha256": self.analyzer.hash(packed)[0], "size": row["size"]})
            (stage / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
            members = ["manifest.json"] + [p["member"] for p in manifest["plugins"]]
            subprocess.run([seven, "a", "-t7z", "-mx=5", str(archive), *members], cwd=stage, check=True)
            subprocess.run([seven, "t", str(archive)], check=True)
            for name in members:
                check = stage / ("verify-" + name)
                self.extract_member(seven, archive, name, check)
                if self.analyzer.hash(check)[0] != self.analyzer.hash(stage / name)[0]:
                    raise RuntimeError(f"Argiefverifikasie misluk: {name}")
                check.unlink()
        (dest / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
        return archive

class SafeMove:
    """Atoomagtige verskuiwing sonder om 'n bestaande teiken te vervang."""

    def rename(self, source: Path, target: Path) -> None:
        """Gebruik die platform se no-replace API; val nooit terug op oorskryf nie."""
        if target.exists() or target.is_symlink():
            raise FileExistsError(target)
        system = platform.system()
        if system == "Windows":
            os.rename(source, target)  # Windows rename weier bestaande teikens.
            return
        libc = ctypes.CDLL(None, use_errno=True)
        if system == "Darwin":
            call = getattr(libc, "renamex_np", None)
            if call is None:
                raise RuntimeError("Atoomagtige no-replace rename is nie beskikbaar nie.")
            call.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_uint]
            call.restype = ctypes.c_int
            result = call(os.fsencode(source), os.fsencode(target), 4)  # RENAME_EXCL
        elif system == "Linux":
            call = getattr(libc, "renameat2", None)
            if call is None:
                raise RuntimeError("renameat2 ontbreek; verskuiwing is geblokkeer.")
            call.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint]
            call.restype = ctypes.c_int
            result = call(-100, os.fsencode(source), -100, os.fsencode(target), 1)  # RENAME_NOREPLACE
        else:
            raise RuntimeError("Geen geverifieerde no-replace API vir hierdie platform nie.")
        if result != 0:
            failure = ctypes.get_errno()
            raise OSError(failure, os.strerror(failure), str(source), str(target))

class QuarantineManager:
    """Verskuif met atoomagtige rename op dieselfde lêerstelsel en 'n hersteljoernaal."""

    def __init__(self, analyzer: PluginAnalyzer, ui: TerminalUI) -> None:
        self.analyzer, self.ui = analyzer, ui

    def write_journal(self, path: Path, data: dict[str, Any]) -> None:
        """Skryf joernaal atomies vóór en ná die verskuiwing."""
        temp = path.with_suffix(".tmp")
        with temp.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
            file.flush()
            os.fsync(file.fileno())
        os.replace(temp, path)

    def move(self, row: dict[str, Any], roots: list[Path]) -> Path:
        """Kies kwarantyn buite die aktiewe pluginwortels; geen kruisvolume-kopie nie."""
        source = Path(row["path"])
        root = next((p for p in roots if source.is_relative_to(p)), None)
        if not root or source == root:
            raise ValueError("Geen veilige skanderingswortel nie.")
        base = root.parent / "DAW-Plugin-Quarantine"
        if any(base.is_relative_to(p) for p in roots) or base.is_symlink():
            raise ValueError("Kwarantynligging is nie buite alle skanderingswortels nie.")
        base.mkdir(mode=0o700, exist_ok=True)
        if base.resolve() != base or base.stat().st_dev != source.lstat().st_dev:
            raise ValueError("Kwarantyn is nie op dieselfde regte lêerstelsel nie.")
        folder = base / uuid.uuid4().hex
        folder.mkdir(mode=0o700)
        target = folder / source.name
        journal = folder / "manifest.json"
        data = {"schema": 1, "original": str(source), "quarantine": str(target), "sha256": row["sha256"], "state": "pending"}
        self.write_journal(journal, data)
        if source.is_symlink() or source.resolve() != source or self.analyzer.hash(source)[0] != row["sha256"]:
            raise RuntimeError("Plugin verander voor verskuiwing.")
        # rename faal veilig wanneer die volumes verskil; rmtree word nooit op bron gebruik nie.
        SafeMove().rename(source, target)
        data["state"] = "quarantined"
        self.write_journal(journal, data)
        return journal

class RestoreManager:
    """Herstel slegs na 'n eksplisiete, leë pluginpad; nooit bestaande plugins oorskryf nie."""

    def __init__(self, backup: BackupManager, quarantine: QuarantineManager, ui: TerminalUI) -> None:
        self.backup, self.quarantine, self.ui = backup, quarantine, ui

    def safe_target(self, value: str, roots: list[Path]) -> Path:
        """Kontroleer teen skanderingswortels en beskermde liggings."""
        path = Path(value)
        if not path.is_absolute() or path.parent.resolve() != path.parent or path.exists() or path.is_symlink() or not path.parent.is_dir():
            raise ValueError("Hersteldoel moet 'n afwesige plugin in 'n bestaande, regte gids wees.")
        kind = self.backup.analyzer.kind(path)
        if not kind or self.backup.analyzer.detector.protected(path, kind) or not any(path != r and path.is_relative_to(r) for r in roots):
            raise ValueError("Hersteldoel is nie 'n toegelate pluginligging nie.")
        return path

    def from_quarantine(self, manifest: Path, roots: list[Path]) -> bool:
        """Herstel 'n kwarantynitem, mits sy hash nog korrek is."""
        if self.backup.config.platform == "Windows":
            raise RuntimeError("Windows-herstel is nog nie geverifieer nie.")
        data = json.loads(manifest.read_text(encoding="utf-8"))
        source = Path(data["quarantine"])
        target = self.safe_target(data["original"], roots)
        if source.parent != manifest.parent or source.name != target.name or source.is_symlink() or source.parent.resolve() != source.parent or source.parent.parent.name != "DAW-Plugin-Quarantine":
            raise ValueError("Ongeldige kwarantynmanifest.")
        if self.backup.analyzer.hash(source)[0] != data["sha256"]:
            raise ValueError("Kwarantyninhoud het verander.")
        if not self.ui.confirm(f"Herstel {source} na {target}?", "HERSTEL"):
            return False
        if target.exists() or target.is_symlink():
            raise FileExistsError(target)
        SafeMove().rename(source, target)
        data["state"] = "restored"
        self.quarantine.write_journal(manifest, data)
        return True

    def from_archive(self, archive: Path, roots: list[Path]) -> int:
        """Herstel een of meer gekose lede uit 'n geverifieerde 7z-argief."""
        if self.backup.config.platform == "Windows":
            raise RuntimeError("Windows-herstel is nog nie geverifieer nie.")
        seven = self.backup.deps.ensure()
        if not seven:
            return 0
        restored = 0
        with tempfile.TemporaryDirectory() as tmp:
            stage = Path(tmp)
            self.backup.extract_member(seven, archive, "manifest.json", stage / "manifest.json")
            data = json.loads((stage / "manifest.json").read_text(encoding="utf-8"))
            if data.get("schema") != 1 or data.get("platform") != self.backup.config.platform:
                raise ValueError("Onversoenbare rugsteunplatform of manifest.")
            for i, row in enumerate(data["plugins"], 1):
                self.ui.say(f"[{i}] {row['path']}")
            choices = input("Kies nommers (komma-geskei; leeg = kanselleer): ").strip()
            for index in sorted({int(x.strip()) - 1 for x in choices.split(",") if x.strip()}):
                if not 0 <= index < len(data["plugins"]):
                    raise ValueError("Ongeldige keuse.")
                row = data["plugins"][index]
                target = self.safe_target(row["path"], roots)
                if not re.fullmatch(r"plugin-[0-9]{5}\.tar", row["member"]) or row["name"] != target.name:
                    raise ValueError("Ongeldige argieflid.")
                if not self.ui.confirm(f"Herstel {target}?", "HERSTEL"):
                    continue
                packed = stage / row["member"]
                self.backup.extract_member(seven, archive, row["member"], packed)
                if self.backup.analyzer.hash(packed)[0] != row["tar_sha256"]:
                    raise ValueError("Tar-hash stem nie ooreen nie.")
                self.backup.validate_tar(packed, target.name)
                with tempfile.TemporaryDirectory(dir=target.parent) as temp:
                    subprocess.run(self.backup.tar_command(False, packed, Path(temp)), check=True)
                    source = Path(temp) / target.name
                    if self.backup.analyzer.hash(source, metadata=True)[0] != row["metadata_sha256"]:
                        raise ValueError("Herstelverifikasie misluk.")
                    if target.exists() or target.is_symlink():
                        raise FileExistsError(target)
                    SafeMove().rename(source, target)
                restored += 1
        return restored

class RemovalManager:
    """Permanent verwyder slegs uit reeds gevalideerde kwarantyn."""

    def __init__(self, quarantine: QuarantineManager) -> None:
        self.quarantine = quarantine

    def delete(self, journal: Path) -> None:
        """Verifieer kwarantynligging en hash voordat die item verwyder word."""
        data = json.loads(journal.read_text(encoding="utf-8"))
        target = Path(data["quarantine"])
        if (data["state"] != "quarantined" or target.parent != journal.parent
                or target.parent.parent.name != "DAW-Plugin-Quarantine" or target.is_symlink()
                or target.resolve() != target or self.quarantine.analyzer.hash(target)[0] != data["sha256"]):
            raise ValueError("Kwarantynverifikasie misluk.")
        if target.is_dir():
            shutil.rmtree(target)
        else:
            target.unlink()
        data["state"] = "deleted"
        self.quarantine.write_journal(journal, data)

class ReportManager:
    """Skep kleurvolle plaaslike HTML, CSV, JSON en Markdown-verslae."""

    def write_text(self, path: Path, value: str, encoding: str = "utf-8") -> None:
        """Skep 'n nuwe verslag sonder bestaande lêers of skakels te oorskryf."""
        with path.open("x", encoding=encoding) as stream:
            stream.write(value)

    def export(self, folder: Path, rows: list[dict[str, Any]], errors: list[str], stats: dict[str, int], formats: list[str]) -> None:
        """Skryf verslae sonder om aktiewe pluginliggings te verander."""
        folder.mkdir(parents=True, exist_ok=True)
        if folder.is_symlink() or folder.resolve() != folder:
            raise ValueError("Verslaggids moet 'n regte, opgeloste gids wees.")
        output_names = {"json": "report.json", "csv": "audit.csv", "markdown": "report.md", "html": "report.html"}
        for format_name in formats:
            if format_name in output_names:
                target = folder / output_names[format_name]
                if target.exists() or target.is_symlink():
                    raise FileExistsError(f"Verslag bestaan reeds; kies 'n nuwe gids: {target}")
        report = {"plugins": rows, "scan_errors": errors, "stats": stats, "generated": datetime.now().astimezone().isoformat()}
        fields = ["name", "type", "version", "vendor", "plugin_id", "architecture", "size", "status", "group", "sha256", "path", "error"]
        if "json" in formats:
            self.write_text(folder / "report.json", json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        if "csv" in formats:
            with (folder / "audit.csv").open("x", newline="", encoding="utf-8-sig") as file:
                writer = csv.DictWriter(file, fieldnames=fields, extrasaction="ignore")
                writer.writeheader()
                for row in rows:
                    # Voorkom CSV-formule-inspuiting in sigblaaie.
                    writer.writerow({k: "'" + v if isinstance(v, str) and v.startswith(("=", "+", "-", "@", "\t", "\r")) else v for k, v in row.items()})
        ordered = sorted(rows, key=lambda r: (r["path"].casefold(), r["name"].casefold(), r["type"]))
        if "markdown" in formats:
            lines = ["# DAW-pluginverslag", "", *[f"- {k}: {v}" for k, v in stats.items()],
                     "", "| Status | Naam | Tipe | Weergawe | Ligging |", "|---|---|---|---|---|"]
            for row in ordered:
                lines.append("| " + " | ".join(str(row[k]).replace("|", "\\|").replace("\n", " ") for k in ("status", "name", "type", "version", "path")) + " |")
            lines += ["", "## Skanderingsfoute", *["- " + e for e in errors]]
            self.write_text(folder / "report.md", "\n".join(lines), encoding="utf-8")
        if "html" in formats:
            esc = lambda v: html.escape(str(v), quote=True)
            cards = "".join(f"<div class='card'><small>{esc(k)}</small><b>{v:,}</b></div>" for k, v in stats.items())
            table = "".join("<tr class='" + ("exact" if r["status"] == "Presies" else "warn" if r["status"] in ("Onseker", "Weergaweverskil", "Argitektuurverskil") else "") + "'>" +
                            "".join(f"<td>{esc(r[k])}</td>" for k in ("status","name","type","version","architecture","size","path","group")) + "</tr>" for r in ordered)
            self.write_text(folder / "report.html", """<!doctype html><html lang="af"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>DAW-pluginverslag</title><style>
body{font:15px system-ui;background:#0d1523;color:#e5eaf2;margin:24px}h1{color:#7dd3fc} .cards{display:flex;flex-wrap:wrap;gap:12px}.card{background:#1e293b;padding:15px;border-radius:10px;min-width:120px}.card b{display:block;font-size:26px;margin-top:8px}input,select{background:#1e293b;color:white;padding:10px;border:1px solid #475569;border-radius:8px}table{width:100%;border-collapse:collapse;font-size:13px;margin-top:18px}td,th{padding:10px;text-align:left;border-bottom:1px solid #334155;overflow-wrap:anywhere}th{position:sticky;top:0;background:#233249;cursor:pointer}tr.exact{background:#123d32}tr.warn{background:#49381c}.scroll{overflow:auto}small{color:#b4c6de}</style>""" +
                f"<h1>🎛️ DAW-pluginverslag</h1><p>{esc(report['generated'])} · Plaaslike inventaris; statistieke weerspieël die vasgelegde sessie.</p><div class='cards'>{cards}</div><h2>Plugin-inventaris</h2><input id='q' placeholder='Soek naam, tipe of ligging' aria-label='Soek'><select id='f'><option value=''>Alle statusse</option><option>Presies</option><option>Behou</option><option>Weergaweverskil</option><option>Onseker</option><option>Beskermd</option></select><div class='scroll'><table><thead><tr>" +
                "".join(f"<th tabindex='0'>{x}</th>" for x in ["Status","Naam","Tipe","Weergawe","Argitektuur","Grepe","Ligging","Groep"]) +
                f"</tr></thead><tbody>{table}</tbody></table></div><h2>Skanderingsfoute ({len(errors)})</h2><ul>" +
                "".join(f"<li>{esc(e)}</li>" for e in errors) + """</ul><script>
const q=document.querySelector('#q'), f=document.querySelector('#f'), body=document.querySelector('tbody');
function filter(){for(const r of body.rows)r.hidden=!r.textContent.toLowerCase().includes(q.value.toLowerCase())||(f.value&&r.cells[0].textContent!==f.value)}
q.oninput=f.onchange=filter;let last=-1,dir=1;document.querySelectorAll('th').forEach((h,i)=>{function sort(){dir=last===i?-dir:1;last=i;[...body.rows].sort((a,b)=>dir*(i===5?Number(a.cells[i].textContent)-Number(b.cells[i].textContent):a.cells[i].textContent.localeCompare(b.cells[i].textContent))).forEach(r=>body.append(r))}h.onclick=sort;h.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();sort()}}});</script></html>""", encoding="utf-8")

class PluginDuplicateManager:
    """Sentrale beheerder; seleksie, bevestiging en herverifikasie voor elke mutasie."""

    def __init__(self, config: ConfigurationManager) -> None:
        self.config = config
        self.ui = TerminalUI(config)
        self.detector = PlatformDetector(config)
        self.analyzer = PluginAnalyzer(self.detector)
        self.scanner = PluginScanner(self.analyzer, self.ui)
        self.duplicates = DuplicateDetector()
        self.deps = DependencyManager(self.ui)
        self.backup = BackupManager(config, self.analyzer, self.deps, self.ui)
        self.quarantine = QuarantineManager(self.analyzer, self.ui)
        self.removal = RemovalManager(self.quarantine)
        self.restore = RestoreManager(self.backup, self.quarantine, self.ui)
        self.report = ReportManager()
        self.roots: list[Path] = []
        self.rows: list[dict[str, Any]] = []
        self.chosen: set[int] = set()
        self.stats = {"Geskandeer": 0, "Duplikaatgroepe": 0, "Presiese duplikate": 0, "Rugsteun": 0,
                      "Kwarantyn": 0, "Verwyder": 0, "Herstel": 0, "Foute": 0}
        self.dry_run = bool(config.data["dry_run"])

    def scan(self, extra: list[Path] | None = None) -> None:
        """Begin 'n nuwe leesalleen-skandering, met unieke fisiese paaie."""
        if extra is None:
            self.roots = self.detector.roots()
        else:
            self.roots = sorted({p.expanduser().resolve() for p in extra if p.is_dir() and not p.is_symlink() and p.resolve() != Path(p.resolve().anchor)}, key=lambda p: (len(p.parts), str(p)))
        if not self.roots:
            raise ValueError("Geen toeganklike skanderingsliggings nie.")
        start = time.monotonic()
        self.rows = self.scanner.scan(self.roots)
        self.duplicates.classify(self.rows)
        self.rows.sort(key=lambda r: (r["name"].casefold(), r["type"], r["path"]))
        self.chosen.clear()
        self.stats.update({"Geskandeer": len(self.rows), "Duplikaatgroepe": len({r["group"] for r in self.rows if r["group"]}),
                           "Presiese duplikate": sum(r["status"] == "Presies" for r in self.rows),
                           "Foute": len(self.scanner.errors) + sum(bool(r["error"]) for r in self.rows)})
        self.ui.say(f"Skandering klaar: {time.monotonic()-start:.1f}s", "32")
        self.show_stats()

    def show(self, all_items: bool = False, order: str = "name") -> None:
        """Toon stabiele keusenommers onafhanklik van die sorteerorde."""
        colors = {"Presies": "32", "Behou": "36", "Weergaweverskil": "33", "Onseker": "33", "Beskermd": "31"}
        for i, row in sorted(enumerate(self.rows, 1), key=lambda x: (str(x[1][order]).casefold(), x[0])):
            if not all_items and row["status"] == "Uniek":
                continue
            mark = "✓" if i in self.chosen else " "
            self.ui.say(f"[{i:04d}] [{mark}] {row['status']:20} {row['type']:6} {row['name']} {row['version']}  {row['size']/1024**2:.2f} MB\n    {row['path']}", colors.get(row["status"], "0"))

    def select_all(self) -> None:
        """Kies net presiese, niebeskermde kopieë."""
        self.chosen = {i for i, r in enumerate(self.rows, 1) if r["status"] == "Presies" and not r["protected"]}

    def choose(self, values: str) -> None:
        """Laat individuele veilige presiese duplikate toe; verwerp onseker items."""
        ids = {int(x.strip()) for x in values.split(",") if x.strip()}
        if not all(1 <= i <= len(self.rows) and self.rows[i-1]["status"] == "Presies" and not self.rows[i-1]["protected"] for i in ids):
            raise ValueError("Slegs bevestigde, niebeskermde presiese duplikate mag gekies word.")
        self.chosen = ids

    def validate(self, rows: list[dict[str, Any]]) -> None:
        """Herverifieer bronne én 'n onafhanklike behoudkopie vir elke groep."""
        chosen_paths = {r["path"] for r in rows}
        for row in rows:
            path = Path(row["path"])
            if row["protected"] or row["status"] != "Presies" or path.is_symlink() or path.resolve() != path or not any(path != root and path.is_relative_to(root) for root in self.roots):
                raise ValueError(f"Onveilige of niegeselekteerbare plugin: {path}")
            st = path.lstat()
            if f"{st.st_dev}:{st.st_ino}" != row["identity"] or self.analyzer.hash(path)[0] != row["sha256"] or self.detector.protected(path, row["type"]):
                raise ValueError(f"Plugin het verander: {path}")
            valid_keeper = False
            for keeper in self.rows:
                if keeper["group"] != row["group"] or keeper["path"] in chosen_paths or keeper["identity"] == row["identity"]:
                    continue
                candidate = Path(keeper["path"])
                try:
                    if not candidate.is_symlink() and candidate.resolve() == candidate and self.analyzer.hash(candidate)[0] == row["sha256"]:
                        valid_keeper = True
                        break
                except OSError:
                    continue
            if not valid_keeper:
                raise ValueError(f"Geen geldige behoudkopie vir {path} nie.")

    def action(self, mode: str) -> None:
        """Voer rugsteun/verskuiwing/verwydering uit slegs ná duidelike keuse en bevestiging."""
        rows = [self.rows[i-1] for i in sorted(self.chosen)]
        if not rows:
            raise ValueError("Geen plugins gekies nie.")
        self.validate(rows)
        self.ui.say(f"SIMULASIE: {mode} · {len(rows)} plugins · {sum(r['size'] for r in rows)/1024**2:.2f} MB", "33")
        for row in rows:
            self.ui.say(row["path"])
        if self.dry_run:
            self.ui.say("Leesalleen-simulasie: verander dry-run onder [16] om uit te voer.", "33")
            return
        if self.config.platform == "Windows":
            raise RuntimeError("Windows-mutasies geblokkeer totdat NTFS-metadata en herstel getoets is.")
        if not self.ui.confirm("Bevestig bogenoemde presiese lys.", "VOER UIT"):
            return
        if mode in ("delete", "backup-delete") and not self.ui.confirm("Permanente verwydering ná kwarantyn; bestaande projekte kan geraak word.", "VERWYDER PERMANENT"):
            return
        if mode != "backup":
            # Stop indien 'n bekende DAW loop; ander gasheerprosesse kan onbekend wees.
            if self.config.platform != "Windows" and shutil.which("ps"):
                processes = subprocess.run(["ps", "-axo", "comm="], capture_output=True, text=True, check=True).stdout.lower()
                if any(re.search(r"(?:^|[/ ])" + re.escape(daw) + r"(?:$|\n|\.app/)", processes, re.M) for daw in ("logic pro", "ableton live", "reaper", "bitwig studio", "cubase", "studio one", "ardour", "pro tools", "garageband")):
                    raise RuntimeError("Bekende DAW loop nog. Maak alle DAW's toe.")
            if not self.ui.confirm("Is alle DAW's gesluit, insluitend agtergrond-pluginprosesse?", "DAWS GESLUIT"):
                return
        archive = None
        if mode.startswith("backup"):
            archive = self.backup.make(rows)
            self.stats["Rugsteun"] += len(rows)
            self.ui.say(f"Geverifieerde rugsteun: {archive}", "32")
            self.report.export(archive.parent, rows, [], self.stats, self.config.data["report_formats"])
        if mode == "backup":
            return
        for row in rows:
            self.validate(rows)
            journal = self.quarantine.move(row, self.roots)
            self.stats["Kwarantyn"] += 1
            row["status"] = "Kwarantyn"
            self.chosen.discard(self.rows.index(row) + 1)
            self.ui.say(f"Kwarantynmanifest: {journal}", "32")
            if mode in ("delete", "backup-delete"):
                self.removal.delete(journal)
                self.stats["Verwyder"] += 1
            # Verander net die verwerkte item; validasie van oorblywende items bly nodig.
            row["status"] = "Verwyder" if mode in ("delete", "backup-delete") else "Kwarantyn"
            rows = [r for r in rows if r is not row]
        self.chosen.clear()
        if archive:
            self.report.export(archive.parent / "aksieverslag", self.rows, self.scanner.errors, self.stats, self.config.data["report_formats"])
        self.show_stats()

    def show_stats(self) -> None:
        """Rapporteer telling en logiese grootte; nie werklike fisiese APFS-spasie nie."""
        for label, value in self.stats.items():
            self.ui.say(f"{label:23} {value:>8,}", "36")
        self.ui.say(f"Geskikte duplikaatkopieë: {sum(r['size'] for r in self.rows if r['status']=='Presies')/1024**2:.2f} MB (logiese grootte)")
        for error in self.scanner.errors:
            self.ui.say(f"Skanderingsfout: {error}", "33")

    def diagnostics(self) -> None:
        """Wys omgewing en afhanklikhede sonder om iets te installeer."""
        self.ui.say(f"Python: {platform.python_version()} | {platform.system()} | {platform.machine()}")
        self.ui.say(f"7-Zip: {self.deps.seven() or 'Ontbreek'} | tar: {shutil.which('tar') or 'Ontbreek'}")
        for root in self.detector.roots():
            self.ui.say(f"  {root}")

    def menu(self) -> None:
        """Interaktiewe uitvoering; 'n mislukte aksie beëindig nie die program nie."""
        if not sys.stdin.isatty():
            raise RuntimeError("Gebruik 'n interaktiewe VS Code-terminaal of --scan.")
        while True:
            self.ui.menu()
            try:
                choice = input("▶ Maak jou keuse: ").strip().lstrip("0") or "0"
                if choice == "0":
                    break
                elif choice == "1": self.scan()
                elif choice == "2": self.scan([Path(input("Gids: ").strip()).expanduser()])
                elif choice == "3":
                    order = {"1": "name", "2": "type", "3": "path"}.get(input("Sorteer 1=naam, 2=tipe, 3=ligging [1]: ").strip(), "name")
                    self.show(input("Alle plugins? [j/N]: ").lower() == "j", order)
                elif choice == "4": self.show(); self.choose(input("Kies nommers, komma-geskei: "))
                elif choice == "5": self.select_all(); self.ui.say(f"{len(self.chosen)} gekies.", "32")
                elif choice == "6": self.chosen.clear()
                elif choice in ("7", "8", "9", "10", "11"):
                    self.action({"7":"backup","8":"quarantine","9":"backup-quarantine","10":"backup-delete","11":"delete"}[choice])
                elif choice in ("12", "13"):
                    if self.dry_run:
                        self.ui.say("Dry-run aktief; verander onder [16].", "33")
                        continue
                    roots = self.roots or self.detector.roots()
                    path = Path(input("Pad na argief/manifest: ").strip()).expanduser().resolve()
                    if choice == "12": self.stats["Herstel"] += self.restore.from_archive(path, roots)
                    else: self.stats["Herstel"] += int(self.restore.from_quarantine(path, roots))
                elif choice == "14":
                    folder = Path(input("Verslaggids: ").strip()).expanduser().resolve()
                    if any(folder.is_relative_to(r) for r in self.roots or self.detector.roots()):
                        raise ValueError("Kies 'n verslaggids buite pluginliggings.")
                    self.report.export(folder, self.rows, self.scanner.errors, self.stats, self.config.data["report_formats"])
                    self.ui.say(f"Verslae: {folder}", "32")
                elif choice == "15": self.show_stats()
                elif choice == "16":
                    self.dry_run = not self.ui.confirm("Skakel dry-run af vir hierdie sessie? Elke aksie vereis steeds bevestiging.", "AKTIVEER")
                    self.ui.say(f"Dry-run: {self.dry_run}")
                elif choice == "17": self.diagnostics()
                elif choice == "18": SafetyTests(self.ui).run()
                elif choice == "19": self.ui.say("Skandeer → wys → kies → simuleer → rugsteun + kwarantyn → toets DAW → herstel indien nodig. Geen outomatiese permanente verwydering.")
                else: self.ui.say("Ongeldige keuse.", "33")
            except (OSError, ValueError, RuntimeError, subprocess.SubprocessError, KeyError) as exc:
                self.stats["Foute"] += 1
                self.ui.say(f"GESTOP: {exc}", "31")
            except (KeyboardInterrupt, EOFError):
                self.ui.say("\nGekanselleer.", "33")
                break

class SafetyTests:
    """Geïsoleerde ingeboude rooktoetse; raak nooit werklike pluginliggings nie."""

    def __init__(self, ui: TerminalUI) -> None:
        self.ui = ui

    def run(self) -> None:
        """Toets kerninvariante in 'n tydelike gids."""
        if not __debug__:
            raise RuntimeError("Gebruik Python sonder -O vir ingeboude toetse.")
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            config = ConfigurationManager(base / "nonexistent.json")
            config.data.update(scan_default_locations=False, additional_scan_paths=[str(base / "plugins")],
                               backup_locations=[str(base / "backups")])
            root = base / "plugins"
            for name in ("a", "b", "c", "d"):
                (root / name).mkdir(parents=True)
            (root / "a/Test.vst3").write_bytes(b"fixture")
            (root / "b/Test.vst3").write_bytes(b"fixture")
            (root / "c/Test.vst3").write_bytes(b"changed")
            (root / "d/Test.component").write_bytes(b"fixture")
            (root / "d/Other.vst3").write_bytes(b"fixture")
            if platform.system() != "Windows":
                (root / "c/Link.vst3").symlink_to(root / "a/Test.vst3")
            manager = PluginDuplicateManager(config)
            manager.scan()
            manager.select_all()
            assert len(manager.chosen) == 1
            chosen = [manager.rows[i-1] for i in manager.chosen]
            assert chosen[0]["type"] == "VST3"
            assert any(r["name"] == "Test" and r["type"] == "AU" and r["status"] != "Presies" for r in manager.rows)
            assert all(r["status"] != "Presies" for r in manager.rows if r["name"] in ("Link", "Other"))
            manager.validate(chosen)
            manager.action("quarantine")
            assert Path(chosen[0]["path"]).exists()
            # Bevestig dat 'n veranderde bron geblokkeer word.
            source = Path(chosen[0]["path"])
            source.write_bytes(b"modified")
            try:
                manager.validate(chosen)
            except ValueError:
                pass
            else:
                raise AssertionError("Veranderde bron is nie geblokkeer nie.")
            source.write_bytes(b"fixture")
            manager.validate(chosen)
            # Toets werklike verskuiwing en herstel binne die geïsoleerde toetsgids.
            if platform.system() != "Windows":
                journal = manager.quarantine.move(chosen[0], manager.roots)
                assert not source.exists()
                data = json.loads(journal.read_text())
                target = Path(data["quarantine"])
                assert target.read_bytes() == b"fixture"
                # 'n Bestaande lêer moet nooit stilweg vervang word nie.
                source.write_bytes(b"occupied")
                try:
                    SafeMove().rename(target, source)
                except FileExistsError:
                    pass
                else:
                    raise AssertionError("Bestaande teiken is oorskryf.")
                assert source.read_bytes() == b"occupied"
                source.unlink()
                SafeMove().rename(target, source)
                assert source.read_bytes() == b"fixture"
                if manager.deps.seven():
                    packed = manager.backup.make(chosen)
                    assert packed.is_file()
            manager.report.export(base / "report", manager.rows, [], manager.stats, ["html", "json", "csv", "markdown"])
            assert (base / "report/report.html").is_file()
            try:
                manager.report.export(base / "report", manager.rows, [], manager.stats, ["html"])
            except FileExistsError:
                pass
            else:
                raise AssertionError("Verslag is stilweg oorskryf.")
            if platform.system() != "Windows":
                # 'n Verslag-skakel mag nooit die teikenlêer verander nie.
                attack = base / "report-symlink"
                attack.mkdir()
                (attack / "report.json").symlink_to(source)
                try:
                    manager.report.export(attack, manager.rows, [], manager.stats, ["json"])
                except FileExistsError:
                    pass
                else:
                    raise AssertionError("Verslag-skakel is gevolg.")
                assert source.read_bytes() == b"fixture"
            self.ui.say("✅ Alle ingeboude rooktoetse geslaag.", "32")

class CommandLine:
    """Hou opdragreël-veranderlikes plaaslik in die run-metode."""

    def run(self) -> None:
        """Verskaf leesalleen-CLI of interaktiewe menu."""
        parser = argparse.ArgumentParser(description="Afrikaanse DAW-pluginbestuurder (verstek: veilige spyskaart)")
        parser.add_argument("--config", type=Path, help="Opsionele JSON-konfigurasie")
        parser.add_argument("--scan", action="store_true", help="Leesalleen-skandering, sonder spyskaart")
        parser.add_argument("--path", action="append", type=Path, help="Skandeer slegs aangeduide gids (herhaalbaar)")
        parser.add_argument("--report", type=Path, help="Verslaggids buite pluginliggings")
        parser.add_argument("--self-test", action="store_true", help="Geïsoleerde rooktoetse")
        parser.add_argument("--diagnose", action="store_true", help="Leesalleen-selfdiagnose")
        args = parser.parse_args()
        try:
            manager = PluginDuplicateManager(ConfigurationManager(args.config))
            if args.self_test:
                SafetyTests(manager.ui).run()
            elif args.diagnose:
                manager.diagnostics()
            elif args.scan or args.path or manager.config.data["startup_action"] == "scan":
                manager.scan(args.path)
                manager.show()
                if args.report:
                    out = args.report.expanduser().resolve()
                    if any(out.is_relative_to(r) for r in manager.roots):
                        raise ValueError("Verslae mag nie binne pluginliggings geskryf word nie.")
                    manager.report.export(out, manager.rows, manager.scanner.errors, manager.stats, manager.config.data["report_formats"])
            else:
                manager.menu()
        except (OSError, ValueError, RuntimeError, subprocess.SubprocessError, AssertionError) as exc:
            print(f"GESTOP: {exc}", file=sys.stderr)
            sys.exit(1)
        except KeyboardInterrupt:
            print("\nGekanselleer.", file=sys.stderr)
            sys.exit(130)

if __name__ == "__main__":
    CommandLine().run()
