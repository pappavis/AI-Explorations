---
name: google-mrt3-setup
description: Volledig outomatiese installasie, bou (of GitHub Release-terugval), symlink-opstelling, ouditlogging en verifikasie van Google Magenta RealTime 3 (MRT3 / mrt3_base) op macOS Apple Silicon. Gebruik wanneer die gebruiker vra "installeer google mrt3", "setup mrt3", "installeer magenta realtime", "installeer mrt3 desktop app", "herstel mrt3", of soortgelyke versoeke — sonder om enige tegniese kennis van die gebruiker te verwag.
---

# Google MRT3 Setup (macOS Apple Silicon)

Installeer, konfigureer en verifieer **Google Magenta RealTime 3 (MRT3)** end-to-end in Afrikaans.
Einddoel: 'n werkende Python-omgewing (`magenta-rt[mlx]`) én 'n werkende desktop-app (`MRT3 - Hello A2A.app`) wat die `mrt3_base`-model suksesvol laai.

## Kommunikasie & Outomatisering

- **Geen tegniese jargon:** Neem aan die gebruiker het geen kennis van die opdraglyn, Python, Git, CMake of Xcode nie. Verduidelik net in gewone Afrikaans wat gebeur en wat die resultaat is.
- **Volledig outomaties:** Voer alle stappe outomaties uit sonder om tussenin te stop. Vra slegs die gebruiker vir insette as:
  1. 'n Aangepaste model- of installasiepad gekies moet word (omdat die verstekpaaie nie bestaan nie), of
  2. macOS 'n handmatige aksie vereis (bv. Mikrofoon-toestemming of Apple-rekening/Xcode-komponent).
- **Hardeware-verwagting:** Kontroleer `sysctl -n machdep.cpu.brand_string`. Alle Apple Silicon M-skyfies ondersteun Python/offline-inferensie en die desktop-app, maar intydse 2.3B-stroming (`mrt3_base`) vereis volgens Magenta 'n **Pro/Max**-skyfie (op 'n standaard M4 is dit ~13 steps/s teenoor 25 steps/s vir intyds). Noem dit net ter inligting aan die einde as dit 'n nie-Pro/Max skyfie is.

## Verpligte Lewendige Ouditlog

Skryf elke uitgevoerde stap, opdrag, tydstempel en uitkoms na 'n ouditloglêer sodat enige ander AI-agent die volledige installasie kan naspeur:

```bash
AUDIT_LOG="${MAGENTA_AUDIT_LOG:-$HOME/Documents/Magenta/magenta-rt-v3/install_audit_$(date +%Y%m%d_%H%M%S).log}"
mkdir -p "$(dirname "$AUDIT_LOG")"
log_audit() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" | tee -a "$AUDIT_LOG"; }
```

Teken **vanaf die eerste beginkommando tot die laaste sanity check** aan:
- Gekozen paaie en symlinks
- Python- en pakketweergawes
- Model-aflaaie of bestaande modelkontroles
- Bou-poging of GitHub Release-terugval
- Enige foute + toegepaste fixes
- Presiese uitset van die Python- en desktop-app-toetse

Vir die volledige verwysings-ouditlog en bekende foute/oplossings, lees [references/audit-runbook.md](references/audit-runbook.md).

---

## Stap 1: Bepaal Paaie & Skep Symlinks

Kontroleer eerste of hierdie MacminiM4-verstekpaaie bestaan:
- **Python venv:** `~/venv/venv3.12` (Python 3.12)
- **Model-basisgids:** `/Volumes/data1/AI_Gerelateerd/AI_Models` (met subgids `Magenta/magenta-rt-v3`)
- **Lokale GitHub-repo:** `/Volumes/data1/AI_Gerelateerd/github/muziek_gerelateerd/magenta-realtime`
- **Apps-gids:** `~/Applications`

