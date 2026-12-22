# Moves the new model downloads (21 Dec) into ComfyUI's shared models folder.
# LoRAs go into the loras ROOT (not loras\h3) so their names in the TEST/v8/v9 workflows stay exactly the same.
$D="C:\Users\JtMis\Downloads"; $M="C:\Users\JtMis\AppData\Local\Comfy-Desktop\ComfyUI-Shared\models"
$plan=[ordered]@{
 "diffusion_models"=@("dasiwa_minimax_h3_ref2va_v4_pruned_turbo_int8.safetensors","Minimax-h3_Singularity_ref2va_v1.3_int8.safetensors");
 "loras"=@("sakuga_staging_r16.safetensors","h3ANIMEE58AA8E6BC.3413f1b7586d4351c0caa67b815cb2a4.safetensors","Kinetic_SakugaV3.safetensors","Impact Flow v2.safetensors","DaSiWa-MMH3-Motion-Combat-Reasoning_r128.safetensors","minimax_h3_PDMD_DMAD_4step_r256_add_fro1_turbo_lora.safetensors","FlatAnime_MiniMax_H3.safetensors");
 "loras\wan"=@("NSFW-22-H-e8.safetensors");
 "loras\anima"=@("DynamicPoser_slider_ANIMA.safetensors");
 "checkpoints"=@("WAI-Nsfw-Illustrious-17.safetensors")
}
$log=@("run $(Get-Date)")
foreach($k in $plan.Keys){ $dst=Join-Path $M $k; New-Item -ItemType Directory -Force $dst | Out-Null
  foreach($f in $plan[$k]){ $s=Join-Path $D $f; $t=Join-Path $dst $f
    if(Test-Path -LiteralPath $t){ $log+="SKIP (already there) $f"; continue }
    if(Test-Path -LiteralPath $s){ try { Move-Item -LiteralPath $s -Destination $dst -ErrorAction Stop; $log+="moved $f -> $k" } catch { $log+="FAILED $f : $($_.Exception.Message)" } }
    else { $log+="MISSING $f" } } }
$log+="left in Downloads on purpose: minimax_h3_fl2va_pruned_int8_convrot + NSFW_ANIME_H3_V16 (already installed, duplicates), Qwen4 .strata (Strata model)"
$log | Out-File -Encoding utf8 C:\Users\JtMis\Documents\ComfyUI\move_models_2_log.txt; $log
