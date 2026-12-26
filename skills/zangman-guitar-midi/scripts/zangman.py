"""Plaaslike omskakeling van klank na speelbare kitaarpartye."""

import argparse, sys, os, json, shutil, itertools, subprocess, tempfile, threading, queue, importlib.util
from pathlib import Path
import xml.etree.ElementTree as ET


class App:
    def __init__(self):
        self.home = Path.home()
        self.base = Path(__file__).resolve().parents[1]
        self.config = (
            self.base / "config.json"
            if (self.base / "config.json").exists()
            else self.home / ".zangman.json"
        )
        if os.getenv("ZM_CONFIG"):
            self.config=Path(os.environ["ZM_CONFIG"]).expanduser()
            if not self.config.is_file():raise FileNotFoundError(str(self.config))
        cfg = json.loads(self.config.read_text()) if self.config.exists() else {}
        self.venvs = cfg.get("venvs", [])
        self.volume = Path(cfg["volume"]).expanduser() if cfg.get("volume") else None
        self.music_dir = Path(cfg.get("music_dir", "~/Music")).expanduser()
        self.model_dir = Path(cfg.get("model_dir", self.base / "models")).expanduser()
        self.roots = [Path(s).expanduser() for s in cfg.get("roots", [self.music_dir])]
        explicit = os.getenv("ZM_MODEL") or cfg.get("model")
        self.model = Path(explicit).expanduser() if explicit else self.model_dir / "nmp.onnx"
        if not self.model.is_file():
            self.model = self.preferred_model(self.model_dir / "nmp.onnx")
        self.dest = Path(cfg.get("output",self.volume if self.volume else Path.cwd())).expanduser()
        self.block_home=cfg.get('block_home',True)
        self.tune = [64, 59, 55, 50, 45, 40]
        self.report = lambda s: print(s, file=sys.stderr)

    def exe_name(self,platform):
        return "Scripts/python.exe" if platform=="nt" else "bin/python"

    def targets(self,path,version):
        if path.suffix.lower()!=".mid":return []
        if version!="both":return [path]
        return [path.with_name(path.stem+" - "+level+".mid") for level in ("Beginner","Advanced")]

    def select_python(self, candidates, packages):
        # Behou bin/python se pad: resolve() op die uitvoerbare lêer verloor die venv.
        errors = []
        seen = set()
        for root in candidates:
            if not root:
                continue
            root = Path(root).expanduser().absolute()
            if root.resolve() in seen:
                continue
            seen.add(root.resolve())
            exe = root / self.exe_name(os.name)
            if not exe.is_file():
                errors.append(str(exe)+' ontbreek')
                continue
            try:
                probe = subprocess.run([str(exe),'-B','-c','import sys,importlib; assert sys.prefix != sys.base_prefix or hasattr(sys,"real_prefix"); [importlib.import_module(n) for n in sys.argv[1:]]',*packages],capture_output=True,text=True,timeout=25)
                if probe.returncode == 0:
                    return exe
                errors.append(str(exe)+' '+probe.stderr[-300:])
            except (OSError,subprocess.TimeoutExpired) as exc:
                errors.append(str(exc))
        raise RuntimeError('VENV_DEPENDENCIES: '+ ' | '.join(errors))

    def bootstrap(self,args):
        if '--find' in args or '--help' in args:
            return
        deps=['numpy','scipy.signal','onnxruntime','mido']
        if not args or '--gui' in args:
            deps.append('PySide6.QtWidgets')
        if '--mcp' in args:
            deps.append('mcp')
        roots=[os.getenv('ZM_VENV'),*self.venvs,os.getenv('VIRTUAL_ENV'),sys.prefix,self.base/'.venv',self.home/'venev/ven',self.home/'venv/venv',self.home/'venv/venv3.12']
        exe=self.select_python(roots,deps)
        if Path(sys.prefix).resolve()!=exe.parent.parent.resolve():
            if os.environ.get('ZM_RESTARTED')=='yes':
                raise RuntimeError('VENV_RESTART: '+str(exe))
            env=dict(os.environ,VIRTUAL_ENV=str(exe.parent.parent),ZM_RESTARTED='yes',PYTHONDONTWRITEBYTECODE='1')
            env['PATH']=str(exe.parent)+os.pathsep+env.get('PATH','')
            os.execve(str(exe),[str(exe),'-B',str(Path(__file__).absolute()),*args],env)

    def preferred_model(self, fallback):
        for p in (
            self.model_dir / "basic-pitch" / "nmp.onnx",
            self.model_dir / "nmp.onnx",
        ):
            if p.is_file():
                return p
        spec=importlib.util.find_spec("basic_pitch")
        for root in (spec.submodule_search_locations or []) if spec else []:
            packaged=Path(root)/"saved_models"/"icassp_2022"/"nmp.onnx"
            if packaged.is_file():
                return packaged
        return fallback

    def check_volume(self, path):
        path=path.expanduser().resolve()
        if self.volume:
            if not self.volume.is_mount():
                raise FileNotFoundError(f"VOLUME_MISSING: Koppel eers die eksterne skyf {self.volume}.")
            if not path.is_relative_to(self.volume.resolve()):
                raise PermissionError("SSD_ONLY: "+str(path))
        if self.block_home and path.is_relative_to(self.home.resolve()):
            raise PermissionError("HOME_WRITE_BLOCKED: "+str(path))

    def find(self, name):
        if not name.strip():
            raise ValueError("Kies eers ’n lêer.")
        p = Path(name).expanduser()
        if p.is_file():
            return [p.resolve()]
        hits = [
            q
            for root in self.roots
            if root.is_dir()
            for q in root.rglob("*")
            if q.suffix.lower() in (".mp3", ".wav", ".flac", ".m4a", ".ogg", ".aiff")
            and name.casefold() in q.name.casefold()
            and q.is_file()
        ]
        return sorted(
            set(
                q
                for q in hits
                if name.casefold() in (q.name.casefold(), q.stem.casefold())
            )
            or set(hits)
        )

    def doctor(self):
        d = {
            n: bool(importlib.util.find_spec(n))
            for n in ("numpy", "scipy", "onnxruntime", "mido", "PySide6", "mcp")
        }
        d.update({n: shutil.which(n) for n in ("ffmpeg", "ffprobe")})
        d["model"] = str(self.model) if self.model.is_file() else None
        d.update(
            version="2.2.0", python_version=sys.version.split()[0],
            model_family="Basic Pitch ICASSP 2022 (verwag)",
            volume=str(self.volume) if self.volume else None, block_home=self.block_home,
            python=sys.executable,venv=sys.prefix,config=str(self.config),
            music_dir=str(self.music_dir),
            model_dir=str(self.model_dir),
            output=str(self.dest),
            volume_ready=self.volume is None or self.volume.is_mount(),
            output_writable=os.access(self.dest, os.W_OK),
        )
        try:
            self.check_volume(self.dest)
            d["output_policy"] = "ok"
        except OSError as exc:
            d["output_policy"] = str(exc)
            d["output_writable"] = False
        return d

    def validate(self, z):
        import numpy as np
        # Toets vorm en waarskynlikhede voordat ons note kies.
        if (z.ndim != 3 or z.shape[0] != 2 or z.shape[2] != 88 or not z.size
                or not np.isfinite(z).all() or z.min() < 0 or z.max() > 1
                or z.min() == z.max()):
            raise ValueError("MODEL_OUTPUT: ongeldige of konstante voorspellings")

    def grip(self, ps, lim, last=0):
        # Oop snare tel nie by die vingerstrek nie.
        best = None
        cost = 1e6
        for g in itertools.product(
            *[
                [(i + 1, p - x) for i, x in enumerate(self.tune) if 0 <= p - x <= lim]
                for p in ps
            ]
        ):
            fs = [f for _, f in g if f]
            if len(set(s for s, f in g)) != len(g) or (fs and max(fs) - min(fs) > 3):
                continue
            c = sum(fs) + 2 * abs(min(fs, default=last) - last)
            if c < cost:
                best, cost = g, c
        return best

    def write(self, p, parts, bpm, meter, lim, attacks=None):
        import mido

        num, den = map(int, meter.split("/"))
        bar = num * 16 // den
        names = ["Kitaar 1", "Kitaar 2", "Tromme"]
        if p.suffix == ".mid":
            m = mido.MidiFile(type=1, ticks_per_beat=480)
            t = m.add_track()
            t.extend(
                [
                    mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm)),
                    mido.MetaMessage("time_signature", numerator=num, denominator=den),
                ]
            )
            for k, seq in enumerate(parts):
                if not any(seq):
                    continue
                t = m.add_track(names[k])
                ch = [0, 1, 9][k]
                delay = 0
                if k < 2:
                    t.append(mido.Message("program_change", channel=ch, program=24))
                # Hou dieselfde noot aan tot ’n nuwe aanslag of die einde.
                active = set()
                for q, notes in enumerate(itertools.chain(seq, [[]])):
                    current = set(notes)
                    held = {n for n in active & current if k < 2 and attacks is not None
                            and (k, q, n) not in attacks}
                    for event, pitches in (("note_off", active-held), ("note_on", current-held)):
                        for note in sorted(pitches):
                            t.append(mido.Message(event, channel=ch, note=int(note),
                                                  velocity=80 if event=="note_on" else 0, time=delay))
                            delay = 0
                    active = current
                    if q < len(seq):
                        delay += 120
                t.append(mido.MetaMessage("end_of_track", time=delay))
            m.save(str(p))
            r = mido.MidiFile(str(p))
            expected = sum(msg.type == "note_off" for tr in r.tracks for msg in tr)
            starts = sum(msg.type == "note_on" and msg.velocity > 0 for tr in r.tracks for msg in tr)
            if (not expected or starts != expected or len(r.tracks) != 1 + sum(map(any, parts))
                    or abs(r.length - len(parts[0]) * 15 / bpm) >= 0.01):
                raise ValueError("MIDI_INVALID: kontroleer note, spore en duur")
            return

        def add(parent, key, val=None, **attr):
            n = ET.SubElement(parent, key, attr)
            if val is not None:
                n.text = str(val)
            return n

        root = ET.Element("score-partwise", version="3.1")
        pl = add(root, "part-list")
        for k, seq in enumerate(parts):
            id = "P" + str(k + 1)
            sp = add(pl, "score-part", id=id)
            add(sp, "part-name", names[k])
            for n in [36, 38, 42] if k == 2 else [0]:
                ins = add(sp, "score-instrument", id=id + "I" + str(n))
                add(
                    ins,
                    "instrument-name",
                    {36: "Bass Drum", 38: "Snare", 42: "Closed Hi-Hat"}.get(
                        n, "Acoustic Guitar"
                    ),
                )
            for n in [36, 38, 42] if k == 2 else [0]:
                mi = add(sp, "midi-instrument", id=id + "I" + str(n))
                add(mi, "midi-channel", [1, 2, 10][k])
                add(mi, "midi-program", 25 if k < 2 else 1)
                if n:
                    add(mi, "midi-unpitched", n + 1)
            part = add(root, "part", id=id)
            last = 0
            for q in range(0, ((len(seq) + bar - 1) // bar) * bar):
                if q % bar == 0:
                    measure = add(part, "measure", number=str(q // bar + 1))
                    if not q:
                        at = add(measure, "attributes")
                        add(at, "divisions", 4)
                        time = add(at, "time")
                        add(time, "beats", num)
                        add(time, "beat-type", den)
                        c = add(at, "clef")
                        add(c, "sign", "G" if k < 2 else "percussion")
                        add(c, "line", 2)
                        if k < 2:
                            add(c, "clef-octave-change", -1)
                        if not k:
                            add(measure, "sound", tempo=str(bpm))
                ps = seq[q] if q < len(seq) else []
                if k < 2 and ps:
                    g = self.grip(ps, lim, last)
                    assert g
                    last = min([f for s, f in g if f], default=last)
                for j, n in enumerate(ps or [None]):
                    note = add(measure, "note")
                    if j:
                        add(note, "chord")
                    if n is None:
                        add(note, "rest")
                    elif k == 2:
                        u = add(note, "unpitched")
                        add(u, "display-step", {36: "F", 38: "C", 42: "G"}[n])
                        add(u, "display-octave", 4 if n == 36 else 5)
                    else:
                        pitch = add(note, "pitch")
                        a = "CCDDEFFGGAAB"[n % 12]
                        add(pitch, "step", a)
                        if n % 12 in [1, 3, 6, 8, 10]:
                            add(pitch, "alter", 1)
                        add(pitch, "octave", n // 12 - 1)
                    add(note, "duration", 1)
                    if n is not None:
                        add(note, "instrument", id=id + "I" + str(n if k == 2 else 0))
                    add(note, "voice", 1)
                    add(note, "type", "16th")
                    if k < 2 and ps:
                        tech = add(add(note, "notations"), "technical")
                        add(tech, "string", g[j][0])
                        add(tech, "fret", g[j][1])
        ET.ElementTree(root).write(p, encoding="utf-8", xml_declaration=True)
        assert len(ET.parse(p).findall("part")) == 3

    def convert(
        self,
        source,
        output="",
        bpm=0,
        meter="4/4",
        preview=0,
        fmt="mid",
        version="both",
    ):
        if fmt not in ("mid", "musicxml"):
            raise ValueError("Gebruik MIDI. GP-uitvoer is gedeaktiveer.")
        import numpy as np, onnxruntime as ort
        from scipy import signal, ndimage

        paths = self.find(source)
        if len(paths) != 1:
            raise ValueError("Kies presies een bron: " + str(paths))
        src = paths[0]
        dest = Path(output or self.dest).expanduser().resolve()
        outputs=self.targets(dest,version)
        if outputs:
            dest=dest.parent
            for file in outputs:
                if file.exists() or file.is_symlink():raise FileExistsError(str(file))
        self.check_volume(dest)
        if not self.model.is_file():
            raise FileNotFoundError("MODEL_NOT_FOUND: "+str(self.model)+" | "+str(self.model_dir))
        if (
            meter not in ("4/4", "3/4", "6/8", "12/8")
            or (bpm and not 30 <= bpm <= 330)
            or preview < 0
        ):
            raise ValueError("Kontroleer tempo, maat en tyd.")
        self.report("1/5 · Lees die opname met FFmpeg")
        dest.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=dest):
            pass
        cmd = ["ffmpeg", "-v", "error", "-nostdin", "-i", str(src)] + (
            ["-t", str(preview)] if preview else []
        )
        x = np.frombuffer(
            subprocess.check_output(
                cmd + ["-vn", "-ac", "1", "-ar", "22050", "-f", "f32le", "-"]
            ),
            dtype="f",
        )
        if len(x) < 11025 or abs(x).max() < 0.0001:
            raise ValueError("AUDIO_EMPTY: te kort of stil.")
        self.report("2/5 · Basic Pitch via ONNX Runtime")
        model = ort.InferenceSession(
            str(self.model), providers=["CPUExecutionProvider"]
        )
        if [o.shape[1:] for o in model.get_outputs()[:2]] != [[172,88],[172,88]]:
            raise ValueError("MODEL_OUTPUT: verkeerde Basic Pitch-vorm")
        y = np.pad(x, (5120, 45000))
        chunks = []
        for i in range(0, len(y) - 43844, 132 * 256):
            out = model.run(
                None, {model.get_inputs()[0].name: y[i : i + 43844][None, :, None]}
            )
            chunks.append(np.stack(out[:2])[:, 0, 20:152])
        z = np.concatenate(chunks, axis=1)
        self.validate(z)
        self.report("3/5 · Meet aanslae en beraam tromme")
        f, t, a = signal.stft(x, 22050, nperseg=1024, noverlap=804)
        a = abs(a)
        flux = np.maximum(0, np.diff(np.log1p(a * 500), axis=1)).sum(0)
        flux -= flux.mean()
        if not bpm:
            ac = signal.correlate(flux, flux)[len(flux) - 1 :]
            if len(ac) < 105:
                raise ValueError("Gee die BPM vir kort opnames.")
            bpm = round(60 * 22050 / 220 / (35 + np.argmax(ac[35:101])))
        step = 15 / bpm
        size = round(len(x) / 22050 / step)
        drums = [[] for _ in range(size)]
        for l, u, p in [(30, 140, 36), (140, 2500, 38), (4500, 10000, 42)]:
            e = np.sum(a[(f >= l) & (f < u)] ** 2, axis=0)
            d = np.maximum(0, e - ndimage.median_filter(e, 15))
            for j in signal.find_peaks(
                d, distance=9, prominence=max(1e-7, np.percentile(d, 96))
            )[0]:
                q = round(t[j] / step)
                if q < size and p not in drums[q]:
                    drums[q].append(p)
        self.report("4/5 · Verdeel melodie en begeleiding")
        folder = Path(tempfile.mkdtemp(prefix=src.stem[:50] + "-", dir=dest))
        np.savez_compressed(folder / "ontleding.npz", voorspellings=z)
        result = []
        warnings = [
            "Tromme beraam. Geen geïsoleerde instrumente. Maat deur gebruiker of verstek."
        ]
        for level, lim in [("Beginner", 4), ("Advanced", 12)]:
            if version != "both" and version != level.lower():
                continue
            parts = [[], [], drums]
            attacks = set()
            for q in range(size):
                i = round(q * step * 22050 / 256)
                j = max(i + 1, round((q + 1) * step * 22050 / 256))
                strength = z[1, i:j].mean(0)
                attack = z[0, i:j].max(0)
                for k in (0, 1):
                    ps = []
                    for ix in np.argsort(-strength):
                        n = int(ix) + 21
                        if strength[ix] < (0.42 if lim == 4 else 0.34):
                            break
                        if (n < 55) != bool(k) or n < 28 or n > 88:
                            continue
                        while n < 40:
                            n += 12
                        while n > 64 + lim:
                            n -= 12
                        if attack[ix] >= 0.45:
                            attacks.add((k,q,n))
                        if all(3 <= abs(n - u) <= 12 for u in ps) and self.grip(
                            ps + [n], lim
                        ):
                            ps.append(n)
                        if len(ps) >= (3 if lim == 12 else 1 + k):
                            break
                    if k and lim == 4 and q % 2:
                        ps = [n for n in parts[k][-1] if n in ps]
                        for n in ps:
                            attacks.discard((k,q,n))
                    parts[k].append(ps)
            if not any(parts[0] + parts[1]):
                raise ValueError("NO_PLAYABLE_NOTES: geen speelbare note bo die drempel nie.")
            self.report("5/5 · Skryf en toets " + level)
            base = folder / level
            for ext in ("mid", "musicxml") if fmt == "musicxml" else ("mid",):
                p = base.with_suffix("." + ext)
                self.write(p, parts, bpm, meter, lim, attacks)
                if outputs and ext=="mid":
                    target=outputs[len(result)//(2 if fmt=="musicxml" else 1)]
                    with target.open("xb") as stream:stream.write(p.read_bytes())
                    if target.read_bytes()!=p.read_bytes():raise IOError(str(target))
                    p.unlink()
                    p=target
                result.append(str(p))
        info = dict(
            status="partial" if len(warnings) > 1 else "success",
            source=str(src),
            bpm=bpm,
            meter=meter,
            seconds=len(x) / 22050,
            files=result,
            warnings=warnings,
        )
        (folder / "verslag.json").write_text(
            json.dumps(info, indent=2, ensure_ascii=False)
        )
        return info

    def server(self):
        try:
            from mcp.server.mcpserver import MCPServer as FastMCP
        except ImportError:
            from mcp.server.fastmcp import FastMCP
        m = FastMCP("ZangMan")

        def find_audio(name: str) -> list[str]:
            return list(map(str, self.find(name)))

        def transcribe_audio(
            source: str,
            bpm: int = 0,
            meter: str = "4/4",
            preview: int = 0,
            approved: bool = False,
        ) -> dict:
            if not approved:
                return {
                    "status": "approval_required",
                    "source": source,
                    "output": str(self.dest),
                }
            p = Path(source).expanduser().resolve()
            if not any(p.is_relative_to(r.resolve()) for r in self.roots):
                raise ValueError("Buite gekose musiekgidse.")
            return self.convert(str(p), bpm=bpm, meter=meter, preview=preview)

        m.add_tool(self.doctor, name="check_dependencies")
        m.add_tool(find_audio)
        m.add_tool(transcribe_audio)
        return m

    def gui(self):
        from PySide6 import QtWidgets as w, QtCore as c

        app = w.QApplication.instance() or w.QApplication(sys.argv[:1])
        box = w.QWidget()
        box.setWindowTitle("ZangMan • Kitaarateljee")
        box.setMinimumWidth(660)
        form = w.QFormLayout(box)
        form.setContentsMargins(25, 25, 25, 25)
        form.setSpacing(14)
        form.addRow(w.QLabel("<h2>🎸 ZangMan · Kitaarverwerkings</h2>"))

        def field(label, path, folder=False):
            e = w.QLineEdit(str(path))
            btn = w.QPushButton(label)

            def pick():
                v = (
                    w.QFileDialog.getExistingDirectory(box, label, str(self.dest))
                    if folder
                    else w.QFileDialog.getOpenFileName(
                        box,
                        label,
                        str(self.model_dir if label == "KI-model" else self.music_dir),
                    )[0]
                )
                if v:
                    e.setText(v)

            btn.clicked.connect(pick)
            form.addRow(btn, e)
            return e

        src = field("Kies klanklêer", "")
        dest = field("Uitvoermap", self.dest, True)
        model = field("KI-model", self.model)
        bpm = w.QSpinBox()
        bpm.setRange(0, 330)
        bpm.setSpecialValueText("Outomaties")
        form.addRow("Tempo (BPM)", bpm)
        meter = w.QComboBox()
        meter.addItems(["4/4", "3/4", "6/8", "12/8"])
        form.addRow("Maatsoort", meter)
        vers = w.QComboBox()
        vers.addItems(["Albei", "Beginner", "Gevorderd"])
        form.addRow("Weergawes", vers)
        form.addRow(w.QLabel("Plaaslik  •  MIDI (.mid)"))
        status = w.QLabel("Kies ’n opname om te begin.")
        status.setWordWrap(True)
        buttons = [
            w.QPushButton("Toets 30 sekondes"),
            w.QPushButton("Volledige liedjie"),
        ]
        form.addRow(*buttons)
        form.addRow(status)
        jobs = queue.Queue()
        self.report = jobs.put

        def poll():
            while not jobs.empty():
                v = jobs.get()
                if isinstance(v, str):
                    status.setText(v)
                    continue
                for b in buttons:
                    b.setEnabled(True)
                if isinstance(v, Exception):
                    status.setText("Fout: " + str(v))
                else:
                    status.setText(
                        "Klaar · "
                        + str(Path(v["files"][0]).parent)
                        + "\n"
                        + "\n".join(v["warnings"])
                    )

        def run(seconds):
            if not src.text():
                status.setText("Kies eers ’n opname.")
                return
            self.model = Path(model.text()).expanduser()
            args = (
                src.text(),
                dest.text(),
                bpm.value(),
                meter.currentText(),
                seconds,
                "mid",
                ["both", "beginner", "advanced"][vers.currentIndex()],
            )
            if (
                w.QMessageBox.question(
                    box,
                    "Uitvoerplan",
                    f'{args[0]}\n{seconds or "Volledige opname"} · {args[3]} · {vers.currentText()}\nTot twee kitaarrolle en moontlike tromslae.\n{args[1]}\nBegin?',
                )
                != w.QMessageBox.Yes
            ):
                return
            for b in buttons:
                b.setEnabled(False)

            def worker():
                try:
                    jobs.put(self.convert(*args))
                except Exception as exc:
                    jobs.put(exc)

            threading.Thread(target=worker, daemon=True).start()

        buttons[0].clicked.connect(lambda: run(30))
        buttons[1].clicked.connect(lambda: run(0))
        timer = c.QTimer(box)
        timer.timeout.connect(poll)
        timer.start(100)
        box.show()
        app.exec()

    def main(self, args):
        if not args:
            return self.gui()
        p = argparse.ArgumentParser(
            description="Skakel klank om na twee kitaarverwerkings."
        )
        p.add_argument("source", nargs="?")
        p.add_argument("--output", default="")
        p.add_argument("--preview", type=int, default=0)
        p.add_argument("--bpm", type=int, default=0)
        p.add_argument("--meter", default="4/4")
        p.add_argument("--find")
        for n in (
            "doctor",
            "gui",
            "menu",
            "json",
            "both",
            "advanced",
            "beginner",
            "mcp",
            "local",
        ):
            p.add_argument("--" + n, action="store_true")
        p.add_argument("--mode",choices=["local","hybrid"],default="local")
        p.add_argument("--input")
        a = p.parse_args(args[1:] if args[:1]==["convert"] else args)
        if a.input:a.source=a.input
        if a.gui:
            return self.gui()
        if a.mcp:
            return self.server().run(transport="stdio")
        if a.menu:
            print(
                "╭──── 🎸 ZANGMAN ────╮\n│ 1  🎵 Omskep       │\n│ 2  🧪 Toets 30 s   │\n│ 3  ⚙ Kontroleer   │\n│ 0  🚪 Verlaat      │\n╰────────────────────╯"
            )
            c = input("Jou keuse > ")
            if c == "0":
                return
            if c == "3":
                a.doctor = True
            else:
                a.source = input("Klanklêer > ")
                a.preview = 30 if c == "2" else 0
        if a.doctor:
            r = self.doctor()
        elif a.find:
            r = list(map(str, self.find(a.find)))
        else:
            r = self.convert(
                a.source or "",
                a.output,
                a.bpm,
                a.meter,
                a.preview,
                version=(
                    "advanced" if a.advanced else "beginner" if a.beginner else "both"
                ),
            )
        if isinstance(r,dict) and a.mode=="hybrid":r["mode"]="agent + plaaslike klankverwerking"
        print(json.dumps(r, ensure_ascii=False, indent=None if a.json else 2))


if __name__ == "__main__":
    try:
        application=App()
        application.bootstrap(sys.argv[1:])
        application.main(sys.argv[1:])
    except Exception as exc:
        code = str(exc).split(":")[0]
        if not code.isupper() or " " in code:
            code = ("AUDIO_DECODE" if isinstance(exc, subprocess.CalledProcessError)
                    else "ACCESS_DENIED" if isinstance(exc, PermissionError)
                    else "OUTPUT_EXISTS" if isinstance(exc, FileExistsError)
                    else "MODEL_LOAD" if type(exc).__module__.startswith("onnxruntime")
                    else "ERROR")
        print(json.dumps(dict(status="error", code=code, message=str(exc))))
        sys.exit(1)
