#!/bin/bash
# Einmal pro neuer Arbeitsumgebung starten
W="$(cd "$(dirname "$0")" && pwd)"; export TTS=${TTS:-/home/claude/tts}; mkdir -p "$TTS"
(cd "$W" && [ -d node_modules/@napi-rs/canvas ] || (cd "$W" && npm init -y >/dev/null && npm i --no-save @napi-rs/canvas 2>&1 | tail -1))
python3 -c "import sherpa_onnx" 2>/dev/null || pip install --break-system-packages "sherpa-onnx==1.13.8" 2>&1 | tail -1
python3 -c "import mido,soundfile,scipy" 2>/dev/null || pip install --break-system-packages mido soundfile scipy numpy 2>&1 | tail -1
[ -f /usr/share/sounds/sf2/FluidR3_GM.sf2 ] && which fluidsynth >/dev/null || (apt-get update -qq; apt-get install -y -qq fluidsynth fluid-soundfont-gm) 2>&1 | tail -1
R=https://github.com/k2-fsa/sherpa-onnx/releases/download
cd "$TTS"; [ -d kokoro-multi-lang-v1_0 ] || (curl -sSL -o k.tar.bz2 $R/tts-models/kokoro-multi-lang-v1_0.tar.bz2 && tar xjf k.tar.bz2 && rm k.tar.bz2)
[ -d sherpa-onnx-whisper-base ] || (curl -sSL -o w.tar.bz2 $R/asr-models/sherpa-onnx-whisper-base.tar.bz2 && tar xjf w.tar.bz2 && rm w.tar.bz2)
ls "$TTS"; fc-list | grep -cE "Inter-Black|Anton-Regular"
