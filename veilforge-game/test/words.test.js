import test from 'node:test';import assert from 'node:assert';import {SCENES} from '../src/core/story.js';import {WORDS} from '../src/core/words.js';
const lines=SCENES.flatMap(b=>[...b.pre,...b.post].map(l=>({b,l})));
test('every story word is explained once, on a line that says it',()=>{const got=lines.filter(x=>x.l.word);assert.equal(got.length,WORDS.length);for(const{l}of got){const w=WORDS.find(w=>w[0]===l.word.n);assert.ok(w[1].test(l.text),w[0]);assert.ok(!l.win)}});
test('the notes stay short and plain',()=>{for(const[n,,t]of WORDS){assert.ok(t.length<=110,n);assert.ok(/^[A-Z].*\.$/.test(t),n)}});
test('the bells the story counts can be heard',()=>{const n=lines.filter(x=>x.l.bell).length;assert.ok(n>=30,n+' bells');assert.ok(lines.find(x=>x.b.ch===1&&x.b.j===4&&x.l.bell),'the first one, in 1-5')});
