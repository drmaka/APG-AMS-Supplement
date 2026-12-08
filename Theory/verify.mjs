// Run with node verify.mjs
import assert from 'node:assert/strict';
let seed=42; function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
const P=[1,1.5,2,3,4], norm=(z,p)=>Math.pow(z.reduce((s,x)=>s+x**p,0),1/p), H=(z,p)=>{let a=z.map(x=>x**p),s=a.reduce((a,b)=>a+b,0);return -a.reduce((t,x)=>x?t+x/s*Math.log(x/s):t,0)};
let max=0,margin=0,cert=0,fail=0;const h=1e-5;
for(let i=0;i<1000;i++){let d=2+i%15,a=Array.from({length:d},()=>rand()*3),b=Array.from({length:d},()=>rand()*3);if(i%3===0)a[0]=0;let p=P[i%5],f=(z,t)=>Math.log(norm(z,t));max=Math.max(max,Math.abs((f(a,p+h)-f(a,p-h))/(2*h)+H(a,p)/p**2));margin=Math.max(margin,Math.abs(((f(a,p+h)-f(b,p+h))-(f(a,p-h)-f(b,p-h)))/(2*h)-(H(b,p)-H(a,p))/p**2));if(i%2===0)b=b.map(x=>x*10);if(norm(b,2)>Math.sqrt(d)*norm(a,2)){cert++;if(P.some(p=>norm(a,p)>=norm(b,p)))fail++}}
assert(max<1e-7&&margin<1e-7&&fail===0);
const counter=P.map(p=>({p,a:norm([1,1],p),b:norm([1.5,0],p)}));assert(counter[0].a>counter[0].b&&counter[2].a<counter[2].b);
console.log(JSON.stringify({seed:42,trials:1000,max_norm_error:max,max_margin_error:margin,certified_pairs:cert,violations:fail,counterexample:counter},null,2));