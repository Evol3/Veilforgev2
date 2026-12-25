// Plays a finished ultimate clip over the whole battle. A clip that is missing, slow or broken gives way to the film the game draws itself, so an ultimate never stops a fight
// clips approved without a voice. Take a fighter out once the owner has picked their voice
const UNSPOKEN=['ginka'];
const Clip={on:null,ready:{},
 has:id=>!!CLIPS[id],
 // called when a fight starts, so the clip is there before it is needed
 load(id){if(!CLIPS[id]||this.ready[id])return;const v=document.createElement('video');v.src=`art/c-${id}.mp4`;v.preload='auto';v.playsInline=true;v.setAttribute('playsinline','');v.className='clip';v.onerror=()=>{v.bad=1};this.ready[id]=v},
 // resolves true when the clip has been seen, 'cut' when a tap skipped it (the fighters then act it out themselves), false when it could not play
 play(id){this.load(id);const v=this.ready[id];if(!v||v.bad)return Promise.resolve(false);return new Promise(done=>{let over=false;const end=ok=>{if(over)return;over=true;clearTimeout(late);v.pause();v.onended=v.onplaying=null;v.classList.remove('see');v.remove();this.on=null;done(ok)};
  const late=setTimeout(()=>end(false),1800);v.onended=()=>end(true);v.onplaying=()=>{clearTimeout(late);if(!UNSPOKEN.includes(id))Voice.say(id,'ult',.35);v.classList.add('see')};v.muted=!S.sound;v.playbackRate=1;try{v.currentTime=0}catch{}$('gl').after(v);this.on=end;
  v.play().catch(()=>{v.muted=true;v.play().catch(()=>end(false))})})},
 // every clip ends in pure white. The same white lies over the fight for a moment, then breaks along slanted cuts and flies apart, so clip and hit are one movement
 white(c='#fff'){const e=document.createElement('div');e.className='glare';e.style.setProperty('--el',c);e.innerHTML='<i></i>'.repeat(6);$('gl').after(e);setTimeout(()=>e.remove(),900)},
 skip(){if(!this.on)return false;this.on('cut');return true}};
