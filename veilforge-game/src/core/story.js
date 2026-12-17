// The story. Ten chapters, 66 fights. Plain text so it is easy to edit:
// #number|title|place|what it is about      =fight title|background|enemies|options      S: a spoken line
// a line with no name is narration          / what follows happens after the fight       ?choice|value:label|value:label
// [choice=value] in front of a line shows it only to players who chose that. [art=id] shows it once that fighter is out of HOLD in data.js
import {byId,ARMIES,HOLD} from './data.js';
// Raise this when the story is replaced by a different one. Small edits don't need it
export const STORY_V=1;
export const VOICES={S:'soren',J:'juniper',T:'toma',P:'pell',A:'aoi',W:'wynn',N:'nyxara',Q:'seraphine',L:'lunette',B:'brine',U:'puck',F:'ylva',G:'halden',I:'ivyne',R:'rook',K:'jin',M:'mira',H:'kael',V:'vorr',C:'cassian',O:'odessa',X:'sable',D:'dren',E:'rhea',Y:'maris',Z:'orla',Iq:'isolde',Rc:'roll',Dr:'door',
Reika:'reika',Kagari:'kagari',Iori:'iori',Akemi:'akemi',Yomi:'yomi',Drill:'Drill Master',Voice:'A voice',Stu:'Student',Head:'Headmaster',Clerk:'Vesper clerk',Sail:'Sailor',Kid:'Small boy',Off:'Officer',Ilen:'Ilen, a nurse',Wom:'Old woman',Cook:'Camp cook'};
const TEXT=`
#1|The Name That Answered|Ash Academy|The drill yard starts answering back, and it knows Soren’s name.
=The Late Step|aoi|echo,echo
The front rank steps. A beat later, something else does.
Drill: Again. On my count.
S: Morning packet for the… why did it step twice?
T: Because there’s one more step than there are people.
Voice: Soren Hale.
Every head turns to the stair.
S: I didn’t say anything.
P: Neither did we. There’s something standing in your gap.
/
Drill: Who taught it our drill?
T: Nobody. I think it’s been listening.
S: It said my name like I was late.
P: You are late.
=The Second Blade|aoi|aoi
Aoi draws the steel he isn’t allowed to carry inside the gate.
A: Behind me, all of you. I’m first in this yard.
A second Aoi draws, half a breath late, its edge turned the wrong way.
T: Well, that one’s second.
S: It copies you. Do something you’re bad at.
A: I’m not bad at anything.
S: Then we have a problem.
/
The echo stops with its blade at Aoi’s throat, then comes apart.
A: It could have finished that.
S: Maybe it only wanted to know if it could.
A: Nobody tells anyone I was slow.
T: You weren’t slow. You were just also there.
=Thin Stone|aoi|husk,husk|hp.75
Three students sink to the ankle. The stone doesn’t crack. It goes thin.
Stu: It’s got my boots. It’s got my boots!
T: It’s a line, not a hole. I’ll ink it. Don’t step where it’s wet.
S: Give me your hand.
T: Soren. You’re standing on it.
He is. The stone holds him.
S: Give me your hand faster.
/
W: Hold still. I’m cutting the boots, not you.
The students come free. One grey thread stays hanging in the air.
S: What is that?
W: Somebody’s work. Don’t pull it.
S: Somebody’s?
W: Beasts don’t weave.
=The Fast-Day Bell|wynn|echo,echo,echo,echo
The bell rings. Nobody is on the rope.
Voice: Two. A pause. One short.
T: That’s the kitchen’s ring for fast days. Strangers don’t know that one.
P: My hawk won’t go up, and there are more of them than us.
S: It knows my name. Let’s see whose name it gives back.
W: Hale. I told you not to…
Soren strikes the thread. The veil opens, and somebody steps out of it.
/
S: It came. I called, and somebody came.
W: An echo came. It fights like the one it was taken from, and it isn’t them. Learn that first.
S: Can I do it again?
W: Yes. That’s the part I don’t like.
Head: Your name was not said here today, Hale. You will forget that it was.
S: Yes, sir.
He doesn’t.
=Flat Grass|pell|walker,husk,husk
Before dawn the practice field lies flat, combed towards the coast. There is no wind.
P: Something went through here. Low. It didn’t feed.
S: What doesn’t feed?
P: Something that’s already been fed.
Her hawk drops to her glove. There is salt on its beak.
P: Salt. We’re two days from the sea.
S: Tsubame. The grass is getting up.
/
P: It wasn’t hunting us. We were in its way.
S: In its way to where?
P: The water. Remember the angle. I think we’ll be walking it.
=The Roll-Caller|aoi|echo,roll,echo|boss
Soren is signing for the evening packet. The courtyard clears its throat.
Rc: Soren Hale. Present.
S: What do you want?
Rc: Juniper Hale.
The pen stops.
S: She drowned. It’s been a year. The book is closed.
Rc: Juniper Hale. Present.
A: Get behind me.
S: No. Next to you.
/
It comes apart thread by thread. The last one is still counting: two, a pause, one short.
S: That’s how she knocked on my door. When she’d stolen bread on a fast day.
Pale light cuts a crescent into the academy steps. A woman in black is standing on it. Nobody heard the gate.
N: I came for the one who answered.
W: And if he isn’t here?
N: Then you’d be the second person to lie to him.
S: Who was the first?
N: Whoever told you she was dead.
#2|The Quiet Gate|Under the academy|An archive nobody is allowed to read, and a letter that should not know his name.
=Under the Index|seraphine|husk,husk,echo
Below the library there is a second library. The door has no handle on this side.
T: I’ve mapped this building four times. This room has never been here.
N: It was here. You were asked not to see it.
S: Is my sister in a book down there?
N: Somebody wrote down the night her ship was lost. I want to know who told them before it happened.
Something on the shelves turns a page by itself.
S: I hate this already.
/
T: They were guarding the M shelf. Just the M shelf.
S: M for Mercy.
N: M for moon. But yours is fairer.
=Dates First|seraphine|seraphine,echo
A lamp is lit at the far desk. A woman in an ink-stained robe does not look up.
Q: Reader’s tickets.
S: We don’t have…
Q: Then you’re burglars, and I’m allowed to enjoy this.
T: That’s Seraphine Shion. She once failed the Headmaster for a smudge.
Q: Two smudges. Show me you can be trusted near paper.
/
Q: You fight like people who read the last page first.
S: The hospital ship. Please. What day was it lost?
Q: Dates first. Good. Nobody ever asks for the date.
She opens the ledger and stops.
Q: This entry was written the day before.
=A Warm Seal|seraphine|husk,foot,husk
The seal on the ledger is warm, like a cup somebody has just put down.
Q: Wax cools in an hour. I have been sitting here for nine.
S: So somebody sealed it through a locked room.
N: Through the veil. It’s a short walk if you have no manners.
T: What do we do?
Q: We read quickly.
/
Q: The order to sail is in our own hand. Vesper’s hand.
S: We sent her there?
Q: Somebody who learned to write here did. I know the loops. I taught nobody to make an R like that.
=Mute Hook|sable|sable|rounds4 survive
The lamp still burns. It has stopped making a sound.
Toma says something. Nothing comes out.
A woman stands between the shelves, turning a small hooked knife. One of her eyes is stitched shut.
N: Kuroha. Don’t try to win. Stay on your feet.
X: …
N: She says you’re loud.
/
Sound comes back all at once, like a dropped tray.
T: –and I said RUN!
S: We heard you. Just now.
N: She could have killed you. She was sent to count you.
=Dark Lanterns|sable|husk,husk,foot,echo
Every lantern on the stair goes out, one after another, from the bottom up.
Q: They want the ledger.
A: They can want it through me.
S: When did you get here?
A: It went quiet upstairs. I don’t like quiet.
Q: Mind the first editions. I mean it. I’ll haunt you.
/
A: That’s all of them.
Q: They burned a shelf.
S: The M shelf?
Q: The shelf beside it. They wanted to see which one I ran to.
=Kaien’s Green Chain|dren|pike,dren,husk|boss
A student is hanging in the archway, a hand’s width off the floor, pinned by stitches of green light.
D: Please don’t shout. He’s quite comfortable. I’m very neat.
S: Let him down.
D: You’re the one who calls. You have no idea how much lighter you’ve made my work.
W: Keep him busy. I can cut a thread if nobody is pulling it.
D: You must be the one who mends. I’ve been admiring your corrections.
/
D: Not finished. But that’s all right, I never am.
He steps backwards into the wall and isn’t there.
W: The boy’s alive. He dropped this.
A ribbon, stiff with salt. Soren knows the knot.
S: That’s Juniper’s.
There is a letter pinned under it. The handwriting is lovely.
C: “My dear Wren. Forgive the theatre. I should so like to talk about your sister.”
T: Who’s Wren?
S: Me. It’s what she called me. Nobody else ever did.
#3|What Walked Out|The north field|An army is told that it is only drilling.
=Call It a Drill|pell|walker,echo,echo
Four hundred people stand in a wet field with real swords.
Clerk: For the record, this is an exercise.
P: Exercises don’t have a hospital tent.
Clerk: It is a thorough exercise.
A: Who are we exercising against?
The far hedge stands up.
Clerk: …A thorough one.
/
A: Write down that we won the exercise.
Clerk: I’ll write that it concluded.
=No Drums|pell|bolt,skulk,husk
S: Why aren’t they using the drums?
P: Somebody told them not to. Drums carry.
S: Carry to who?
P: That’s the thing. My hawk sees men on the far side. They aren’t using drums either.
N: Two armies, being polite. Somebody is in the middle, listening for who breaks first.
/
T: They had Caldera coats and our boots.
S: Stolen?
T: Issued. The stamp’s still on them.
=The Field Tears|wynn|husk,walker,husk
The ground opens without a sound, a long clean line, like a letter being slit.
W: Get them out! Feet first, I don’t care how it looks!
S: Can you shut it?
W: I can stitch. I can’t do it while it’s still being cut.
N: It’s my light in there. Somebody has taught the veil my light.
/
W: It’s holding. It’s ugly, but it’s holding.
S: Nyxara. What did you mean, your light?
N: I had a moon once. There were people on it. Ask me again when I like you.
=Hawk Marks|pell|pell,husk,husk
Tsubame’s hawk circles three places in the field. Nothing is there.
P: She only does that over tears.
T: There’s no tear.
P: Not yet.
S: She sees them before they open?
P: She’s a very good hawk. And I think one of those marks is me.
/
P: I don’t enjoy stabbing myself.
A: You get used to it.
P: You lost to yours.
A: I was also there.
=Our Own Hand|seraphine|echo,wall,echo
Q: I’ve compared the seal on this field with the ledger. Same hand.
S: Whose?
Q: The best binder this academy ever produced. He used to leave me oranges.
Q: His name is Cassian Reeve. We were told that he died.
T: We’re told that a lot.
/
Q: He didn’t break our seals. He wrote them. Every door in Vesper has his hinge on it.
N: That’s him. That’s the one I’m going to kill.
=The Woman Who Drinks Sound|sable|husk,sable,husk|boss
The wind stops. Then the birds. Then Soren’s own breathing.
Kuroha walks across the field as though it were a carpet.
Soren looks at the hospital tent. At the pots. At the bell.
He picks up a ladle.
N: What are you doing?
He hits the biggest pot in the army as hard as he can. Kuroha flinches.
/
Four hundred people are banging on anything they own. Kuroha puts both hands over her ears and is gone.
T: We beat the quiet lady with soup.
S: Nobody writes a song about this.
Clerk: Hale. Orders from the Council. The woman with the crescent is to be bound as a weapon. You’ll read the words. She trusts you.
Nyxara says nothing. She is watching what his hands do.
?bind|burn:Burn the order|read:Read it aloud
[bind=burn]Soren holds it over the cook fire until his fingers hurt.
[bind=burn]N: That was stupid. Thank you.
[bind=read]S: “By order of Vesper, you are…” I’m sorry. I can’t say the rest.
[bind=read]N: You got further than I hoped.
N: I’m going after him alone. Don’t follow me, and don’t call my name unless you mean it.
#4|Harbour Oath|Saltkettle|A harbour town, a very polite enemy, and the last ship anyone sensible would hire.
=The Pier|brine|walker,pike,foot
The road runs out at a harbour that smells of tar and old arguments.
B: No.
S: I haven’t asked yet.
B: You’ve a map, a sad face and no money. No.
S: It’s my sister.
B: It’s always somebody’s sister. Is that thing on the pier with you?
S: No.
B: Then hold my hat.
/
B: You hold a hat badly. You fight all right.
U: Captain! The boiler’s fixed! Don’t touch the boiler!
B: That’s Tetsu. He keeps us afloat out of spite.
=A Polite Cannon|brine|bolt,maris,foot
One shot lands in the harbour mouth, exactly where it would do no harm.
Y: Good morning. Admiral Kade, for the Crown. I do apologise for the noise.
B: She’s blocking my harbour and saying sorry for it.
Y: You may all leave by sundown. I’ve had sandwiches sent to the quay.
T: There really are sandwiches.
A: Don’t eat the sandwiches!
T: It’s cucumber.
/
Y: Very well struck. Shall we say tomorrow?
U: I hate her. She’s so nice.
=The Stolen Book|lunette|lunette,husk
A girl with fox ears and far too many ribbons is sitting on Maris Kade’s strongbox.
L: Lost something? I’ve found it. That’s nearly the same as owning it.
S: Is that the harbour book?
L: Every ship in and out for two years. I’ve sold it to the Admiral once and the mayor twice.
S: I need one page.
L: Then you need one ribbon. Catch.
/
L: All right, all right! Mind the tails!
S: Mercy. Here. She sailed with forty beds and a Vesper escort.
L: Turn over.
S: The escort came back. Alone.
L: That page I didn’t sell. I don’t know why. It made my ears cold.
=Night Loading|puck|husk,skulk,husk,foot
They load in the dark. Tetsu carries one end of everything and complains at the other.
U: One day I’ll build a machine that shuts those holes. Big lever. Very loud.
S: Would it work?
U: It’d work better than you lot and your embroidery.
W: I heard that.
U: You were supposed to!
Something in the water bumps the hull, politely, three times.
/
B: The old girl’s had her supper, then.
S: What old girl?
A tentacle as thick as a mast slides back under the pier.
B: We have an arrangement. She takes a tenth.
=A Tear in the Hold|puck|husk,walker,husk
U: Captain! There’s a hole in the hold!
B: Is it letting water in?
U: It’s letting HANDS in!
T: Soren. That’s odd.
S: What is?
T: Nothing. It opened just when you called that last echo. Nothing.
/
U: Plugged it with a door. It was my door.
Toma writes the hour down, then turns the page over.
=Sundown|brine|wall,maris,bolt,foot|boss
The sun touches the water. The Admiral’s boats come in, in a perfectly straight line.
Y: I did say sundown.
B: You’d burn a town for a timetable?
Y: With very real regret. Form up, please.
S: Kairi. Are you with us or not?
B: I’m not with your flag. I don’t like your flag. But she’s in my harbour.
/
Y: How disappointing. Do keep the sandwiches.
B: Right. I’ll sail you. No flag, no salutes, and nobody calls me Captain but the crew.
O: Who’s in charge of this company?
Everybody looks at their shoes.
O: You, then. The one holding the hat. Captain Hale. Try not to die, the form takes a week.
#5|The Antler Mile|The winter road|Refugees on the ice, and a map that comes out wrong.
=The White Road|ylva|walker,walker
Two hundred people walk north with everything they own on sledges.
F: You’re walking on the river.
S: This is the road.
F: It’s the river. The road is there, under the bears.
T: Under the what?
F: They aren’t bears either.
/
F: Fuyuka. I hunt this mile. You may walk behind me, and you may not sing.
T: Was anyone going to sing?
F: People start. When they get cold.
=Should Have Stayed Frozen|ylva|husk,husk,husk,husk
Hands are coming up through the ice. They are very old hands.
F: They went through in my grandmother’s time. They should have stayed frozen.
S: What woke them?
F: Something’s been warm down there. Since the spring, maybe.
Toma counts on his fingers, and stops counting.
/
F: I knew one of the coats.
S: I’m sorry.
F: It was a good coat. Walk.
=The Shrine That Walked|halden|halden,walker
A stone shrine stands at the roadside. The refugees have hung it with ribbons.
Kid: It blinked.
S: It’s a statue.
Kid: It blinked AGAIN.
G: …I was asleep.
Everybody screams, including Aoi.
G: You have woken a monk in the middle of a nine-year breath. Show me it was important.
/
G: Hm. It was important.
F: I shot you once. Two winters ago. I thought you were an elk.
G: It tickled.
G: I am Garan. I will carry the old ones. I do not get tired. I only get slow.
=A Straggler|ylva|husk,walker,husk
Kid: My gran was behind us.
P: The hawk has her. She’s half a mile back, and she isn’t alone.
A: We’ll lose the light.
S: Then we’d better run.
F: One red mitten on the snow. Fresh. That way.
/
Wom: About time. I’ve been hitting them with a shovel.
G: I like her.
=Orla’s Fire|toma|pike,orla,acol
There is a fire on the ridge. It’s made of paper.
Z: Coast charts. Rather good ones. Whose hand is this?
T: Mine! That’s four years!
Z: Then I’m sorry. Truly. A country nobody can find can’t be invaded.
T: It can’t be LEFT, either! There are children down there!
Z: Yes. That’s the trouble with my work.
/
T: She got all of them. Every sheet.
S: Can you draw them again?
T: From memory. Give me the night, and don’t look over my shoulder.
=The Driven King|halden|pike,reika,!walker|boss
The ice is booming, a long way off, then not so far.
F: The old king. He never comes this low.
P: He isn’t coming. He’s being driven. There are men with torches behind him.
A: They’re herding a monster onto two hundred people?
F: Aim for the collar. Somebody has put a collar on him.
[art=reika]A woman in blue walks out of the snow behind him. The cold gets there first.
[art=reika]Reika: The collar is mine. So is this road.
[art=reika]F: …Aunt Reika?
[art=reika]Reika: The dead keep better order than you ever did, child. Turn back.
/
The great beast shakes off the broken collar, looks at them all, and goes home.
F: He’ll remember that. So will I.
[art=reika]Reika: Carry your warmth to the next gate, then. It will be cold there too.
[art=reika]She is gone before the snow settles.
That night Toma draws his map again. He marks every tear he has seen.
He lays the page over his list of hours. Every tear sits where one of Soren’s calls would land.
S: Finished?
T: Nearly. The ink ran. I’ll do it again.
He puts the page inside his coat.
#6|The Last Dose|Glassmarket|A city that locked its own gates, and one vial too few.
=The Gates Are Shut|ivyne|wall,bolt,husk
The gates of Glassmarket are shut, and they have been locked from the inside.
I: Nobody in. Nobody out. It isn’t cruelty, it’s arithmetic.
S: We’ve a mender with us.
I: Mending is for cuts. This is the glass fever. People go clear, and then they go.
W: Then you’re tired, and I’ve got two hands.
I: …The side door. Quickly. Don’t touch the walls.
/
I: Seiran. I measure the doses. That makes me the most hated woman in the city.
Ilen: Second most. I’m the one who brings the needles. Ilen. Hello.
=Rooftops|rook|rook,echo
The first shot takes Soren’s hat off. The second takes it further away.
R: That’s a warning. I’m good at those.
A: He missed twice!
R: I’ve been ordered to shoot anyone who climbs that wall. So far I’ve hit nine hats.
S: Then you’re on our side.
R: I’m on nobody’s side. I’m on a roof. Prove you’re worth coming down for.
/
R: Shiden. If anyone asks, I missed.
S: Anyone who?
R: Exactly.
=The Bakery Line|ivyne|husk,foot,husk
The bread queue goes round three corners. Something has joined the end of it.
T: Those two aren’t breathing on the glass.
Wom: They’ve been stood there since Tuesday. I thought they were just polite.
S: Everybody inside. Slowly. Keep your place in the line.
/
Wom: Do I still keep my place?
S: Yes.
Wom: Good lad.
=Fishlane|rook|walker,husk,walker
R: Movement on Fishlane. Big. Wet. Two of them.
I: There are forty beds on Fishlane.
S: How many shots have you got?
R: Eleven.
S: How many do you need?
R: With you lot in the way? Twelve.
/
R: Ten. I’m keeping one.
R: There was a woman on the far roof. Red hair. She wasn’t fighting. She was writing you down.
=One Vial|ivyne|skulk,echo,foot
There is one dose left in the case. There are two people who need it.
Ilen: It’s only a cough. Really. Give it to the boy.
I: Ilen. Show me your hand.
She holds it up. The lamp shines straight through it.
W: The gate’s breaking! We’ve no time for this!
/
I: I’ve chosen every day for a month. I can’t do this one. Not her.
Both of them are looking at Soren.
?dose|boy:Give it to the boy|ilen:Give it to Ilen
[dose=boy]Ilen smiles as if she’d won something.
[dose=boy]Ilen: Good. That’s what I’d have done.
[dose=ilen]Ilen: You shouldn’t have. You really shouldn’t have.
[dose=ilen]Ilen drinks it. She does not look at the other bed.
Across the street, a red-haired woman writes a line in her book and closes it.
=The Glass Fever|ivyne|kagari,fever,acol|boss
It comes down off the quay wall, green and clear, wearing the shapes of everyone it has taken.
I: That isn’t a sickness. Somebody made that.
[art=kagari]On the quay, a woman in red is reading aloud from a burning book.
[art=kagari]Kagari: “And the city was made clear, and nobody in it could hide.” Do you like it? It’s a first draft.
[art=kagari]I: You wrote a SICKNESS.
[art=kagari]Kagari: I write endings. Your city had such a long middle.
W: Can you kill a fever?
I: I’ve wanted to for a month. Let me try.
R: I kept one shot. I knew I’d want it.
/
It breaks like a window. For the first time in weeks the street smells of bread.
[art=kagari]Kagari: Too many survivors. I’ll fix it in the next verse.
[art=kagari]She shuts the book, and the quay burns where she was standing.
I: I’m coming with you. I want to be there when she runs out of pages.
R: I’m not coming with you. I’m just walking in the same direction.
#7|Red Orchard|The last dry bridge|One bridge, one swordsman, and the politest beating of Aoi’s life.
=Jin’s Gate|jin|jin,pike
It is raining on the bridge at Red Orchard. A man with two swords is standing in the middle of it.
K: Bridge is closed.
S: We’ve wounded.
K: Everyone has wounded. Last time I let the wounded through, half of them had knives.
A: We aren’t them.
K: That’s what they said. In that voice, too.
/
K: You stopped your blade. Just then. You had me.
A: You’d stopped yours first.
K: …Jin Kurogane. I lost a gate once. I don’t lose this one. Bring your wounded.
=Carts on the Span|jin|walker,wall,foot
Sixty carts. One bridge. Somebody’s goat.
K: Why is there a goat?
T: Nobody knows. It’s been with us since the river.
P: Riders! Both banks!
K: Keep the carts moving. If that goat stops, I’m throwing it in.
/
T: The goat bit one of them.
K: The goat can stay.
=The Far Bank|toma|husk,orla,husk
T: There’s a light on the far bank. Right where I marked…
S: Right where you marked what?
T: Where I’d guessed. A guess.
Z: You’ve redrawn them! From memory? Oh, that’s beautiful work. I’m so sorry.
T: You are NOT having this one!
/
S: You nearly got killed for one sheet of paper.
T: It’s a good sheet.
S: Toma. What’s on it?
T: Ask me tomorrow. Please.
=Until Dusk|jin|pike,foot,bolt,wall|rounds5 survive
K: We hold till dusk. Then they can’t see the planks.
A: And if we can’t hold?
K: Then you find out what sort of person you are. I did. I don’t recommend it.
Nobody has to win here. They only have to still be standing.
/
K: Dusk.
A: I counted six hundred of them.
K: Forty. But they were a good forty.
=The Ford|mira|acol,iori,skulk
The last cart breaks a wheel, in the water, naturally.
B: I could have sailed you round, you know.
S: You said the river was too shallow.
B: It IS too shallow. I’m only saying I could have.
G: I will be the bridge.
Garan walks into the river and sits down.
[art=iori]There is an arrow in the cart rail. Nobody heard it land.
[art=iori]Iori: The forest says you owe it a name. I only collect.
[art=iori]S: Whose name?
[art=iori]Iori: It isn’t fussy.
/
[art=iori]Iori: Keep them, then. The forest is patient. I’m not, but the forest is.
Kid: He’s smiling.
G: They are very light. And one of them is a goat.
=Second Lesson|aoi|wall,rhea,bolt|boss
A woman with red hair bows on the wet planks. She has put her notebook away.
E: Aoi Ren. First in the yard. I’ve read about you.
A: Then you know how this goes.
It takes her four moves. She lets him keep the sword.
E: That was the first lesson. You were looking at yourself. Would your friends like the second?
A: …Help me up.
/
E: Better. All of you. Much better.
A: Finish it, then. You had me.
E: I don’t kill people who are about to get good. It’s wasteful.
E: Captain Hale. My employer offers you your sister, alive. All he wants is where the moon-woman is.
S: I don’t know where she is.
E: I believe you. Would you have told me?
The rain is very loud on the planks.
S: Yes.
#8|Mercy, Wrecked|The black coast|The ship is there. So is the truth about it.
=Broken Timber|mira|husk,husk,walker
White paint, blistered to iron. You can still read the name.
T: M, E, R… it’s her, Soren.
S: I know. I painted that R. Juniper held the ladder.
B: Tide’s coming. If there’s anything in there, it knows we’re here.
/
S: The hole’s in the side. The rocks are at the front.
B: Aye. Rocks don’t do that. Ships do that.
=The Sunken Deck|mira|mira,husk
Half the deck is under water. Somebody is fencing on it, alone, very carefully.
M: Mind the third plank. There’s a man asleep under it.
S: Asleep?
M: I say asleep. I look after them. Somebody should.
S: My sister might be in there.
M: Everyone who comes here says that. Most of them have a sack. Show me your hands.
/
M: No sack. Good. I’m Mizuki.
M: There’s a man with a burning arm in the ribs of the ship. He’s sad, and he isn’t very good at it.
=He Was Told To|kael|kael,bolt
H: They said hold it, so I’m holding it. Don’t make a speech.
S: Who’s inside?
H: A medic. Bossy. She did my arm two days ago and told me I was an idiot.
S: That’s her. That’s my sister.
H: …Caldera promised me my kingdom back. It burned down. They said they could un-burn it.
A: And you believed them?
H: I really wanted to. Come on, then.
/
H: You hit like you mean it.
S: Let me past.
H: I’m thinking.
=Inside the Ribs|wynn|husk,husk,echo,husk
Inside, the ship is too long. The corridor has been going for some time.
W: We’re in the veil. It’s grown through her like roots.
From a long way down: two knocks. A pause. One short.
S: Juniper!
J: If that’s another one of you pretending to be my brother, I’ve got a bone saw!
/
J: Wren?
S: It’s me.
J: You’re taller. Why are you taller?
S: It’s been a year.
J: It’s been nine DAYS. I’ve been counting. I’ve been saying our names so I wouldn’t lose count.
=Three Sailors|dren|husk,foot,husk
J: There are others. Three of them. They’re in hospital blankets.
H: What’s he doing to them?
Green stitches, one after another. Somebody is whistling.
H: They’re sick. He’s sewing up sick people.
J: Now you’re getting it.
H: …Hold my coat.
/
W: Two. I’ve got two.
J: And the third?
Akari leaves the cut thread hanging where it is, and lights her lantern.
=Kaien|dren|skulk,dren,acol|boss
D: You’ve trodden on my stitching.
J: You’ve been stitching my PATIENTS.
D: They’d have been lost. I keep people where they are. It’s a kindness.
H: Cassian told you that, didn’t he. He told me one as well.
D: He says you call beautifully, Captain. He says he hardly has to push any more.
S: What does that mean?
D: Oh. Has nobody told you?
/
The burning arm closes on the chain, and the chain lets go first.
D: Unfinished. How annoying.
H: I’m not a hero. I just don’t like him.
J: You should know how she sank. It wasn’t Caldera. A Vesper captain lost his nerve in the dark and rammed us.
S: Our side.
J: And his side dressed up the bodies to look worse. So. I’ve had nine days to think about which of them I’m with.
J: Vesper. And I’m saying LESSER. Give me a sword, I’m not cargo.
#9|The Marshal’s Weather|The camp at Narrow Mercy|A storm that will not move, and a woman who never lies.
=Rain Sideways|vorr|walker,walker,husk
It has rained on the camp for eleven days. The rain only falls here.
O: That isn’t weather. Weather gets bored.
S: Marshal. What’s the plan?
O: We shut the strait. If I have to burn this camp to do it, I’ll burn it. I’m telling you now so that you can hate me early.
J: I hate you.
O: Good. Efficient. Something’s coming through the cook tent.
/
Cook: They got the onions.
O: We’ll avenge the onions.
=Every True Word|kael|echo,echo,skulk
A woman in grey walks in under a white flag. She has brought nothing but her voice.
Iq: A Vesper captain sank the Mercy. Your Council knew within the week.
The camp goes very quiet.
Iq: Nyxara is coming back. I don’t say why. I only say that she is.
T: Make her stop. Soren, make her stop talking.
Iq: You can’t. I’ve never told a lie in my life.
Somebody throws the first bench.
/
O: A riot. With no weapon, in four sentences. I should hire her.
=The Mess Line|puck|pike,husk,foot
U: Who hits a man with a ladle? That’s a COOKING tool!
A: Soren started it. In the field. It’s a tradition now.
S: There are Caldera coats in the crowd. They’re making it worse.
U: Can I use the hammer?
S: Gently.
U: It’s a HAMMER.
/
U: I was gentle. He’ll walk.
A: Which one?
U: Not that one.
=She Is Not a Price|toma|wall,bolt,echo
By dark, some of the officers have had an idea.
Off: They only want the girl. We hand her back, we get a ceasefire. It’s one person.
J: I’m standing here.
S: No.
Off: Captain, be reasonable…
S: I was. At the bridge. I was so reasonable I’d have given them anybody. I’m not doing that again. NO.
/
J: I could have said that myself.
S: I know.
J: You were right, though. I’m not saying it twice.
[dose=boy]J: You keep counting people. Who’s missing?
[dose=boy]S: A nurse called Ilen. She’d have liked you.
[dose=ilen]J: That nurse, Ilen. She’s been up for three nights. She says she owes somebody a bed.
=Green Flare|ylva|orla,akemi,foot
A green light climbs over the water. It isn’t one of ours.
F: Signal. They’ll have the range in a minute.
B: Sorry I’m late! There was a fleet in the way!
Fuyuka fires one arrow. The light goes out.
B: …Can she do that again?
F: Yes. Don’t ask me to at parties.
[art=akemi]A red chain comes out of the dark and wraps the signal bell. The bell stops.
[art=akemi]Akemi: No bells tonight. My soldiers are asleep on their feet, and I’d like to keep them that way.
/
[art=akemi]Akemi: Not bad. The storm wants its name back, by the way. Tell the man in chains I asked nicely.
Iq: One more true thing, Captain. I’ve been saving it.
Iq: Every name you’ve ever called out of the veil has pulled the door wider. Every single one. You’ve been building it for him.
S: That’s not…
He looks at Toma. Toma is looking at the floor.
T: I knew. Since the ice. I drew it three times, hoping I was wrong.
J: You did that? For ME?
=The Storm With No Name|vorr|husk,vorr,husk|boss hp0.95
The rain is falling upwards now. A man in chains stands in the middle of it.
V: It’s my storm. I gave it my name so that it would stop. It hasn’t stopped.
S: I can’t call you. There’s nothing to call.
V: No. That’s why I came here. You’re the only man alive who could get this wrong.
He holds out the end of the chain.
V: Hit me until it lets go.
/
For the first time in eleven days, there are stars.
V: Quiet. I’d forgotten.
O: We go at dawn. Captain, I have to ask. Do your echoes come with us?
Every one of them is looking at him. The ones he called, and the ones who came by themselves.
?calls|keep:Keep calling. We need them|stop:Not once more until it’s shut
[calls=keep]S: I’ve already opened it. I might as well have help shutting it.
[calls=keep]J: I’ll forgive you after. If there’s an after.
[calls=stop]S: Nobody new. Whoever’s here is here because they want to be.
[calls=stop]J: …All right. All right, Wren. I forgive you. Put your coat on.
#10|Narrow Mercy|The strait|Twelve fights on the water, and a door that Soren helped to build.
=The Last Map|toma|foot,orla,husk
Dawn. A dead moon is lying in the water, very still.
N: It followed me.
S: You came back.
[bind=burn]N: You burned a piece of paper for me once. I don’t forget things like that.
[bind=read]N: You stopped reading. I decided that counted.
Z: Good morning! I’ll need that last chart, I’m afraid.
T: Come and get it!
/
Z: Keep it, then. It’s the best thing you’ve done.
T: I know.
=The Plank|jin|acol,skulk,foot
K: Why is it always a bridge?
S: It’s a plank.
K: It’s a small bridge. I hold this one as well. Go on.
/
K: Nobody got past.
A: You sound surprised.
K: I’m practising.
=First in the Yard|aoi|wall,rhea,foot|boss
E: Aoi Ren. Third lesson?
A: I’ve been thinking about the first one. You said I was looking at myself.
E: And now?
A: Now I’m looking at your left foot.
She glances down. It’s enough.
/
Aoi’s blade stops a finger from her throat. Then he lowers it.
E: You should have finished that.
A: I don’t kill people who are about to get good.
E: …Oh, well STRUCK.
=No Room to Turn|brine|pike,walker,bolt
B: She can’t turn. That great ugly flagship. It’s too narrow, she can’t turn!
U: Neither can WE, Captain!
B: We don’t need to turn. We need to stop in the way. How’s the boiler?
U: DON’T TOUCH THE BOILER!
B: I’m going to touch the boiler.
/
U: You touched it.
B: We’re floating, aren’t we?
U: In two places!
=With Regret|mira|wall,maris,foot|boss
Y: Captain Kairi. You’ve parked on my fleet.
B: Will you go home if I ask you politely?
Y: I’d think far less of you.
M: There are people asleep down there. I’ll not have you stepping on them.
Y: Then let’s be quick, and careful.
/
Y: The fleet is yours for this mile. The sea, I think, is nobody’s.
B: I’m going to miss hating her.
=The Last Thread|dren|husk,dren,husk|boss
D: I’ve three more on the rail. If you rush me, I’ll make a mistake.
W: There’s a stitch in you.
D: I beg your pardon?
W: Under the collar. It’s older than the rest. It isn’t your work.
For once, Kaien has nothing to say.
/
Akari cuts it. It makes a sound like a held breath.
D: He said it was so that I’d stay for the lesson.
D: …How long have I been here?
=Bells, Boots and Names|wynn|husk,echo,husk,echo
S: She’s coming. Kuroha. You all know what to do.
L: I’ve stolen every bell in the camp. I’ve been waiting my whole LIFE for this.
P: What do we shout?
S: Names. Anybody’s. Everyone we’ve got.
/
Two thousand people are shouting names over the water. Some of them have been dead for years.
J: ILEN!
T: GOAT!
K: It doesn’t have a name.
T: It does NOW!
=Kuroha|sable|husk,sable,husk|boss
X: …
N: Yes. I know. It’s horrible. Stand still and I’ll shut it.
S: Shut what?
N: Her eye. The stitched one. It isn’t an eye. He put a door in her, and it’s aimed at my moon.
/
One clean cut. It doesn’t bleed. Kuroha touches her face.
X: It’s… quiet.
It’s the first thing anyone has ever heard her say.
=The True Word|seraphine|echo,isolde,echo|boss
Iq: You can’t win this. That’s true, and I’m sorry.
Q: It’s a true sentence with the date left off. You always leave the date off.
I: You told a dying city it was dying, and you left out that there was a cure. I remember.
Iq: Nobody asked me.
Q: I’m asking now.
/
Iq: He finished it yesterday. Beating me doesn’t un-finish it.
Q: Thank you. That’s the first useful thing you’ve said.
=The Dead Moon|nyxara|nyxara,echo,husk|hp.8
The moon in the water opens its eyes. It has Nyxara’s face.
N: That’s what he called out of it. That’s what’s been wearing my light.
S: We can go round.
N: No. I buried four thousand people there. I’m not going round them.
/
N: Goodnight. All of you. Goodnight.
Soren stands next to her and doesn’t say anything. It’s the right thing to say.
=Every Tear|halden|brute,yomi,serg|rounds5 survive
T: I’ve got all of them. Every tear, every call, in order. It’s the only map she didn’t burn.
J: How many?
T: A hundred and six.
S: Then I’ll mend a hundred and six. Akari, show me how to hold the needle.
G: We will stand here while you sew.
[art=yomi]The door stops listening to Cassian. It is listening to somebody else.
[art=yomi]Yomi: He thinks he built it. I let him. A door that size wants someone standing behind it.
[art=yomi]N: Yomi.
[art=yomi]Yomi: Little moon. Still angry. Good. It’s the only light you have left.
/
[art=yomi]Yomi: Oh, well sewn. Go on, then. Shut the last one. I have all the time there is.
S: A hundred and six.
W: Those are the worst stitches I’ve ever seen. They’ll hold.
=The Door|nyxara|echo,door,echo|boss hp0.85
A man in a neat coat is standing next to it. His hands are empty.
C: Wren. You made good time.
S: Don’t call me that.
C: I could stop this now, you know. Both fleets go home. All I ask is that we study the thing openly, and stop sewing it shut and pretending. It’s not unreasonable.
S: It isn’t. That’s what’s wrong with you.
J: You had forty beds rammed so that he’d miss me. Nobody gets to be reasonable after that.
C: I didn’t ram it. I only didn’t stop it. But I do see that it’s a fine distinction, from a bed.
The door opens. It’s made of every name that Soren ever called.
/
Soren puts his hands on the hinge. Nyxara cuts along the line he shows her. Once.
The strait closes like a book.
S: Juniper? JUNIPER!
J: I’m here. I’m on your foot. I’ve got you, I’m here.
On the far side, small and getting smaller, Nyxara has her back to them.
N: It isn’t goodbye. It isn’t a promise, either.
S: Say hello to him for us.
N: I was going to.
[calls=keep]J: All right. It’s after. I forgive you. Don’t let it go to your head.
[calls=stop]J: You kept your word. I noticed.
And from further away, quite calm, the last thing anyone hears:
C: You’ll open the next one yourselves. To get your prisoners back.
T: …He’s wrong, isn’t he?
Soren looks at the needle in his hand. Then at the hundred people who came when he called.
S: From now on, we mend as we go.
`;
// Who the soldiers of a chapter belong to: the first army in the first half, the second in the rest. A chapter with five mixes them all.
// In the text, foot pike wall bolt skulk acol serg brute mean that job in this chapter's army. husk, echo and walker are older stand-ins and become soldiers too. A ! keeps exactly who it names
export const CH_ARMY={1:['ash'],2:['rime','oni'],3:['ash','void'],4:['ash','void'],5:['rime'],6:['ash'],7:['thorn'],8:['ash'],9:['oni','void'],10:['ash','rime','thorn','oni','void']};
const STAND={husk:['foot','skulk','bolt','pike'],echo:['bolt','foot','pike','skulk'],walker:['wall','pike','acol','serg']};
// the drill echoes of chapter one are part of its story, so they stay
export const armyAt=(ch,j,size)=>{const l=CH_ARMY[ch]||['ash'];return l.length>2?l[j%l.length]:l[Math.min(l.length-1,Math.floor(j*l.length/size))]};
const enlist=(foes,ch,j,size)=>{const a=ARMIES.find(x=>x.id===armyAt(ch,j,size));return foes.map((id,k)=>{if(id[0]==='!')return id.slice(1);if(HOLD.includes(id))return a.p+(byId[id].rarity==='LR'?'brute':'serg');if(id==='echo'&&ch===1)return id;const l=STAND[id],job=l?l[(j+k)%l.length]:id;return byId[a.p+job]?.army?a.p+job:id})};
const FOE=s=>s.split(',');
export const CHAPTERS=[],SCENES=[];
{let c=null,b=null,side='pre';for(const raw of TEXT.split('\n')){const l=raw.trim();if(!l)continue;
  if(l[0]==='#'){const[n,title,place,about]=l.slice(1).split('|');c={n:+n,title,place,about,from:SCENES.length,size:0};CHAPTERS.push(c);continue}
  if(l[0]==='='){const[title,bg,foes,o='']=l.slice(1).split('|'),i=SCENES.length,j=c.size++,f=k=>+(o.match(new RegExp(k+'([\\d.]+)'))?.[1]||0),boss=/boss/.test(o);
    const lv=Math.round((c.n===10?28+j*.35:c.n===1?1+j*.4:4+(c.n-2)*3.2+j*.5));
    b={i,ch:c.n,j,title,bg,boss,foes:FOE(foes).map(id=>[id,Math.max(1,lv+(boss&&byId[id.replace('!','')].rarity==='R'?-2:0))]),opts:{boss,hp:(f('hp')||1)*(boss?1.3:1)*(c.n===1?.8:1.2+c.n*.03),...(f('rounds')?{rounds:f('rounds'),survive:/survive/.test(o)}:{}),...(boss?{bossRow:1}:{})},gems:boss?150:60,xp:45+Math.round(i*3),pre:[],post:[]};SCENES.push(b);side='pre';continue}
  if(l==='/'){side='post';continue}
  let line={},t=l;const w=t.match(/^\[(\w+)=(\w+)\]/);if(w){t=t.slice(w[0].length);if(w[1]==='art'){if(HOLD.includes(w[2]))continue}else line.if=[w[1],w[2]]}
  if(t[0]==='?'){const[key,...opts]=t.slice(1).split('|');line.ask=key;line.opts=opts.map(x=>{const k=x.indexOf(':');return[x.slice(0,k),x.slice(k+1)]})}
  else{const m=t.match(/^([A-Z][a-z]*): (.*)$/);if(m&&VOICES[m[1]]){line.who=VOICES[m[1]];line.text=m[2]}else line.text=t}
  b[side].push(line)}}
for(const b of SCENES){const c=CHAPTERS[b.ch-1],a=armyAt(b.ch,b.j,c.size);b.army=a;b.foes=enlist(b.foes.map(f=>f[0]),b.ch,b.j,c.size).map((id,k)=>[id,b.foes[k][1]])}
export const STORY_LEN=SCENES.length;
// the lines of a scene for this player, given the choices they made
export const linesFor=(lines,pick)=>lines.filter(l=>!l.if||pick[l.if[0]]===l.if[1]);
// people in a scene, so their pictures can load before it starts
export const castOf=b=>[...new Set([...b.pre,...b.post].map(l=>l.who).filter(w=>w&&byId[w]))];
