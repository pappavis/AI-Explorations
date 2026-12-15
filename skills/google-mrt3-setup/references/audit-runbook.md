# Ouditlog & Verwysings-Runbook (`google-mrt3-setup`)

Hierdie dokument bevat die volledige, chronologiese ouditlog van die oorspronklike MacminiM4-installasie (15 Des 2026) — van die eerste ondersoek-opdrag tot die finale GUI-verifikasie — plus bekende foute en hul oplossings. Gebruik dit as verwysing wanneer 'n ander AI-agent die installasie herhaal of foutspoor.

## 1. Verwysings-omgewing (MacminiM4)

- **Hardeware:** Apple M4 (nie Pro/Max nie)
- **Python venv:** `~/venv/venv3.12` (symlink `~/venv` → `/Volumes/data1/michiele/venv`), Python `3.12.15`
- **Model-basisgids:** `/Volumes/data1/AI_Gerelateerd/AI_Models`
  - Symlink: `~/Documents/Magenta` → `/Volumes/data1/AI_Gerelateerd/AI_Models/Magenta`
- **Lokale repo:** `/Volumes/data1/AI_Gerelateerd/github/muziek_gerelateerd/magenta-realtime`
- **Apps-gids:** `~/Applications` → `/Volumes/data1/michiele/Applications`
- **Bou-gereedskap:** `cmake 4.4.4`, `node v22.14.0`, `Xcode.app` met `MetalToolchain` (`Apple metal version 32023.922`)

---

## 2. Chronologiese Ouditlog (Eerste Opdrag → Finale Toets)

### Stap A — Ondersoek van paaie, symlinks, venv en pakkette
- **Opdragte:**
  - `ls -la /Volumes/data1/AI_Gerelateerd/github/muziek_gerelateerd/magenta-realtime ~/venv`
  - `ls -la ~/Documents/Magenta ~/Applications /Volumes/data1/AI_Gerelateerd/AI_Models/Magenta/magenta-rt-v3/models /Volumes/data1/AI_Gerelateerd/AI_Models/Magenta/magenta-rt-v3/resources`
  - `/Users/michiele/venv/venv3.12/bin/python --version && /Users/michiele/venv/venv3.12/bin/pip list | grep -iE "magenta|mlx|cmake"`
  - `sysctl -n machdep.cpu.brand_string`
- **Uitkoms:**
  - `Python 3.12.15`, `magenta-rt 3.0.0` (editable vanaf lokale repo), `mlx 0.32.1`, `mlx-metal 0.32.1`.
  - Symlinks `~/Documents/Magenta` en `~/Applications` reeds korrek opgestel.
  - `mrt3_base` (`mrt3_base.mlxfn` + `mrt3_base_state.safetensors`), `musiccoca` en `spectrostream` (`spectrostream_encoder_step.mlxfn`) teenwoordig.

### Stap B — Python / MLX Sanity Check met `mrt3_base`
- **Opdrag:**
  ```bash
  /Users/michiele/venv/venv3.12/bin/python -c "import numpy as np, soundfile as sf; sr=48000; t=np.linspace(0,2,sr*2,endpoint=False); sf.write('/tmp/test_in.wav', 0.2*np.sin(2*np.pi*220*t), sr)" && \
  /Users/michiele/venv/venv3.12/bin/mrt mlx generate --model=mrt3_base --input-audio /tmp/test_in.wav --duration 2.0 --prompt "acoustic guitar" --role bass -o /tmp/test_out.wav
  ```
- **Uitkoms (slaag, 17s):**
  - `Loading mlxfn: /Users/michiele/Documents/Magenta/magenta-rt-v3/models/mrt3_base/mrt3_base.mlxfn`
  - `Loaded 216 state arrays`
  - `Warm-up done (3.3s).`
  - `Loaded 40 encoder state arrays`
  - `Generated 49 frames in 3.7s (13.1 steps/s, 76.4 ms/step)`
  - `Saved to /tmp/test_out.wav (2.0s of audio)`

### Stap C — CMake-konfigurasie & `MetalToolchain`-fout
- **Opdrag 1:** `cmake . -B build`
  - **Uitkoms:** Konfigurasie geslaag (13s), het `mlx`, `sentencepiece`, `tensorflow-lite`, `max-sdk-base`, `pure-data`, `supercollider` opgestel.
  - **Waarskuwing:** `error: cannot execute tool 'metal' due to missing Metal Toolchain; use: xcodebuild -downloadComponent MetalToolchain`
- **Opdrag 2 (misluk):** `cmake --build build --target deploy_mrt3_hello_a2a -j10`
  - **Uitkoms:** `npm_install_root` het geslaag (`added 432 packages`), maar MLX Metal-kernels het gefaal weens ontbrekende `MetalToolchain`.