As enige van hierdie verstekpaaie **nie bestaan nie**:
1. Kyk of standaard alternatiewe bestaan (`~/Documents/Magenta`, `~/.venv`, ens.).
2. As die gebruiker 'n ander eksterne skyf of gids wil gebruik (en die verstek nie bestaan nie), vra in eenvoudige taal waar die modelle gestoor mag word (met `~/Documents/Magenta` as aanbevole verstek).
3. **Symlinks waar nodig:** `mrt` en die C++-app soek altyd onder `~/Documents/Magenta/magenta-rt-v3/`. As die modelle elders gestoor word (bv. `/Volumes/data1/AI_Gerelateerd/AI_Models/Magenta`), verseker dat die symlink bestaan:
   ```bash
   mkdir -p "<MODEL_BASE>/Magenta"
   ln -sfn "<MODEL_BASE>/Magenta" "$HOME/Documents/Magenta"
   ```
   Verifieer met `ls -la ~/Documents/Magenta`.

---

## Stap 2: Python 3.12 & `magenta-rt[mlx]`

1. As `~/venv/venv3.12` (of gekose Python 3.12 venv) nog nie bestaan nie, skep dit outomaties (met `uv venv --python 3.12` of `python3.12 -m venv`).
2. Kontroleer of `magenta-rt` en `mlx` reeds geïnstalleer is:
   ```bash
   "<VENV>/bin/python" --version
   "<VENV>/bin/pip" list | grep -iE "magenta-rt|mlx"
   ```
3. Indien afwesig:
   - As die lokale repo bestaan: `"<VENV>/bin/pip" install -e "<REPO>[mlx]"`
   - Andersins vanaf PyPI: `"<VENV>/bin/pip" install "magenta-rt[mlx]"`

---

## Stap 3: Modelle & Hulpbronne (`mrt3_base`)

Kontroleer of die volgende reeds onder `~/Documents/Magenta/magenta-rt-v3/` bestaan:
- `resources/musiccoca/` (`.tflite`-lêers + `spm.model`)
- `resources/spectrostream/spectrostream_encoder_step.mlxfn` + `spectrostream_encoder_step_state.safetensors`
- `models/mrt3_base/mrt3_base.mlxfn` + `mrt3_base_state.safetensors`

Indien enige deel ontbreek, laai dit outomaties af:
```bash
"<VENV>/bin/mrt" models init --a2a
"<VENV>/bin/mrt" models download mrt3_base --a2a
```

---

## Stap 4: Desktop-app (`MRT3 - Hello A2A.app`)

### Opsie A: Bou vanaf bronkode (opsioneel)
Probeer slegs as die lokale repo, `node` en `cmake` beskikbaar is:
1. Kontroleer Metal-kompileerder:
   ```bash
   DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer xcrun -sdk macosx metal --version
   ```
   - As `MetalToolchain` ontbreek en outomatiese aflaai (`xcodebuild -downloadComponent MetalToolchain`) faal of hang, gaan dadelik oor na **Opsie B**.
2. Konfigureer en bou:
   ```bash
   cd "<REPO>"
   cmake . -B build
   DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer cmake --build build --target deploy_mrt3_hello_a2a -j10
   ```
   Resultaat word geplaas in `~/Applications/MRT3 - Hello A2A.app`.

### Opsie B: Outomatiese terugval na GitHub Releases
As die Xcode/CMake-bou om enige rede faal (of as daar geen lokale repo/Xcode is nie):
1. Haal die nuutste MRT3-vrystelling op vanaf GitHub Releases:
   `https://api.github.com/repos/magenta/magenta-realtime/releases/latest` (of soek vir die nuutste release met `Hello A2A` / `MRT3` `.dmg` of `.zip` bate).
