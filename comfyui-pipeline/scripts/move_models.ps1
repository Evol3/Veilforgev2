$D="C:\Users\JtMis\Downloads"; $M="C:\Users\JtMis\AppData\Local\Comfy-Desktop\ComfyUI-Shared\models"
$plan=@{
 "diffusion_models"=@("10Eros_Max_h3_TURBO-hybrid_beta5_w4a8_14gb_optimized.safetensors","dasiwa_minimax_h3_ref2va_v4_pruned_int8.safetensors","lustify-v10-krea-turbo-fp8.safetensors");
 "checkpoints"=@("AAM_XL_Anime_Mix.safetensors","10Eros_v1.4_fp8mixed_learned.safetensors");
 "loras\h3"=@("NSFW_ANIME_H3_V16-step00002250.safetensors","H3_VBVR_Pro-V2.safetensors","bounceV07_fl2va-000230_Intense.safetensors","H3_slop_bounce.safetensors","ass_jiggle_H3_i2v_v1.0.safetensors");
 "loras\ltx"=@("LTX2.3_DMD_fro99-avgrank47.safetensors","DR34ML4Y_LT3X_V3.safetensors","bellydance_abg_animation_10Eros_i2v_v1.0.safetensors");
 "loras\wan"=@("SmoothXXXAnimation_High.safetensors","SmoothXXXAnimation_Low.safetensors","DR34ML4Y_I2V_14B_HIGH_V2.safetensors","DR34ML4Y_I2V_14B_LOW_V2.safetensors","NSFW-22-L-e8.safetensors","bounce_test_LowNoise-000005.safetensors")
}
$log=@()
foreach($k in $plan.Keys){ $dst=Join-Path $M $k; New-Item -ItemType Directory -Force $dst | Out-Null
  foreach($f in $plan[$k]){ $s=Join-Path $D $f; if(Test-Path $s){ Move-Item -LiteralPath $s -Destination $dst -Force; $log+="moved $f -> $k" } else { $log+="MISSING $f" } } }
$log | Out-File -Encoding utf8 C:\Users\JtMis\Documents\ComfyUI\move_models_log.txt; $log
