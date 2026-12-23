const $=i=>document.getElementById(i),v=i=>{const x=parseFloat($(i).value);return isFinite(x)?x:0},nf=(n,d=0)=>(n==0?0:n).toLocaleString('zh-TW',{minimumFractionDigits:d,maximumFractionDigits:d});
const show=(cls,big,rows)=>{$('big').className='big '+cls;$('big').textContent=big;$('dl').innerHTML=rows.map(r=>`<div><dt>${r[0]}</dt><dd>${r[1]}</dd></div>`).join('')};
const solve=(f,a,b)=>{for(let i=0;i<200;i++){const m=(a+b)/2;f(m)>0?a=m:b=m}return(a+b)/2};
const bad=()=>show('','請填寫數字',[]);
function start(f){const go=()=>f();document.querySelector('form').addEventListener('input',go);document.querySelector('form').addEventListener('submit',e=>e.preventDefault());go()}
