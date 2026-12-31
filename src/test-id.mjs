import {readFileSync} from "node:fs";
import {strict as assert} from "node:assert";
import {runInNewContext} from "node:vm";
const ids=JSON.parse(readFileSync('registro.json','utf8'));
for (const file of ['Tastiera.html','web/index.html']){
 const html=readFileSync(file,'utf8');
 const rows=JSON.parse(html.split('<script id=data type=application/json>')[1].split('</script>')[0]).rows;
 const source=html.split('const privateRows=')[1].split('let offset=')[0];
 const ctx={rows};
 runInNewContext('const privateRows='+source,ctx);
 for(const [id,code] of Object.entries(ids)){
  const ch=String.fromCodePoint(parseInt(code.slice(2),16));
  const text='ΑΛΕΞΑΝΔΡΟΥ '+ch+' M͡A '+ch+' 𐨗';
  const data=ctx.encode(text);
  assert.equal(data.format,'legendae/1');
  assert.equal(ctx.decode({...data,format:'tituli/1'}),text);
  assert.equal(data.parts[1].id,id);
  assert.equal(ctx.decode(JSON.parse(JSON.stringify(data))),text);
 }
 assert.throws(()=>ctx.decode({format:'tituli/1',parts:[{id:'missing'}]}));
 assert.throws(()=>ctx.encode('\uE010'));
 console.log(file,Object.keys(ids).length,'ID, salvataggio e lettura OK')
}
for(const file of ['Tastiera.html','web/index.html']){
 const html=readFileSync(file,'utf8')
 const rows=JSON.parse(html.split('<script id=data type=application/json>')[1].split('</script>')[0]).rows
 const section={},series={},q={},typeField={}
 const cards={replaceChildren(){},append(){}}, count={}
 const ctx={rows,series,q,typeField,el:id=>({section,cards,count}[id]||{}),preview:()=>null, document:{createElement:()=>({append(){}})}}
 runInNewContext('function render('+html.split('function render(')[1].split("\nel('prev').onclick")[0],ctx)
 function results(group,sub='all',query='',type=''){
  series.value=group;section.value=sub;q.value=query;typeField.value=type
  ctx.render();return count.textContent
 }
 assert.equal(results('hellenistic'),'1–36 di 1705')
 assert.equal(results('hellenistic','pella','119'),'1–1 di 1')
 assert.equal(results('hellenistic','bigr'),'1–36 di 473')
 assert.equal(results('hellenistic','greek'),'1–5 di 5')
 assert.equal(results('rrc'),'1–36 di 84')
 assert.notEqual(results('rrc','all','','244/1'),'Nessuna corrispondenza')
}
for (const file of ['Tastiera.html','web/index.html']){
 const html=readFileSync(file,'utf8')
 const samples=JSON.parse(html.split('<script id=data type=application/json>')[1].split('</script>')[0]).samples
 const widgets={examples:{},section:{}},series={},box={setSelectionRange(){}}
 const ctx={el:key=>widgets[key],series,box,samples,reset(){}}
 runInNewContext('function example()'+html.split('function example()')[1].split('function reset()')[0],ctx)
 const expected=[['rrc','all'],['hellenistic','pella'],['hellenistic','bigr'],['hellenistic','bigr'],['unicode','all']]
 assert.equal(samples.length,expected.length)
 expected.forEach(([group,section],i)=>{
   widgets.examples.selectedIndex=i
   ctx.example()
   assert.equal(series.value,group);assert.equal(widgets.section.value,section);assert.equal(box.value,samples[i])
 })
 assert.ok(samples[0].includes('R͡O͡M͡A') && samples[1].includes('ΑΛΕΞΑΝΔΡΟΥ'))
}
