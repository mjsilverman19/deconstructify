// The workbench. A project starts as one sealed machine. The visitor pulls the lid off, lifts parts out
// to look at them, and drags them away to see what stops. It draws everything on one canvas.
function bench(cv,on={}){
const W_='#fffdf2',cx=cv.getContext('2d'),calm=matchMedia('(prefers-reduced-motion:reduce)').matches,G0=16,LB=36,F=(z,b=600)=>`${b} ${z}px 'Instrument Sans',system-ui,sans-serif`;
let ns=[],title='',e=0,eT=0,raf=0,up=-1,drag=null,last=0,step=0,pills=[],done=0,W=0,H=0,clock=0,born=0;
const make=(o,i)=>{let m;for(let q=0;q<20;q++){m=SC[o.s.kind][1](rng(o.s.key+q),o.s);if(o.s.kind!=='path'||m.way.length)break}return{...o,m,x:null,y:0,w:0,l:0,r:0,out:false,t:SC[o.s.kind][0]*(.3+i*.17)%SC[o.s.kind][0]}};
const T=()=>on.top??72,hot=()=>ns.findIndex(n=>n.out);
const grid=()=>{const N=ns.length||1,tray=ns.some(n=>n.out)?88:0,h=H-T()-16-tray;let b={w:0,C:1,R:1};for(let C=1;C<=Math.min(N,5);C++){const R=Math.ceil(N/C),w=Math.min((W-28-G0*(C-1))/C,((h-G0*(R-1))/R-LB)/.62,300);if(w>b.w)b={w,C,R}}b.w=Math.max(b.w,30);b.ew=b.w*mx(.8,1,e);b.eh=b.ew*.62+LB*e;b.gap=G0*e;b.mid=T()+h/2;return b};
const slot=(i,b)=>{const row=i/b.C|0,p=i%b.C,col=row%2?b.C-1-p:p;return[W/2+(col-(b.C-1)/2)*(b.ew+b.gap),b.mid+(row-(b.R-1)/2)*(b.eh+b.gap)]};
const big=()=>Math.min(W-28,(H-T()-22)/.62,680);
const wrap=(s,w,z)=>{cx.font=F(z);const out=[];let l='';for(const q of s.split(' ')){const n=l?l+' '+q:q;if(cx.measureText(n).width>w&&l){out.push(l);l=q}else l=n}out.push(l);if(out.length>2){out.length=2;out[1]+='…'}return out};
const tile=(n,i,state)=>{const w=n.w,h=w*.62+LB*n.l;if(w<4)return;cx.save();cx.translate(n.x,n.y);cx.rotate(n.r);const rad=Math.min(20,w*.1)*mx(.25,1,e);
 if(drag?.i===i){cx.shadowColor='#000c';cx.shadowBlur=34;cx.shadowOffsetY=16}box(-w/2,-h/2,w,h,rad,'#15171e');cx.shadowColor='transparent';
 cx.save();cx.beginPath();cx.roundRect(-w/2,-h/2,w,h,rad);cx.clip();const f=Math.min(w/425,w*.62/300);cx.save();cx.translate(0,-h/2+w*.31);cx.scale(f,f);cx.translate(-200,-140);const L=SC[n.s.kind][0];n.cap=SC[n.s.kind][2](calm?L*.62:n.t%L,n.m,n.s)||'';cx.restore();
 if(n.l>.05&&w>70){cx.globalAlpha*=n.l;const z=w<130?12:w<190?13:15,ls=wrap(n.label,w-16,z);ls.forEach((s,k)=>txt(s,0,h/2-LB/2-3+(k-(ls.length-1)/2)*(z+2),z,state==='dead'?G:W_));cx.globalAlpha/=n.l}
 if(state==='dead')box(-w/2,-h/2,w,h,0,'rgba(12,13,17,.68)');cx.restore();
 box(-w/2,-h/2,w,h,rad,state==='lit'?Y:state==='out'?O:P2,state?state==='dead'?1.5:3:2);
 if(!n.seen&&!on.demo&&n.l>.5&&state!=='dead')circ(w/2-12,-h/2+12,4.5,Y);cx.restore()};
const frame=now=>{raf=requestAnimationFrame(frame);const w=cv.clientWidth,h=cv.clientHeight,D=Math.min(2,devicePixelRatio||1);if(w<40||h<60)return;if(cv.width!==Math.round(w*D)||cv.height!==Math.round(h*D)){cv.width=Math.round(w*D);cv.height=Math.round(h*D)}W=w;H=h;const dt=Math.min(.05,(now-last)/1000||0);last=now;clock+=dt;g=cx;cx.setTransform(D,0,0,D,0,0);cx.clearRect(0,0,W,H);cx.lineCap='round';
 if(on.demo){const c=clock%9;eT=c>1.4&&c<7.4?1:0}
 if(!drag?.lid)e+=(eT-e)*(calm?1:1-Math.exp(-dt*(eT?5:7)));if(Math.abs(eT-e)<.002&&!drag?.lid)e=eT;
 const b=grid(),cut=hot(),N=ns.length,ease=calm?1:1-Math.exp(-dt*13),outs=ns.filter(n=>n.out);step+=dt/.8;const stop=cut<0?N:cut,q=Math.floor(step%(stop+1.4));
 // where each part wants to be
 ns.forEach((n,i)=>{let[x,y]=slot(i,b),tw=b.ew,l=e,r=0;if(i===up){x=W/2;y=T()+(H-T()-8)/2;tw=big();l=0}else if(n.out){const k=outs.indexOf(n);tw=Math.min(84,(W-40)/outs.length-8);x=W/2+(k-(outs.length-1)/2)*(tw+10);y=H-44;l=0}if(drag?.i===i&&drag.moved){x=drag.x+drag.dx;y=drag.y+drag.dy;tw=Math.min(b.w*1.06,260);l=1;r=cl(drag.vx*.012,-.22,.22)}
  if(n.x==null){n.x=W/2;n.y=N>1&&born?-120:b.mid;n.w=tw*.5;n.l=0;n.r=born?.5:0}const z=drag?.i===i&&drag.moved?(calm?1:.55):e<1&&eT!==e||drag?.lid?1:ease;n.x+=(x-n.x)*z;n.y+=(y-n.y)*z;n.w+=(tw-n.w)*Math.max(ease,z*.5);n.l+=(l-n.l)*ease;n.r+=(r-n.r)*ease;const alive=(cut<0||i<cut||i===up||n.out)&&!(n.out&&i!==up);if(alive)n.t+=dt});
 // links
 if(e>.05&&N>1){cx.save();cx.globalAlpha=e;for(let i=0;i<N-1;i++){const A=ns[i],Z=ns[i+1],p=slot(i,b),s=slot(i+1,b);if(A.out||Z.out||drag?.moved&&(drag.i===i||drag.i===i+1)){const away=n=>n.out||drag?.moved&&drag.i===ns.indexOf(n);if(!away(A))line(p[0],p[1],mx(p[0],s[0],.56),mx(p[1],s[1],.56),O,4);continue}line(p[0],p[1],s[0],s[1],(cut<0||i<cut)?(i<q||q>=N?Y:G):P2,4)}
  ns.forEach((n,i)=>{if(n.out||drag?.moved&&drag.i===i){const s=slot(i,b);cx.setLineDash([6,7]);box(s[0]-b.ew/2,s[1]-b.eh/2,b.ew,b.eh,16,O,2);cx.setLineDash([])}});cx.restore()}
 const st=(n,i)=>n.out?'out':cut>=0&&i>cut?'dead':i===q&&e>.6||q>=N&&e>.6?'lit':'';
 ns.forEach((n,i)=>{if(i!==up&&drag?.i!==i&&!n.out)tile(n,i,st(n,i))});
 if(up>=0){cx.fillStyle='rgba(12,13,17,.8)';cx.fillRect(0,0,W,H)}ns.forEach((n,i)=>{if(n.out&&i!==up&&drag?.i!==i)tile(n,i,'out')});
 if(up>=0&&drag?.i!==up)tile(ns[up],up,ns[up].out?'out':'lit');if(drag?.i>=0)tile(ns[drag.i],drag.i,drag.moved&&drag.far?'out':'lit');
 // the lid
 const la=cl(1-e*1.5);if(la>0&&N){const lw=b.C*b.ew+8,lh=b.R*b.eh+8,k=done?Y:B;cx.save();cx.globalAlpha=la;cx.translate(W/2,b.mid-e*170);cx.rotate(-e*.1);cx.shadowColor='#000a';cx.shadowBlur=30;cx.shadowOffsetY=14;box(-lw/2,-lh/2,lw,lh,22,'#20232d');cx.shadowColor='transparent';cx.save();cx.beginPath();cx.roundRect(-lw/2,-lh/2,lw,lh,22);cx.clip();for(let c=1;c<b.C;c++)line(-lw/2+4+c*b.ew,-lh/2,-lw/2+4+c*b.ew,lh/2,'#2b2f3b',1.5);for(let r=1;r<b.R;r++)line(-lw/2,-lh/2+4+r*b.eh,lw/2,-lh/2+4+r*b.eh,'#2b2f3b',1.5);
  const sw=(clock*.35)%1.6-.3;cx.fillStyle=done?'rgba(255,210,31,.14)':'rgba(147,161,255,.09)';cx.beginPath();cx.moveTo(-lw/2+lw*sw,-lh/2);cx.lineTo(-lw/2+lw*(sw+.22),-lh/2);cx.lineTo(-lw/2+lw*(sw+.05),lh/2);cx.lineTo(-lw/2+lw*(sw-.17),lh/2);cx.fill();cx.restore();box(-lw/2,-lh/2,lw,lh,22,k,2.5);
  let z=Math.min(34,lw*.12);cx.font=F(z,700);const m=cx.measureText(title).width;if(m>lw-36)z*=(lw-36)/m;cx.font=F(z,700);cx.fillStyle=W_;cx.textAlign='center';cx.textBaseline='middle';cx.fillText(title,0,0);
  if(!on.demo){const by=calm?0:Math.sin(clock*3.2)*3;box(-27,lh/2-11+by,54,22,11,Y);poly([[-7,lh/2+4+by],[0,lh/2-3+by],[7,lh/2+4+by]],K,2.5)}cx.restore()}
 // loose pieces found in the code, while the parts are still being worked out
 if(pills.length&&!N)pills.forEach((p,i)=>{const a=E(cl((clock-p.at)*1.6));if(a<=0)return;cx.save();cx.font=F(14);const tw=Math.min(W-40,cx.measureText(p.s).width+26),bx=cl(p.u*W,tw/2+14,W-tw/2-14),by=mx(-40,T()+20+(H-T()-50)*(i+.5)/pills.length,a);cx.translate(bx+(calm?0:Math.sin(clock*.8+i*2)*7),by+(calm?0:Math.cos(clock*.9+i)*4));cx.rotate((p.v-.5)*.22);box(-tw/2,-17,tw,34,17,i%3===0?Y:i%3===1?B:'#2b3040');txt(p.s,0,1,14,i%3===2?W_:K);cx.restore()});
 on.frame?.()};
const at=ev=>{const r=cv.getBoundingClientRect();return[ev.clientX-r.left,ev.clientY-r.top]},inside=(n,x,y)=>Math.abs(x-n.x)<n.w/2+4&&Math.abs(y-n.y)<(n.w*.62+LB*n.l)/2+4,hit=(x,y)=>{if(up>=0&&inside(ns[up],x,y))return up;for(let i=ns.length-1;i>=0;i--)if(ns[i].out&&inside(ns[i],x,y))return i;if(up>=0)return-1;for(let i=ns.length-1;i>=0;i--)if(inside(ns[i],x,y))return i;return-1};
if(!on.demo){cv.style.touchAction='none';cv.onpointerdown=ev=>{if(!ns.length)return;const[x,y]=at(ev);cv.setPointerCapture?.(ev.pointerId);if(eT<1||e<.5){drag={lid:true,x0:x,y0:y,e0:e};return}const i=hit(x,y);drag={i,x,y,x0:x,y0:y,dx:0,dy:0,vx:0,moved:false,far:false}};
 cv.onpointermove=ev=>{if(!drag)return;const[x,y]=at(ev);if(drag.lid){e=cl(drag.e0+Math.hypot(x-drag.x0,y-drag.y0)/190);drag.moved=drag.moved||e-drag.e0>.05;return}drag.vx=drag.vx*.7+(x-drag.x)*.3*4;drag.x=x;drag.y=y;if(drag.i>=0&&!drag.moved&&Math.hypot(x-drag.x0,y-drag.y0)>9){drag.moved=true;if(up===drag.i)up=-1}if(drag.moved){const b=grid(),s=slot(drag.i,b);drag.far=Math.hypot(x-s[0],y-s[1])>b.ew*.6}};
 const end=ev=>{if(!drag)return;const d=drag;drag=null;if(ev.type==='pointercancel'){if(d.lid)eT=e>.3?1:0;return}if(d.lid){const open=!d.moved||e>.22;eT=open?1:0;if(open)on.open?.();return}if(d.i<0){if(up>=0)on.tap?.(-1);return}if(!d.moved){on.tap?.(d.i);return}const n=ns[d.i];if(d.far!==n.out)on.out?.(d.i,d.far);else if(d.far)on.out?.(d.i,true)};cv.onpointerup=end;cv.onpointercancel=end}
const api={load(list,o={}){const keep=o.keep?ns:[];born=o.keep?1:0;ns=list.map((x,i)=>keep[i]&&keep[i].s.key===x.s.key?Object.assign(keep[i],{label:x.label,seen:x.seen}):make(x,i));title=o.title??title;if(!o.keep){up=-1;step=0;done=0;e=0;eT=o.open?1:0}else if(o.open){e=eT=1}api.go()},
 go(){if(!raf){last=performance.now();raf=requestAnimationFrame(frame)}},stop(){cancelAnimationFrame(raf);raf=0},labels(l,t){ns.forEach((n,i)=>n.label=l[i]??n.label);if(t!=null)title=t},lift(i){up=i;if(i>=0){ns[i].seen=true;ns[i].t=0}},out(i,v){ns[i].out=v;if(v)ns[i].seen=true;step=0},open(v){eT=v?1:0;if(v)done=0},close(){ns.forEach(n=>n.out=false);up=-1;eT=0;done=1},pills(l){pills=l.map((s,i)=>({s,u:rng(s)(),v:rng(s+'v')(),at:clock+i*.16}));if(l.length)ns=[];api.go()},rect(){const w=big();return[W/2-w/2,T()+(H-T()-8)/2-w*.31,w,w*.62]},settled(){return up>=0&&Math.abs(ns[up].w-big())<3},get isOut(){return ns.map(n=>n.out)},pos(i){return[ns[i].x,ns[i].y]},get wants(){return eT>.5}};return api}
