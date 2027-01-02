export const PI=Math.PI,S=(cam,a={},o={})=>({cam,a,...o});
export const W=(k,o)=>['w',k,o],M=(k,o)=>['m',k,o],Cl=(k,o)=>['c',k,o],Lo=(k,o)=>['l',k,o],X=(...v)=>['x',...v];
export const at=b=>(cam,a={},o={})=>S(cam,a,{...b,...o,p:{...(b.p||{}),...(o.p||{})}});
export const lerp=(a,b,u)=>a+(b-a)*u,cl=u=>Math.max(0,Math.min(1,u)),es=u=>{u=cl(u);return u*u*(3-2*u)},sin=Math.sin;
