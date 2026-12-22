# Moves RIFE + AnimeSharp (and fp16 VAE / DaSiWa v5 once their downloads finish) into ComfyUI's shared models folder.
$D="C:\Users\JtMis\Downloads"; $M="C:\Users\JtMis\AppData\Local\Comfy-Desktop\ComfyUI-Shared\models"
$plan=[ordered]@{
 "frame_interpolation"=@("rife_v4.26.safetensors");
 "upscale_models"=@("2x-AnimeSharpV4_RCAN.safetensors");
 "vae"=@("minimax_h3_video_vae_fp16.safetensors");
 "diffusion_models"=@("dasiwa_minimax_h3_ref2va_v5xs_pruned_graviton_int8_row-wise_convrot_runtime_mixed.safetensors")
}
$log=@("run $(Get-Date)")
foreach($k in $plan.Keys){ $dst=Join-Path $M $k; New-Item -ItemType Directory -Force $dst | Out-Null
  foreach($f in $plan[$k]){ $s=Join-Path $D $f; $t=Join-Path $dst $f
    if(Test-Path -LiteralPath $t){ $log+="already there: $f"; continue }
    if(Test-Path -LiteralPath $s){ try { Move-Item -LiteralPath $s -Destination $dst -ErrorAction Stop; $log+="moved $f -> $k" } catch { $log+="FAILED $f : $($_.Exception.Message)" } }
    elseif(Test-Path -LiteralPath ($s+".opdownload")){ $log+="STILL DOWNLOADING (run me again later): $f" }
    else { $log+="MISSING $f" } } }
$log | Out-File -Encoding utf8 C:\Users\JtMis\Documents\ComfyUI\move_models_3_log.txt; $log
