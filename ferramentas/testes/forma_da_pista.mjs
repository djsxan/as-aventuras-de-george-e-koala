import fs from 'fs';
let s=fs.readFileSync('/home/claude/work/v2/city_a.js','utf8'); const i=s.indexOf('// Pista do Aterro, tra'); const j=s.indexOf('function skDentro');
const pre="const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));";
const f=new Function(pre+s.slice(i,j)+";return {skHM,skRails,SKP}"); const M=f();
let t=performance.now(),n=0; const A=[]; for(let v=-24;v<=24;v+=0.05)for(let u=-9;u<=9;u+=0.05){A.push(M.skHM(u,v));n++} t=performance.now()-t;
console.log('chamadas',n,'us/chamada',(t*1000/n).toFixed(3));
const ref='/tmp/real/forma.json', R=JSON.stringify(M.skRails());
if(process.argv[2]==='grava'){fs.writeFileSync(ref,JSON.stringify({A:A.map(x=>+x.toFixed(6)),R}));console.log('forma gravada')}
else{const r=JSON.parse(fs.readFileSync(ref));let mx=0,k=0;A.forEach((x,i)=>{const d=Math.abs(x-r.A[i]);if(d>1e-5)k++;mx=Math.max(mx,d)});console.log('pontos diferentes',k,'maior',mx.toFixed(6),'corrimaos iguais',r.R===R)}
if(process.argv[2]==='onde'){const r=JSON.parse(fs.readFileSync(ref));const W=361;const c={};A.forEach((x,i)=>{if(Math.abs(x-r.A[i])>1e-5){const u=Math.round(-9+(i%W)*0.05),v=Math.round(-24+Math.floor(i/W)*0.05);c[u+','+v]=(c[u+','+v]||0)+1}});console.log(JSON.stringify(c).slice(0,900));}
