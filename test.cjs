const assert=require('node:assert/strict');
const source=require('node:fs').readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0];
const build=require('node:vm').runInNewContext(source.split('function count')[0]+';build',{document:{getElementById:()=>({})}});
let count=0;
const v={idea:'A kitten climbs a tree',ending:'It curls up.',beats:'',avoid:'',lock:'White paws',speech:'Hi'};
for(const pace of ['auto','3','5'])for (const seconds of [8,10,15,30,45,60])for(let style=0;style<6;style++)for(let model=0;model<5;model++)for(let camera=0;camera<5;camera++)for(let sound=0;sound<4;sound++){
 Object.assign(v,{seconds,style,model,camera,sound,pace});
 const [text,n]=build(v);
 assert(!text.includes('undefined'));
 for(const s of [v.idea,v.ending,v.lock])assert(text.includes(s));
 const spans=[...text.matchAll(/^(\d+)–(\d+)s/gm)];
 assert.equal(spans.length,n);
 if(pace!=='auto')assert.equal(n,Math.ceil(seconds/Number(pace)));
 let end=0;
 for(const [,a,b] of spans){assert.equal(+a,end);assert(+b-Number(a)>=2);end=+b}
 assert.equal(end,seconds);count++;
}
v.beats='Approach\nClimb';
assert(build(v)[0].includes('40–60s  It curls up.'));
assert.throws(()=>build({...v,seconds:8,beats:'One\nTwo\nThree\nFour'}),/Allow/);
console.log(count,'combinations and custom beats passed');
const {parseTimeline,clipText}=require('node:vm').runInNewContext(source.split('function count')[0]+';({parseTimeline,clipText})',{document:{getElementById:()=>({})}});
for(const seconds of [8,10,15,30,45,60])for(const pace of ['auto','3','5']){
 const [body,n]=build({...v,seconds,pace,beats:''});
 const text='Create a '+seconds+'-second 9:16 video at 1080p.\n\n'+body;
 const plan=parseTimeline(text);
 assert.equal(plan.items.length,n);
 plan.items.forEach(({start,end,action},i)=>{
   const prompt=clipText(plan,i);
   assert(prompt.startsWith('Create a '+(end-start)+'-second '));
   assert(prompt.includes(action)&&prompt.includes(v.lock));
 });
 assert.equal(parseTimeline(text.replace('00–','01–')),null);
}
console.log('Scene parser and clip exports passed');
