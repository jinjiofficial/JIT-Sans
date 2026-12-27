'use strict';
const $ = id => document.getElementById(id);
const styles = Object.keys(cuts);
const root = document.documentElement;
const supported = new Set(codes.map(pair=>pair[0]));
const words = ['The quick brown fox jumps over the lazy dog.', 'JIT STUDIO  JIT VAULT  JIT FORGE', '0123456789   123.45   678.90'];
const headline = document.querySelector('h1');
let step = 2;
let selected = 54;
const tab = document.querySelectorAll.bind(document);
root.classList.toggle('dark',matchMedia('(prefers-color-scheme:dark)').matches);
$('theme').onclick=()=>root.classList.toggle('dark');
function fit(){
  headline.style.fontSize='100px';
  headline.style.fontSize=(headline.parentElement.clientWidth/headline.getBoundingClientRect().width*100)+'px';
}
function show(i){
  step=(i+6)%6;
  const style=styles[step];
  headline.style.fontWeight=cuts[style];
  $('current').textContent=style+'  '+cuts[style];
  tab('#steps button').forEach((b,j)=>b.setAttribute('aria-pressed',j===step));
  fit();
}
for (const [i,s] of styles.entries()){
  const w=cuts[s];
  for(const id of ['weight','gweight']) $(id).add(new Option(s+'  '+w,w));
  const btn=document.createElement('button');
  btn.setAttribute('aria-label',s);
  btn.title=s;
  btn.onclick=()=>show(i);
  $('steps').append(btn);
  const row=document.createElement('div');
  row.className='sampleRow';
  row.innerHTML='<span>'+w+' &nbsp; '+s+'</span><div style="font-weight:'+w+'"></div>';
  $('comparison').append(row);
  const file=document.createElement('div');
  file.className='download';
  file.innerHTML='<span>'+w+' &nbsp; '+s+'</span>';
  for(const ext of ['ttf','otf','woff2']){
    const a=document.createElement('a');
    a.href='fonts/JITSans-'+s+'.'+ext;
    a.download='JITSans-'+s+'.'+ext;
    a.textContent=ext.toUpperCase();
    a.setAttribute('aria-label',s+' '+ext);
    file.append(a);
  }
  $('files').append(file);
}
$('prev').onclick=()=>show(step-1);
$('next').onclick=()=>show(step+1);
show(2);
window.addEventListener('resize',fit);
Promise.all(styles.map(s=>document.fonts.load(cuts[s]+' 48px "JIT Sans"'))).then(fit).catch(()=>{
  $('status').textContent='Font files unavailable. Check the fonts folder.';
  headline.textContent='Font unavailable';
  fit();
});
const sample=$('sample');
function refresh(){
  const size=$('size').value;
  const tracking=$('track').value;
  $('sizeVal').textContent=size+' px';
  $('trackVal').textContent=tracking+'%';
  sample.style.fontSize=size+'px';
  sample.style.fontWeight=$('weight').value;
  sample.style.letterSpacing=tracking/100+'em';
  sample.style.fontVariantNumeric=$('tnum').checked?'tabular-nums':'normal';
  sample.style.height='auto';
  sample.style.height=Math.min(840,sample.scrollHeight+6)+'px';
  const invalid=Array.from(sample.value).some(c=>!supported.has(c.codePointAt(0))&&c!=='\n');
  $('status').textContent=invalid?'Unsupported characters use a fallback font.':'Edit the text above';
  tab('.sampleRow div').forEach(el=>{
    el.textContent=$('mirror').checked?sample.value:'Geometry, 0123456';
    el.style.fontVariantNumeric=$('tnum').checked?'tabular-nums':'normal';
  });
}
function reset(){
  $('size').value=Math.min(96,Math.round(innerWidth*.069)+12);
  $('weight').value=400;
  $('track').value=0;
  $('tnum').checked=false;
  $('mirror').checked=false;
  sample.value=words[0];
  refresh();
}
for (const id of ['weight','size','track','sample','tnum','mirror']) $(id).oninput=refresh;
['pangram','brand','numbers'].forEach((id,i)=>$(id).onclick=()=>{sample.value=words[i];refresh()});
$('reset').onclick=reset;
reset();
document.fonts.ready.then(refresh);
const hex=i=>'U+'+i.toString(16).toUpperCase().padStart(4,'0');
const invisible={32:'SPACE',160:'NBSP',173:'SHY'};
function inspect(n){
  selected=n;
  $('char').textContent=invisible[n]||String.fromCodePoint(n);
  $('char').style.fontSize=invisible[n]?'5vw':'';
  $('code').textContent=hex(n);
  $('name').textContent=codes.find(c=>c[0]===n)[1];
  for(const b of $('grid').children)b.setAttribute('aria-pressed',+b.dataset.n===n);
}
function filter(){
  const query=$('find').value;
  const list=codes.filter(([n,name])=>!query||(query.length===1?String.fromCodePoint(n)===query:
    (hex(n)+' '+name).includes(query.toUpperCase())));
  $('total').textContent=list.length+(list.length===1?' character':' characters');
  $('grid').replaceChildren();
  $('inspectEmpty')?.remove();
  document.querySelector('.inspect').hidden=!list.length;
  if(!list.length){$('grid').textContent='No matches';return}
  for (const [n,name] of list){
    const b=document.createElement('button');
    b.dataset.n=n;
    b.title=hex(n)+' '+name;
    b.setAttribute('aria-label',b.title);
    if(invisible[n])b.className='blank';
    b.textContent=invisible[n]||String.fromCodePoint(n);
    b.onclick=()=>inspect(n);
    $('grid').append(b);
  }
  inspect(list.some(c=>c[0]===selected)?selected:list[0][0]);
}
$('gweight').value=400;
$('gweight').oninput=()=>{$('grid').style.fontWeight=$('char').style.fontWeight=$('gweight').value};
$('gweight').oninput();
$('find').oninput=filter;
$('insert').onclick=()=>{
  sample.value=String.fromCodePoint(selected);
  $('weight').value=$('gweight').value;
  refresh();
  $('try').scrollIntoView();
  sample.focus({preventScroll:true});
};
filter();

