const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const code=fs.readFileSync('dist/app.js','utf8');
const context=vm.createContext({localStorage:{getItem:()=>null},URL,Intl,Date,crypto:global.crypto,console,assert});
vm.runInContext(code.slice(0,code.indexOf("document.addEventListener('click'"))+
`
assert.equal(BUILDINGS.length,20);
assert.equal(FOODS.length,18);
assert(FOODS.every(f=>byId(f.building)));
assert.equal(nextClass(DEFAULT,{date:'2026-12-30',time:'03:18'}).date,'2027-01-27');
assert.equal(nextClass(DEFAULT,{date:'2027-03-24',time:'08:00'}).date,'2027-04-07');
assert.equal(nextClass(DEFAULT,{date:'2027-05-15',time:'08:00'}),null);
assert.equal(nextClass(DEFAULT,{date:'2027-01-27',time:'14:01'}).date,'2027-02-03');
assert.equal(formatTime('14:00'),'2:00 PM');
assert.equal(valid({...DEFAULT[0],days:[]}),0);
assert(!valid({...DEFAULT[0],end:'12:00'}));
assert.equal(new URL(mapsDirections('Thornton Hall','J. Paul Leonard Library')).searchParams.get('travelmode'),'walking');
assert.equal(new URL(mapsDirections('Thornton Hall','')).searchParams.has('origin'),false);
assert.equal(loadSchedule()[0].code,'DEMO 101');
let apple=new URL(appleDirections('Thornton Hall','J. Paul Leonard Library'));
assert.equal(apple.host,'maps.apple.com');assert.equal(apple.searchParams.get('mode'),'walking');
assert(apple.searchParams.get('destination').startsWith('Thornton Hall'));
assert(apple.searchParams.get('source').startsWith('J. Paul Leonard Library'));
assert(!new URL(appleDirections('Thornton Hall')).searchParams.has('source'));
mapProvider='apple';assert.equal(new URL(mapsDirections('Thornton Hall')).host,'maps.apple.com');mapProvider='google';
console.log('17 schedule, map and food logic checks passed.');
`,context);