2. Laai die `.dmg`/`.zip` af na `/tmp/`, koppel of pak dit uit, en kopieer `MRT3 - Hello A2A.app` na `~/Applications/`.
3. Verwyder kwarantyn-eienskappe (`xattr -dr com.apple.quarantine "$HOME/Applications/MRT3 - Hello A2A.app"`) en pas ad-hoc-ondertekening toe indien nodig (`codesign --force --deep --sign - ...`).
4. Skryf in die ouditlog of Opsie A of Opsie B gebruik is.

---

## Stap 5: Voorkomende Fixes & Sanity Checks

### 5.1 Voorkomende `NSUserDefaults`-kontrole
Voorkom die bekende fout *"Couldn't load mrt3_base.mlxfn: its files are missing or incomplete."*:
- Kontroleer `defaults read com.google.mrt3.hello_a2a MagentaRT_ModelFolderPath`.
- As dit op `.../models/mrt3_base` (die subgids) in plaas van `.../models` (die hoofgids) staan, verwyder daardie sleutels sodat die app na `~/Documents/Magenta/magenta-rt-v3/models` terugval:
  ```bash
  defaults delete com.google.mrt3.hello_a2a MagentaRT_ModelFolderBookmark 2>/dev/null || true
  defaults delete com.google.mrt3.hello_a2a MagentaRT_ModelFolderPath 2>/dev/null || true
  ```

### 5.2 Python / MLX Sanity Check
Genereer 'n tydelike 2-sekonde toets-WAV in `/tmp/mrt3_test_in.wav` en toets `mrt mlx generate`:
```bash
"<VENV>/bin/python" -c "import numpy as np, soundfile as sf; sr=48000; t=np.linspace(0,2,sr*2,endpoint=False); sf.write('/tmp/mrt3_test_in.wav', 0.2*np.sin(2*np.pi*220*t), sr)"
"<VENV>/bin/mrt" mlx generate --model=mrt3_base --input-audio /tmp/mrt3_test_in.wav --duration 2.0 --prompt "acoustic guitar" --role bass -o /tmp/mrt3_test_out.wav
rm -f /tmp/mrt3_test_in.wav /tmp/mrt3_test_out.wav
```
Bevestig dat `mrt3_base.mlxfn` (`216 state arrays`), `spectrostream_encoder_step.mlxfn` (`40 encoder state arrays`) en uitvoer-WAV sonder foute slaag.

### 5.3 Desktop-app Sanity Check (normale GUI-modus)
Sluit enige ou `hello_a2a`-prosesse (`killall hello_a2a 2>/dev/null || true`) en begin die geïnstalleerde binêr sonder argumente vir ~12 sekondes om sy laai-log te verifieer:
```bash
"$HOME/Applications/MRT3 - Hello A2A.app/Contents/MacOS/hello_a2a" > /tmp/hello_a2a_check.log 2>&1 &
PID=$!
sleep 12
kill $PID 2>/dev/null || true
wait $PID 2>/dev/null || true
cat /tmp/hello_a2a_check.log
rm -f /tmp/hello_a2a_check.log
```
Bevestig al vier voorwaardes in die log:
1. `Loading exported MLX function: .../models/mrt3_base/mrt3_base.mlxfn` + `Loaded 216 state arrays.`
2. `Loading audio encoder: .../spectrostream_encoder_step.mlxfn` + `Loaded 40 audio encoder state arrays.`
3. `Initializing MusicCoCa engine` + `Warming up kernels...`
4. `WKWebView loaded`

As `Microphone authorization status` nie `3` is nie, lig die gebruiker in gewone Afrikaans in om **System Settings → Privacy & Security → Microphone** vir `MRT3 - Hello A2A` aan te skakel.

### 5.4 Finale Verslag aan Gebruiker
- Bevestig in eenvoudige Afrikaans dat beide die Python-omgewing en `MRT3 - Hello A2A.app` werk en `mrt3_base` suksesvol laai.
- Deel die ligging van die ouditloglêer.
- Noem slegs enige handmatige stappe as 'n toets macOS-toestemming vereis het.
