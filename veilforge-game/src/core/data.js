import {EXTRA} from './extra.js';
// Cast and stages. `art` ids match the artwork files.
export const ELEMENTS={fire:{n:'Fire',c:'#ff5a2b',beats:'grass'},water:{n:'Water',c:'#22b4ff',beats:'fire'},grass:{n:'Grass',c:'#52e08a',beats:'water'},storm:{n:'Storm',c:'#ffd21f',beats:'void'},void:{n:'Void',c:'#b583ff',beats:'storm'}};
export const RARITIES=['R','SR','SSR','UR','LR'];
export const RCOL={R:'#b9c3d6',SR:'#57b7ff',SSR:'#ffd24a',UR:'#ff4d5e',LR:'#f3ecff'};
const u=(id,name,title,rarity,el,role,hp,atk,def,spd,ult,sig,face,flip)=>({id,name,title,rarity,el,role,hp,atk,def,spd,ult,sig,face,flip:!!flip});
// face: eye line in % of the picture. flip: the portrait looks left, so mirror it on the player's side
// Fighters whose rules, story and banners are finished but whose battle sprites are not. They appear nowhere in the game.
// To let one in: put Grok's 30-pose sheet in art/spritesheets/<id>.jpg, run tools/sheets/grid.py <id>, and take the id out of this list
export const HOLD='asahi yomi kagari reika iori akemi ginka tsurara suzuha mikan kohana mugi rin toki sayo kaede'.split(' ');
const held_=id=>HOLD.includes(id);
export const ALL=[
u('nyxara','Nyxara Mikazuki','The Moon That Hunts','LR','void','Finisher',1320,225,96,118,'Moonfall','crescent',[55,24]),
u('kael','Homura Infernum','Heir of the Ember Throne','UR','fire','Vanguard',1360,196,108,100,'Dragonwake','pillar',[43,19]),
u('seraphine','Seraphine Shion','Archivist of Unwritten Deaths','UR','grass','Warden',1220,178,94,108,'Unwritten End','petals',[48,27]),
u('vorr','Vorr','The Unnamed','UR','storm','Bulwark',1520,182,124,84,'Star Chain','bolts',[56,27]),
u('mira','Mizuki','Duelist of the Black Tide','SSR','water','Duelist',1060,168,82,114,'Third Tide','waves',[51,19]),
u('rook','Shiden','The Last Report','SSR','storm','Marksman',980,178,70,108,'Ash Line','beam',[49,22]),
u('lunette','Kohaku','Nine-Ribbon Thief','SSR','grass','Skirmisher',1000,170,70,126,'Ribbon Theft','petals',[56,30]),
u('jin','Jin Kurogane','Rain Sword','SSR','fire','Duelist',1040,178,80,116,'Rain Cut','crescent',[49,25]),
u('halden','Garan','The Walking Shrine','SSR','grass','Warden',1280,146,112,76,'Planet Bead','orbs',[48,22]),
u('brine','Kairi','Kraken Oath','SR','water','Vanguard',940,140,76,98,'Kraken Wake','waves',[51,29]),
u('ylva','Fuyuka','Antler Mile','SR','water','Marksman',880,150,64,110,'Antler Shot','beam',[57,29]),
u('ivyne','Seiran','The Last Dose','SR','void','Warden',900,140,74,102,'Green Measure','bolts',[56,26]),
u('puck','Tetsu','Workshop Saint','SR','fire','Vanguard',980,136,88,88,'Steam Hammer','pillar',[55,28]),
u('wynn','Akari','Mend of the Gate','SR','grass','Warden',994,127,81,100,'Living Cut','petals',[54,30]),
u('aoi','Aoi Ren','First Form','R','fire','Duelist',820,124,66,97,'Academy Form','crescent',[41,26]),
u('pell','Tsubame','The Hawk’s Errand','R','storm','Skirmisher',760,118,58,112,'Hawk Dive','beam',[53,34]),
u('toma','Toma Arata','Ink Mile','R','storm','Skirmisher',752,121,53,120,'Mapped Step','beam',[46,25]),
// the sword women. Painted and named by Grok
u('shirase','Shirase Kuren','The Red Lotus Verdict','UR','fire','Finisher',1290,202,94,106,'Crimson Requiem','pillar',[52,22]),
u('renka','Renka Kuro','Colonel of the Last Parade','UR','void','Duelist',1240,192,98,112,'Ruby Lotus Severance','crescent',[56,20]),
u('emiri','Emiri Hisui','Jade Tide Breaker','SSR','grass','Finisher',1060,178,78,104,'Jade Tempest Cleave','petals',[57,23]),
u('mao','Mao Enka','Riot in Magenta','SSR','void','Skirmisher',1010,174,70,122,'Enka Ranbu','crescent',[59,24.5]),
u('hotaru','Hotaru Ame','Amber After the Storm','SSR','storm','Vanguard',1150,166,88,98,'Firefly Rain','bolts',[54,25]),
u('mio','Mio Aoba','Green Light Underwater','SSR','water','Duelist',1050,172,80,112,'Verdant Tide Breaker','waves',[53,23.5]),
u('beniko','Beniko Ran','Daughter of the Forge','SSR','fire','Bulwark',1260,154,108,84,'Crimson Phoenix Ascension','pillar',[52,22.5]),
u('suzume','Suzume Kogane','Wall of the West Road','SR','fire','Bulwark',1040,128,92,82,'Gatefall','pillar',[54,24]),
u('kotone','Kotone Kin','Huntress of Gold Leaf','SR','storm','Duelist',920,146,70,108,'Sunlit Arc','bolts',[55,23]),
u('yoru','Yoru Shiro','Midnight Sentry','SR','void','Finisher',930,148,74,100,'White Hour','crescent',[53,22]),
u('himari','Himari Rosa','Rose of the Ruined Shrine','SR','grass','Warden',980,130,82,94,'Briar Hymn','petals',[49,26]),
u('shizuku','Shizuku Rei','One Cold Drop','SR','water','Bulwark',1060,126,90,86,'Glacier Line','waves',[58,24.5]),
u('sora','Sora Ao','Knight Under Thunder','SR','storm','Vanguard',970,142,80,96,'Skybreak','bolts',[54,24.5]),
u('hinata','Hinata Ori','Orchard Guard','R','grass','Bulwark',860,112,74,88,'Autumn Stand','petals',[53,25]),
// Grok's mages, knives, beast-folk and elves. The five with `foe` lead an army: you fight them first, then they have a banner of their own
u('asahi','Asahi Kinugasa','The Last Morning','LR','storm','Warden',1380,196,102,112,'Dawn Without End','bolts',[52,24.5]),
{...u('yomi','Yomi Kurayami','The Voice Behind the Door','LR','void','Finisher',1340,222,92,114,'A Night With No Other Side','orbs',[49,23.5]),foe:'void'},
{...u('kagari','Kagari Enjo','Cantor of the Ash Forge','UR','fire','Finisher',1230,204,88,106,'Burn the Last Page','pillar',[51,26]),foe:'ash'},
{...u('reika','Reika Shimogami','The Winter Regent','UR','water','Warden',1340,180,106,96,'Coronation of Frost','waves',[51,23.5]),foe:'rime'},
{...u('iori','Iori Fukamori','Debt Collector of the Thornwild','UR','grass','Marksman',1180,200,82,116,'The Forest Is Owed','petals',[55,24.5]),foe:'thorn'},
{...u('akemi','Akemi Tsuruga','The Red Chain','UR','fire','Skirmisher',1200,194,90,122,'Red Thread, Cut','crescent',[52,23]),foe:'oni'},
u('ginka','Ginka Oogami','Howl Under the Aurora','UR','storm','Duelist',1260,198,92,118,'Aurora Hunt','bolts',[38,28]),
u('tsurara','Tsurara Yukimi','Icicle of the Upper Library','SSR','water','Warden',1080,152,90,98,'Quiet, Please','waves',[51,26.5]),
u('suzuha','Suzuha Yonaka','Bell of Midnight','SSR','water','Warden',1060,156,84,106,'Twelve Strokes','orbs',[53,26.5]),
u('mikan','Mikan Nekozuka','Two Knives, No Manners','SSR','storm','Skirmisher',1000,172,70,126,'Nine Lives Left','bolts',[53,28.5]),
u('kohana','Kohana Inukai','First Through the Hedge','SSR','grass','Vanguard',1180,160,92,98,'Good Girl, Bad Idea','petals',[50,26.5]),
u('mugi','Mugi Komahara','Sworn to Breakfast','SSR','fire','Vanguard',1160,164,90,100,'Golden Fetch','pillar',[45,28.5]),
u('rin','Rin Hagane','The First Quiet Knife','SSR','void','Skirmisher',1010,176,72,124,'No Second Cut','crescent',[55,22]),
u('toki','Toki Aosagi','The Second Quiet Knife','SSR','water','Marksman',990,180,70,110,'Heron Shot','beam',[44,24]),
u('sayo','Sayo Kasugai','The Third Quiet Knife','SSR','void','Duelist',1050,174,82,112,'Hour of the Thin Blade','crescent',[47,23]),
u('kaede','Kaede Oogami','Red Leaf, Long Run','SSR','fire','Marksman',1000,176,74,114,'Autumn Never Misses','beam',[46,24]),
{...u('dren','Kaien','The Split Current','SSR','water','Vanguard',1145,167,89,97,'Green Chain','waves',[52,24]),raid:true},
{...u('sable','Kuroha','The Quiet Gate','UR','void','Finisher',1248,201,94,112,'Mute Hook','crescent',[51,27]),raid:true},...EXTRA];
export const UNITS=ALL.filter(u=>!held_(u.id));
// People and things from the story. They are never summoned and never listed with your fighters.
const n=(id,name,title,rarity,el,role,hp,atk,def,spd,ult,sig='crescent')=>({...u(id,name,title,rarity,el,role,hp,atk,def,spd,ult,sig,[50,30]),cf:[50,34],npc:true});
// The five armies. Every army has the same eight jobs. An id is the army's letter and the job: foot, rfoot, tfoot, ofoot, vfoot.
// fx is what each army's weapons leave behind. air is the weather they bring. Names follow the story bible in Evol3/Veilforgev2
export const ARMIES=[
{id:'ash',p:'',n:'Ashen Legion',s:'Ash',boss:'kagari',el:null,air:'ash',t:'Soldiers with their names burned away. They fight with every element.'},
{id:'rime',p:'r',n:'Rimeguard',s:'Rime',boss:'reika',el:'water',air:'snow',fx:['slow',2],t:'Frozen guards of the north. Their hits chill you, so you act later.'},
{id:'thorn',p:'t',n:'Thornwild',s:'Thorn',boss:'iori',el:'grass',air:'rain',fx:['poison',2],t:'Hunters in beast skulls. Their hits poison, and poison stacks.'},
{id:'oni',p:'o',n:'Onikage Host',s:'Oni',boss:'akemi',el:'fire',air:'ember',fx:['burn',2],t:'Lacquered samurai of a drowned city. Their hits burn.'},
{id:'void',p:'v',n:'Voidsworn',s:'Void',boss:'yomi',el:'void',air:'void',fx:['mute',1],t:'The elite. Their hits can silence you, and then you can only strike.'}];
// job: name, title, rarity, Ashen element, role, health, attack, defence, speed, ultimate, look, where the mask is in the portrait
const JOBS={foot:['Footsoldier','One of many','R','fire','Vanguard',760,100,66,88,'Line Advance','crescent',[48,27]],pike:['Pikeman','Keeps you back','R','storm','Duelist',720,104,60,92,'Long Reach','beam',[48,39]],wall:['Bulwark','Does not step aside','R','grass','Bulwark',900,84,86,74,'Shut the Road','pillar',[49,27]],bolt:['Crossbow','Already aimed','R','storm','Marksman',680,108,52,98,'Loaded Twice','beam',[60,29]],
skulk:['Skulker','Behind you','R','void','Skirmisher',660,104,50,114,'Two Cuts','crescent',[48,28]],acol:['Acolyte','Reads the red page','SR','void','Warden',820,112,62,90,'Blood Script','orbs',[53,29]],serg:['Sergeant','Sounds the horn','SR','fire','Vanguard',1000,124,78,100,'Horn and Blade','crescent',[50,33]],brute:['Brute','Told to break it','SSR','fire','Finisher',1480,146,92,70,'Ground Verdict','pillar',[53,39]]};
const CALLED={tbolt:'Archer',obolt:'Archer',tacol:'Shaman'},SAID={racol:'Reads the old frost',tacol:'Reads the bones',oacol:'Reads the paper seals',vacol:'Reads what isn’t there'};
const SOLDIERS=ARMIES.flatMap(a=>Object.entries(JOBS).map(([k,[name,title,r,el,...x]])=>{const cf=x.pop();return{...n(a.p+k,`${a.s} ${CALLED[a.p+k]||name}`,SAID[a.p+k]||title,r,a.el||el,...x),cf,job:k,army:a.id}}));
export const NPCS=[
n('soren','Soren Hale','Message-runner of Ash Academy','R','storm','Skirmisher',800,118,60,110,'Answer'),n('juniper','Juniper Hale','Ship’s medic of the Mercy','SR','grass','Warden',900,130,70,104,'Roll Call'),n('cassian','Cassian Reeve','Binder','LR','void','Warden',1400,180,100,100,'Courtesy'),n('odessa','Odessa Kline','Marshal of Vesper','SSR','fire','Vanguard',1150,160,95,96,'Burn the Tents'),
n('rhea','Rhea Mal','The Correction','UR','fire','Duelist',1280,180,90,116,'Second Lesson'),n('maris','Maris Kade','Admiral of Caldera','UR','water','Marksman',1320,176,96,98,'With Regret','beam'),n('orla','Orla Venn','Keeper of Ash','SSR','fire','Skirmisher',1080,160,78,108,'Burned Map','pillar'),n('isolde','Isolde Quen','The True Word','UR','storm','Warden',1300,168,96,104,'Plain Truth','bolts'),
n('echo','Drill Echo','Half a breath late','R','void','Duelist',620,92,50,92,'Late Step'),n('husk','Thread-Hand','Something pulling','R','storm','Skirmisher',600,96,46,100,'Pull Under','bolts'),n('walker','Low Walker','Already fed','SR','water','Vanguard',900,118,70,84,'Salt Road','waves'),
...SOLDIERS,
n('roll','The Roll-Caller','It has your name','SSR','void','Warden',1500,128,80,78,'Attendance'),n('fever','Glass Fever','It walked off the quay','UR','grass','Skirmisher',1450,160,84,100,'Last Breath','petals'),n('door','The Door','Built from every call','LR','void','Finisher',1700,190,110,90,'Open Crown')];
export const POOL=UNITS.filter(u=>!u.raid); // raid fighters are earned, never summoned
export const byId=Object.fromEntries([...ALL,...NPCS].map(x=>[x.id,x]));
export const HERO='aoi'; // who strikes the veil; every player starts with them
export const STAGES=[
['Gate Drill',[['pell',1]],200],['Tetsu’s Alley',[['puck',3],['aoi',3]],200],['Captain on the Dock',[['pell',5],['brine',6],['aoi',5]],250],['Frost Mile',[['ylva',8],['pell',8],['brine',8]],250],
['Lantern Market',[['ivyne',11],['lunette',12],['puck',11]],300],['The Unnamed Gate',[['ylva',14],['vorr',16],['ivyne',14]],400],['Dragonheat',[['jin',18],['kael',20],['rook',18]],500],['Moonhunt',[['mira',20],['nyxara',22],['halden',20]],800],
['First Contact',[['foot',22],['foot',22],['pike',23]],300],['Crossbow Alley',[['bolt',24],['wall',25],['bolt',24]],300],['Knives at Dusk',[['skulk',26],['skulk',26],['skulk',27]],350],['The Red Page',[['wall',27],['acol',28],['pike',27]],350],
['Horn and Blade',[['foot',29],['serg',31],['bolt',29]],400],['Break the Gate',[['wall',31],['brute',32]],500],['The Whole Line',[['pike',32],['serg',33],['acol',32],['bolt',32]],600],['Ashen Legion',[['brute',40],['serg',41],['acol',40],['brute',40]],1000]].map(([name,foes,gems],i)=>({i,name,foes,gems,repeat:Math.round(gems*.3),xp:60+Math.min(i,11)*28}));
