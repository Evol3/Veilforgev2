# Veilforge - install ComfyUI-Qwen-TTS (Qwen3-TTS voices: voice design, cloning, preset speakers, dialogue)
# Run from the ComfyUI Desktop terminal (it starts in the ComfyUI folder with the venv active):
#   powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\Documents\ComfyUI\install_qwen_tts.ps1"
# Safe while a render is running: it only adds packages and files. Restart ComfyUI afterwards to load the nodes.
# git is not installed on this PC, so the node is fetched as a GitHub zip.

$cui = (Get-Location).Path
Write-Host "ComfyUI folder: $cui" -ForegroundColor Cyan

# 1. custom node (zip download, no git needed)
$nodeDir = Join-Path $cui "custom_nodes\ComfyUI-Qwen-TTS"
if (!(Test-Path (Join-Path $nodeDir "nodes.py"))) {
  $zip = Join-Path $env:TEMP "comfyui-qwen-tts.zip"
  $tmp = Join-Path $env:TEMP "comfyui-qwen-tts"
  Invoke-WebRequest "https://github.com/flybirdxx/ComfyUI-Qwen-TTS/archive/refs/heads/main.zip" -OutFile $zip
  if (Test-Path $tmp) { Remove-Item $tmp -Recurse -Force }
  Expand-Archive $zip -DestinationPath $tmp
  $inner = Get-ChildItem $tmp -Directory | Select-Object -First 1
  Move-Item $inner.FullName $nodeDir
  Write-Host "Installed node to $nodeDir" -ForegroundColor Green
} else { Write-Host "Node already present at $nodeDir" }

# 2. dependencies - add missing ones only, never upgrade torch/transformers
python -c "import transformers, torch; print('transformers', transformers.__version__, '| torch', torch.__version__)"
python -m pip install librosa soundfile einops tiktoken sentencepiece sox onnxruntime

# 3. models (tokenizer + 1.7B Base for cloning, VoiceDesign, CustomVoice) into the folder the node reads
$md = python -c "import folder_paths; print(folder_paths.models_dir)"
$target = Join-Path $md "qwen-tts"
Write-Host "Downloading Qwen3-TTS models to $target" -ForegroundColor Cyan
python (Join-Path $nodeDir "download_models.py") --target $target

Write-Host "Done. Restart ComfyUI (Desktop: Restart button) to load the Qwen-TTS nodes." -ForegroundColor Green
