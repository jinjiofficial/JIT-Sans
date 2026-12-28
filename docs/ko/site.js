'use strict';
const $ = id => document.getElementById(id);
const styles = Object.keys(cuts);
const root = document.documentElement;
// Use the Unicode syllable-name algorithm instead of shipping 11,172 labels.
const initials='G GG N D DD R M B BB S SS - J JJ C K T P H'.replace('-', '').split(' ');
const vowels='A AE YA YAE EO E YEO YE O WA WAE OE YO U WEO WE WI YU EU YI I'.split(' ');
const finals=' G GG GS N NJ NH D L LG LM LB LS LT LP LH M B BS S SS NG J C K T P H'.split(' ');
for(let i=0;i<11172;i++){
  const name=initials[Math.floor(i/588)]+vowels[Math.floor(i/28)%21]+finals[i%28];
  codes.push([0xac00+i,'HANGUL SYLLABLE '+name]);
}
const supported = new Set(codes.map(pair=>pair[0]));
const headline = document.querySelector('h1');
const words = ['The quick brown fox jumps over the lazy dog.', 'JIT STUDIO  JIT VAULT  JIT FORGE', '0123456789   123.45   678.90', headline.textContent, 'JIT SANS v0.2.0 — 한국어 지원'];
let step = 2;
let selected = 54;
const tab = document.querySelectorAll.bind(document);
root.classList.toggle('dark',matchMedia('(prefers-color-scheme:dark)').matches);
$('theme').onclick=()=>root.classList.toggle('dark');

function show(i){
  step=(i+6)%6;
  const style=styles[step];
  headline.style.fontWeight=cuts[style];
  $('current').textContent=style+'  '+cuts[style];
  tab('#steps button').forEach((b,j)=>b.setAttribute('aria-pressed',j===step));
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
  $('files')?.append(file);
}
$('prev').onclick=()=>show(step-1);
$('next').onclick=()=>show(step+1);
show(2);
Promise.all(styles.map(s=>document.fonts.load(cuts[s]+' 48px "JIT Sans"'))).catch(()=>{
  $('status').textContent='글꼴을 불러올 수 없습니다. fonts 폴더를 확인하세요.';
  headline.setAttribute('title', $('status').textContent);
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
  $('status').textContent=invalid?'지원하지 않는 문자는 대체 글꼴로 표시됩니다.':'위 문장을 직접 바꿔 보세요.';
  tab('.sampleRow div').forEach(el=>{
    el.textContent=$('mirror').checked?sample.value:'기하학, Studio 6';
    el.style.fontVariantNumeric=$('tnum').checked?'tabular-nums':'normal';
  });
}
function reset(){
  $('size').value=Math.min(96,Math.round(innerWidth*.069)+12);
  $('weight').value=400;
  $('track').value=0;
  $('tnum').checked=false;
  $('mirror').checked=false;
  sample.value=words[3];
  refresh();
}
for (const id of ['weight','size','track','sample','tnum','mirror']) $(id).oninput=refresh;
['pangram','brand','numbers','korean','mixed'].forEach((id,i)=>$(id).onclick=()=>{sample.value=words[i];refresh()});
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
const pageSize=120;
let matches=[];
function filter(){
  const query=$('find').value.normalize('NFC');
  const range=$('range').value;
  matches=codes.filter(([n,name])=>{
    const kind=n>=0xac00?'hangul':name.startsWith('HANGUL ')?'jamo':'other';
    return (range==='all'||kind===range) && (!query||(query.length===1?String.fromCodePoint(n)===query:
      (hex(n)+' '+name).includes(query.toUpperCase())));
  });
  $('total').textContent=matches.length.toLocaleString('ko-KR')+'자';
  $('page').replaceChildren();
  for(let i=0;i<matches.length;i+=pageSize){
    const last=matches[Math.min(i+pageSize,matches.length)-1][0];
    const label=hex(matches[i][0])+' – '+hex(last);
    $('page').add(new Option(label,i));
  }
  showPage(0);
}
function showPage(index){
  $('page').selectedIndex=index;
  const start=index*pageSize;
  const list=matches.slice(start,start+pageSize);
  $('backPage').disabled=index===0;
  $('nextPage').disabled=start+pageSize>=matches.length;
  $('page').disabled=!matches.length;
  $('grid').replaceChildren();
  $('inspectEmpty')?.remove();
  document.querySelector('.inspect').hidden=!list.length;
  if(!list.length){$('grid').textContent='검색 결과가 없습니다.';return}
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
$('range').onchange=filter;
$('page').onchange=()=>showPage($('page').selectedIndex);
$('backPage').onclick=()=>showPage($('page').selectedIndex-1);
$('nextPage').onclick=()=>showPage($('page').selectedIndex+1);
$('insert').onclick=()=>{
  sample.value=String.fromCodePoint(selected);
  $('weight').value=$('gweight').value;
  refresh();
  $('try').scrollIntoView();
  sample.focus({preventScroll:true});
};
filter();

