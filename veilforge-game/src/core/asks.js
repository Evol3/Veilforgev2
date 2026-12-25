// Asks. In this story nobody is ordered about: the Binder asks, and so do the fighters. Now and then one of them speaks up in the middle of a fight and wants to do something of their own.
// "Go" lets them, and it is worth something and costs something. "Not now" is a real answer too: they save their strength and the squad gains a spark. Either way they remember that somebody listened (friendship).
// Nothing stops while they ask. If the player simply plays on, the moment passes.
// Each fighter has their own two or three wishes, in their own words. A line stays under 60 characters.
export const ASK_GAP=2;
export const ASKS={
cover:{n:'Takes the hit',t:'They step in front of a hurt friend and guard'},
finish:{n:'Goes for the end',t:'They attack a weak enemy at once'},
risk:{n:'Goes further',t:'They lose 15% health and gain 45 energy'},
rest:{n:'Catches breath',t:'They skip a turn, heal 25% and guard'},
anger:{n:'Won’t hold back',t:'50 energy and power, but their armour is cracked'},
give:{n:'Shares strength',t:'They give 30 energy and the squad gains 2 sparks'}};
export const WISHES={
nyxara:{finish:'That one is already dead. Let me tell it.',risk:'Let me go into the dark. I know the way back.',anger:'It took one of us. I would like to answer.'},
kael:{cover:'BEHIND ME! That is not a request! …Is it all right?',anger:'You HURT one of MINE! Binder, let me BURN!',risk:'The dragon wants more. Shall I let it have some?'},
seraphine:{cover:'There is a line here I would rather take myself.',give:'I have a page to spare. May I?',rest:'Forgive me. I need to find my place.'},
vorr:{cover:'This one is a wall. May this one stand there?',rest:'This one would like to sit. A moment only.',anger:'They were small. This one asks to be a storm.'},
mira:{finish:'One more point on the table! Mine?',risk:'Double or nothing, Binder?'},
rook:{finish:'I’ve got the shot. One I can live with.',rest:'Need to change position. Cover me?',give:'I’ve got time. Somebody else can use it.'},
lunette:{give:'I stole a little something. Want some?',finish:'Ooh, that one’s wobbling! Can I? Can I?',risk:'I’ve got a terrible idea. Say yes.'},
jin:{finish:'Two draws. It will not feel the second.',risk:'The rain is with me. Let me walk into it.',anger:'I have buried enough friends. Let me go.'},
halden:{cover:'I am a heavy man. Let me stand there, child.',give:'I have tea left. And strength. Take some.',rest:'A mountain also rests. May I?'},
brine:{finish:'That one’s sinking. Let me help it along.',cover:'Not one of my crew. I’m going in.',risk:'The kraken wants its share. Do I pay?'},
ylva:{finish:'It is suffering. I will be quick.',rest:'I need to breathe out. Three heartbeats.'},
ivyne:{give:'I have one dose left. Do you consent?',risk:'I could test this on myself. Again.',cover:'Doctor’s orders. I’ll take that one.'},
puck:{risk:'I can push it past the red line. Wanna see?',finish:'It’s loose! One more knock! Please!',anger:'Right. NOW I’m using the big hammer.'},
wynn:{cover:'They sit down. I stand up. Agreed?',rest:'Hands are shaking. Give me one breath.',give:'I packed extra. Somebody take it.'},
aoi:{finish:'Leave it to me. Watch my feet.',risk:'I know I can go faster. Let me show you.',cover:'I froze once. I won’t now. Let me!'},
pell:{finish:'I’ve got a clear dive, Sugar. Say when.',give:'Special delivery! Who needs it most?',rest:'Ten seconds, Sugar. Kaze’s tired. Fine, I am.'},
toma:{give:'I found a shortcut! Take my turn’s worth!',risk:'If I run the edge… okay, this is a bad idea. Can I?',cover:'I know I’m small. I’m also closer!'},
dren:{cover:'Step back, kid. I’ll stand there this time.',finish:'Hold still, it says. Want me to stitch it?',anger:'Nobody gets left in there. Let me loose.'},
sable:{finish:'Hush now. Shall I close its eyes?',risk:'If I listen to all of them at once… may I?'},
shirase:{finish:'The verdict is clear. May I carry it out?',risk:'I will put my own name on the scale.'},
renka:{cover:'I am always the last to leave. Permission?',anger:'One of mine is down. Request to charge.',finish:'Target is open. Awaiting your order.'},
emiri:{finish:'It’s rooted to the spot! Let me cut it!',risk:'The wave’s coming anyway. Can I ride it?'},
mao:{risk:'Louder? Say louder. SAY LOUDER!',anger:'Oh, now you’ve ruined my SONG!'},
hotaru:{cover:'I’ve got the coat for it. Shall I?',anger:'I’m glowing, aren’t I. May I be angry?'},
mio:{finish:'It is out of breath. I am not.',rest:'I want to go under for a moment.'},
beniko:{cover:'I made this armour to be hit. Let it work.',risk:'Hotter. I can take it. Shall I?'},
suzume:{cover:'That’s my road they’re standing on. Let me.',rest:'Boots off for a moment. Then I hold again.'},
kotone:{finish:'The light is perfect. May I take it?',rest:'I would like to polish something. Briefly.'},
yoru:{finish:'I saw it limp. Nobody else did. Now?',rest:'Eyes closed for one round. Wake me.'},
himari:{give:'I sang to them this morning. Have a rose.',cover:'Thorns first, please. Let me stand there.'},
shizuku:{cover:'I am calm. They are not. Put me there.',finish:'One drop will do.'},
sora:{risk:'It’s right above me. Shall I call it?',finish:'Three seconds. I can end it in two.'},
hinata:{cover:'There’s room behind my shield. Say yes!',give:'Apple? It’s a good one. Honestly.'},
asahi:{give:'My hands are warm. Shall I share it round?',rest:'I got up very early. One little moment?'},
yomi:{finish:'It said “please”. Shall I say it back?',risk:'Let me open the door just a crack, sweetheart.'},
kagari:{risk:'There is a verse I never sing. Shall I?',anger:'Another name for the hymn. No. Not today.'},
reika:{finish:'I have counted. It has one move left. We have two.',give:'I planned for this. Take what you need.'},
iori:{finish:'Its debt is due today. May I collect?',rest:'The bow is thirsty. A moment, please.'},
akemi:{finish:'It came so close. May I hold it?',risk:'A little blood makes the chain run smoother.'},
ginka:{finish:'It’s bleeding! Let me chase it, cariño!',risk:'I’m bored. Let me stop being careful?',anger:'They touched the pack. Let. Me. Go.'},
tsurara:{rest:'I have two pages left. Please?',finish:'If I end it, will it be quiet?'},
suzuha:{give:'It is exactly the right time. Shall I ring?',cover:'I am never late. I can be there first.'},
mikan:{finish:'Dibs! Can I call dibs? I’m calling dibs!',risk:'I’ve got lives left. Probably. Go?'},
kohana:{cover:'Me! Me first! Can I go first?',risk:'What’s behind that one? Can I look?'},
mugi:{cover:'I swore an oath about this. Can I?',rest:'I have a bun in my pocket. One bite?',give:'I saved you some breakfast!'},
rin:{finish:'Nobody’s looking. One cut?',rest:'I was never here. One round.'},
toki:{finish:'I have waited for this. One breath?',rest:'I want to stand very still for a moment.'},
sayo:{finish:'It dropped its guard. How rude. May I?',cover:'I pay my debts. Let me stand in front.'}};
const life_=u=>u.hp/u.max;
// who could ask for what right now: [fighter, wish, the one it is about]
export function wishes(b){const mine=b.side(0),foes=b.side(1),l=[];for(const u of mine){const w=WISHES[u.id];if(!w||u.st.stun||u.st.mute||u.rest)continue;for(const k in w){if(b.asked.has(u.id+k))continue;
  if(k==='cover'){const t=mine.find(f=>f!==u&&life_(f)<.5&&life_(u)>.45&&foes.some(e=>b.queue.includes(e)&&!e.broken&&!e.st.stun&&e.aim===f.k));if(t)l.push([u,k,t])}
  else if(k==='finish'){const t=foes.find(f=>life_(f)<.24&&!(f.sh>0));if(t)l.push([u,k,t])}
  else if(k==='risk'){if(life_(u)>.6&&u.en>=35&&u.en<=70)l.push([u,k,u])}
  else if(k==='rest'){if(life_(u)<.4)l.push([u,k,u])}
  else if(k==='anger'){if(b.fell&&u.en<100)l.push([u,k,u])}
  else if(k==='give'&&b.sp<2&&u.en>=30&&u.en<90)l.push([u,k,u])}}return l}