- **Oplossing (deur gebruiker uitgevoer):**
  - `xcodebuild -downloadComponent MetalToolchain`
  - Geverifieer met `DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer xcrun -sdk macosx metal --version` → `Apple metal version 32023.922`.

### Stap D — Suksesvolle Bou & Ontplooiing van `MRT3 - Hello A2A.app`
- **Opdrag:**
  ```bash
  cd /Volumes/data1/AI_Gerelateerd/github/muziek_gerelateerd/magenta-realtime && \
  DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer cmake --build build --target deploy_mrt3_hello_a2a -j10
  ```
- **Uitkoms (slaag, 4m28s):**
  - `[100%] Built target deploy_mrt3_hello_a2a`
  - Geïnstalleer na `~/Applications/MRT3 - Hello A2A.app` (met `Contents/MacOS/hello_a2a` en `mlx.metallib`).

### Stap E — CLI Sanity Check van `hello_a2a`
- **Opdrag:**
  ```bash
  "/Users/michiele/Applications/MRT3 - Hello A2A.app/Contents/MacOS/hello_a2a" \
    /Users/michiele/Documents/Magenta/magenta-rt-v3/models/mrt3_base \
    /Users/michiele/Documents/Magenta/magenta-rt-v3/resources/spectrostream/spectrostream_encoder_step.mlxfn
  ```
- **Uitkoms (slaag):**
  - `Microphone authorization status: 3`
  - `Bound input device 114: ok`
  - `Loading exported MLX function: .../mrt3_base.mlxfn` (`216 state arrays`)
  - `Loading audio encoder: .../spectrostream_encoder_step.mlxfn` (`40 audio encoder state arrays`)
  - `Initializing MusicCoCa engine` + `Warming up kernels...`

### Stap F — Oplossing van GUI-fout: *"Couldn't load mrt3_base.mlxfn: its files are missing or incomplete."*
- **Oorsaak:** In `com.google.mrt3.hello_a2a` (`NSUserDefaults`) was `MagentaRT_ModelFolderPath` gestel op `.../models/mrt3_base` i.p.v. `.../models`. `HelloA2aController.mm` (`selectModel:`) het toe `is_valid_model_dir(".../models/mrt3_base/mrt3_base.mlxfn")` nagegaan en gefaal omdat `mrt3_base.mlxfn` 'n lêer is.
- **Fix:**
  ```bash
  defaults delete com.google.mrt3.hello_a2a MagentaRT_ModelFolderBookmark
  defaults delete com.google.mrt3.hello_a2a MagentaRT_ModelFolderPath
  ```
- **Finale GUI-toets (sonder CLI-argumente, 12s):**
  - `killall hello_a2a 2>/dev/null || true`
  - `"/Users/michiele/Applications/MRT3 - Hello A2A.app/Contents/MacOS/hello_a2a"` (sonder argumente)
  - **Uitkoms (slaag):** Het outomaties `~/Documents/Magenta/magenta-rt-v3/models/mrt3_base/mrt3_base.mlxfn` (`216 state arrays`), `spectrostream_encoder_step.mlxfn` (`40 audio encoder state arrays`), `MusicCoCa` en `WKWebView` sonder enige foute gelaai.

---

## 3. Vinnige Foutsporingstabel vir Volgende AI-Agente

| Simptoom | Oorsaak | Oplossing |
|---|---|---|
| `cannot execute tool 'metal' due to missing Metal Toolchain` | `xcode-select` wys na CommandLineTools of `MetalToolchain` ontbreek | Gebruik `DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer`; indien steeds afwesig, val terug na GitHub Releases `.dmg`/`.zip` |
| `Couldn't load mrt3_base.mlxfn: its files are missing or incomplete.` | `MagentaRT_ModelFolderPath` in `NSUserDefaults` wys na `.../models/mrt3_base` i.p.v. `.../models` | Verwyder `MagentaRT_ModelFolderBookmark` & `MagentaRT_ModelFolderPath` uit `com.google.mrt3.hello_a2a` |
| `Microphone authorization status` ≠ `3` | macOS mikrofoon-toestemming nie toegestaan nie | Vra gebruiker om **System Settings → Privacy & Security → Microphone** vir die app te aktiveer |
| Geen modelle gevind nie | Modelle nie onder `~/Documents/Magenta/magenta-rt-v3/` nie | Skep symlink `~/Documents/Magenta` → `<AI_Models>/Magenta` of laat `mrt models init --a2a` & `mrt models download mrt3_base --a2a` loop |
