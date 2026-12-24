/* A festhető fal: WebGL árnyaló egy 2D vászonra festett hengernyom fölött. */
(function(){
'use strict';
const VS='attribute vec2 a;varying vec2 v;void main(){v=a*.5+.5;v.y=1.-v.y;gl_Position=vec4(a,0.,1.);}';
const FS=`precision highp float;
varying vec2 v;uniform vec2 R;uniform sampler2D P,W,K;uniform float S;uniform vec2 T;uniform float L;
float h(vec2 p){p=fract(p*vec2(.1031,.1130));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*n(p);p=p*2.03+7.1;a*=.5;}return s;}
float nap(vec2 p){return n(p*.34)*.6+n(p*.8)*.4;}
float bar(float x,float c,float w,float s){return smoothstep(c-w-s,c-w+s,x)-smoothstep(c+w-s,c+w+s,x);}
void main(){
 vec2 px=v*R;
 float tail=1.-smoothstep(.72,1.,v.y);
 vec4 p=texture2D(P,v);float wet=clamp(texture2D(W,v).a*1.12-.1,0.,1.);vec4 k=texture2D(K,v);
 float grain=n(px*.55);
 float cov=smoothstep(.22,.62,p.a+(grain-.5)*.34*step(.02,p.a));
 /* régi, megfakult fal */
 float big=fb(px*.0042),mid=fb(px*.021);
 vec3 fade=mix(vec3(.838,.815,.738),vec3(.772,.744,.66),smoothstep(.3,.72,big));
 fade*=.955+.09*mid;
 vec3 orig=vec3(.836,.722,.475)*(.97+.06*mid);
 vec3 old=mix(fade,orig,k.r*.86);
 old*=1.-k.g*.42*(.55+.75*mid);
 old*=1.-k.b*.62;
 float oldBump=fb(px*.06)-fb(px*.06+vec2(.07,.09));
 old*=1.+oldBump*.2+(n(px*.5)-.5)*.035;
 /* friss festék */
 float a0=nap(px),a1=nap(px+vec2(1.1,1.4));
 float bump=(a0-a1);
 vec3 fr=p.rgb;
 fr*=1.+bump*(.07+.05*wet)*(.35+.65*tail);
 fr*=1.-wet*.085;
 fr+=vec3(1.)*wet*pow(clamp(.5+bump*1.3,0.,1.),5.)*.16;
 /* hengerperem */
 vec2 e=1.6/R;
 float gx=texture2D(P,v+vec2(e.x,0)).a-texture2D(P,v-vec2(e.x,0)).a;
 float gy=texture2D(P,v+vec2(0,e.y)).a-texture2D(P,v-vec2(0,e.y)).a;
 vec3 c=mix(old,fr,cov);
 c*=1.+(gx+gy)*.10*(1.-cov*.3);
 /* fény az ablakból */
 vec2 q=px-S*vec2(R.x*.05,-R.y*.10);
 float u=(q.x+(q.y)*.34-T.x)/T.y, w=(q.y+q.x*.10-R.y*.17)/(T.y*1.28);
 float sf=.016+.02*clamp(w,0.,1.);
 float sun=(smoothstep(-sf,sf,u)-smoothstep(1.-sf,1.+sf,u))*(smoothstep(-sf,sf,w)-smoothstep(1.-sf,1.+sf,w));
 sun*=1.-bar(u,.5,.028,sf*.6);sun*=1.-bar(w,.36,.02,sf*.6);
 sun*=L;sun*=.8+.2*fb(px*.006+S*2.);
 float amb=mix(.925,1.,smoothstep(.55,1.,v.y));
 amb*=1.-.16*exp(-v.y*R.y/26.);
 c*=amb;c*=mix(vec3(1.),vec3(1.155,1.125,1.05),sun);
 c+=sun*.03;
 gl_FragColor=vec4(c,1.);
}`;
const hex=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16));

/* egy hengernyi, szálas szélű festéknyom */
function strip(w,color,seed){
  const c=document.createElement('canvas');c.width=w;c.height=512;const x=c.getContext('2d');
  const d=x.createImageData(w,512),[r,g,b]=hex(color);let s=seed||7;
  const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
  const lane=[];for(let i=0;i<w;i++)lane.push(rnd());
  const N=64,row=[];for(let j=0;j<=N;j++){const a=[];for(let i=0;i<w;i++)a.push(rnd());row.push(a);}
  for(let j=0;j<512;j++){const f=j/512*N,j0=f|0,t=f-j0,A=row[j0],B=row[(j0+1)%N];
    for(let i=0;i<w;i++){const m=A[i]*(1-t)+B[i]*t,e=Math.min(i,w-1-i)/w;
      let a=e<.012?m*.5:e<.07?.35+m*.75+(e/.07)*.35:.86+m*.3;
      if(lane[i]>.94)a*=.72+m*.3;
      const o=(j*w+i)*4;d.data[o]=r;d.data[o+1]=g;d.data[o+2]=b;d.data[o+3]=Math.max(0,Math.min(1,a))*255;}}
  x.putImageData(d,0,0);return c;
}

class Wall{
  constructor(cv,opt){this.cv=cv;this.opt=opt;this.sun=0;this.L=opt.L==null?1:opt.L;this.color=opt.color;this.pos=0;this.wetT=0;this.off=0;
    this.paint=document.createElement('canvas');this.wet=document.createElement('canvas');this.wear=document.createElement('canvas');
    const gl=cv.getContext('webgl',{antialias:false,alpha:false,preserveDrawingBuffer:false});
    this.gl=gl;if(gl&&!this.init())this.gl=null;
    if(!this.gl){this.c2=cv.getContext('2d')||null;if(!this.c2){const n=cv.cloneNode();cv.replaceWith(n);this.cv=n;this.c2=n.getContext('2d');}}
    cv.addEventListener('webglcontextlost',e=>{e.preventDefault();});
    cv.addEventListener('webglcontextrestored',()=>{this.init();this.wearDirty=true;this.dirty=true;this.render();});
    this.resize();}
  init(){const g=this.gl,mk=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);
      if(!g.getShaderParameter(o,g.COMPILE_STATUS))console.warn(g.getShaderInfoLog(o));return o;};
    const p=g.createProgram();g.attachShader(p,mk(g.VERTEX_SHADER,VS));g.attachShader(p,mk(g.FRAGMENT_SHADER,FS));g.linkProgram(p);
    if(!g.getProgramParameter(p,g.LINK_STATUS))return false;g.useProgram(p);
    g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);
    const a=g.getAttribLocation(p,'a');g.enableVertexAttribArray(a);g.vertexAttribPointer(a,2,g.FLOAT,false,0,0);
    this.u={};['R','S','T','P','W','K','L'].forEach(n=>this.u[n]=g.getUniformLocation(p,n));
    this.tx=[0,1,2].map(i=>{const t=g.createTexture();g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,t);
      [[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]].forEach(o=>g.texParameteri(g.TEXTURE_2D,o[0],o[1]));return t;});
    g.uniform1i(this.u.P,0);g.uniform1i(this.u.W,1);g.uniform1i(this.u.K,2);return true;}
  resize(){const w=this.cv.clientWidth,h=this.cv.clientHeight;if(!w||!h)return false;
    if(w===this.w&&h===this.h)return false;
    this.w=w;this.h=h;const d=Math.min(devicePixelRatio||1,w<700?2:1.5);
    this.cv.width=Math.round(w*d);this.cv.height=Math.round(h*d);
    this.k=w<700?1:.8;[this.paint,this.wear].forEach(c=>{c.width=Math.round(w*this.k);c.height=Math.round(h*this.k);});
    this.wet.width=Math.round(w*.4);this.wet.height=Math.round(h*.4);
    this.pc=this.paint.getContext('2d');this.wc=this.wet.getContext('2d');
    this.rw=this.opt.rw?w*this.opt.rw:w<700?w/4.6:Math.max(104,Math.min(140,w/11.5));
    this.cols=Math.ceil(w/(this.rw*.93));this.step=w/this.cols;
    this.len=this.cols*(h+this.rw*.5);this.setColor(this.color);this.drawWear();
    const keep=this.pos;this.pos=0;this.advance(keep,true);this.dirty=true;return true;}
  setColor(c){this.color=c;this.st=strip(Math.round(this.rw*this.k),c,7);}
  /* a levett képek helye, kopás, repedés */
  drawWear(){const c=this.wear,x=c.getContext('2d'),k=this.k,w=this.w,h=this.h,m=w<700;
    x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='source-over';x.fillStyle='#000';x.fillRect(0,0,c.width,c.height);x.scale(k,k);
    x.globalCompositeOperation='lighter';
    const G=this.opt.ghosts||(m?[[.07,.135,.34,.21],[.47,.115,.23,.115],[.47,.265,.23,.08]]:[[.062,.15,.17,.33],[.262,.15,.115,.185],[.262,.375,.115,.105],[.42,.2,.15,.34]]);
    this.ghosts=G;
    G.forEach(g=>{const a=g[0]*w,b=g[1]*h,W=g[2]*w,H=g[3]*h;x.save();
      x.filter='blur('+(m?1.4:2)*k+'px)';x.fillStyle='rgb(255,0,0)';x.fillRect(a,b,W,H);
      x.filter='blur(5px)';x.strokeStyle='rgba(0,150,0,1)';x.lineWidth=4;x.strokeRect(a-2,b-2,W+4,H+4);
      x.filter='blur(9px)';const gr=x.createLinearGradient(0,b,0,b-70);gr.addColorStop(0,'rgba(0,120,0,.75)');gr.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=gr;x.fillRect(a+4,b-70,W-8,70);x.restore();
      /* szög és a lyuka */
      const nx=a+W/2,ny=b+(m?9:14);x.fillStyle='rgb(0,0,255)';x.beginPath();x.arc(nx,ny,m?2:2.6,0,7);x.fill();
      x.strokeStyle='rgba(0,0,130,1)';x.lineWidth=1;x.beginPath();x.moveTo(nx,ny);x.lineTo(nx-5,ny+9);x.stroke();});
    let s=11;const r=()=>(s=(s*16807)%2147483647)/2147483647;
    /* székháttámla-karcok */
    x.lineCap='round';if(!this.opt.ghosts)for(let i=0;i<22;i++){const a=w*(m?.02:.36)+r()*w*(m?.5:.2),b=h*((m?.47:.72)+r()*(m?.03:.09)),l=20+r()*90;x.strokeStyle='rgba(0,'+(40+r()*90|0)+',0,.8)';x.lineWidth=.6+r()*2;x.beginPath();x.moveTo(a,b);x.quadraticCurveTo(a+l/2,b+(r()-.5)*8,a+l,b+(r()-.5)*7);x.stroke();}
    /* hajszálrepedés a sarokból */
    x.strokeStyle='rgba(0,0,190,1)';let a=w*(this.opt.crack||(m?.74:.605)),b=0;const cr=(a,b,dx,n,lw)=>{x.beginPath();x.moveTo(a,b);for(let i=0;i<n;i++){a+=dx+(r()-.5)*13;b+=5+r()*12;x.lineTo(a,b);if(lw>1&&r()>.88)B.push([a,b]);}x.lineWidth=lw;x.stroke();},B=[];
    cr(a,b,-1.6,m?26:44,1.1);B.forEach(p=>cr(p[0],p[1],5,7,.6));
    this.wearDirty=true;}
  stamp(x,y,ang,d){const p=this.pc,k=this.k,hh=Math.max(d,1.5)*k+3;
    this.off+=d*k*.8;if(this.off<2||this.off>508-hh)this.off=2;
    p.save();p.translate(x*k,y*k);p.rotate(ang);p.drawImage(this.st,0,this.off,this.st.width,hh,-this.st.width/2,-hh/2,this.st.width,hh);p.restore();
    const w=this.wc,q=.4;w.save();w.translate(x*q,y*q);w.rotate(ang);w.fillStyle='#fff';w.fillRect(-this.rw*q/2+1,-d*q/2-1,this.rw*q-2,d*q+2);w.restore();
    this.dirty=true;this.wetT=performance.now()+2600;}
  line(x0,y0,x1,y1,ang,ang0){if(ang0==null)ang0=ang;const L=Math.hypot(x1-x0,y1-y0),n=Math.max(1,Math.ceil(L/7),Math.ceil(Math.abs(ang-ang0)*this.rw/8));
    for(let i=1;i<=n;i++)this.stamp(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,ang0+(ang-ang0)*i/n,L/n);}
  at(pos){const H=this.h+this.rw*.5,t=Math.min(pos,.99999)*this.cols,c=t|0,f=t-c;
    return [this.w-(c+.5)*this.step,(c%2?1-f:f)*H-this.rw*.25];}
  /* pos: 0..1, a fal jobb szélétől oszloponként le-föl */
  advance(to,quiet){to=Math.max(0,Math.min(1,to));if(to<=this.pos)return this.at(this.pos);
    let a=this.at(this.pos),t=this.pos;const ds=8/this.len;
    while(t<to){t=Math.min(to,t+ds);const b=this.at(t);if(Math.abs(b[0]-a[0])<1)this.line(a[0],a[1],b[0],b[1],0);a=b;}
    this.pos=to;if(quiet)this.wetT=0;return a;}
  /* színpróba: x,y,w,h arányban */
  patch(c,x,y,w,h){const p=this.pc,k=this.k,W=this.w*k,H=this.h*k,rw=Math.max(8,Math.round(w*W/1.86)),st=strip(rw,c,(x*999|0)+3);
    p.save();for(let i=0;i<2;i++)p.drawImage(st,0,20,rw,Math.min(480,h*H),x*W+i*rw*.86,y*H+(i?h*H*.03:0),rw,h*H);p.restore();this.dirty=true;}
  clear(){this.pos=0;this.pc.clearRect(0,0,9999,9999);this.wc.clearRect(0,0,9999,9999);this.dirty=true;}
  render(){const g=this.gl;this.dirty=false;
    if(!g){const c=this.c2;if(!c)return;c.fillStyle='#D3CBB4';c.fillRect(0,0,this.cv.width,this.cv.height);
      const s=this.cv.width/this.w,w=this.w,h=this.h,m=w<700;c.save();c.scale(s,s);
      this.ghosts.forEach(q=>{const x=q[0]*w,y=q[1]*h,W=q[2]*w,H=q[3]*h;c.save();c.shadowColor='rgba(70,64,46,.55)';c.shadowBlur=16*s;c.fillStyle='#CDB57F';c.fillRect(x,y,W,H);c.restore();
        c.fillStyle='#3A352A';c.beginPath();c.arc(x+W/2,y+(m?9:14),2.4,0,7);c.fill();});
      c.drawImage(this.paint,0,0,w,h);
      if(this.L>0){const p=this.opt.sun||(m?[.62,.5]:[.70,.25]),X=p[0]*w,B=p[1]*w,Y=h*.17,P=(u,v)=>{const y=Y+v*B*1.28-(X+u*B)*.1;return [X+u*B-y*.34,y];};
        c.globalAlpha=this.L;c.fillStyle='rgba(255,246,205,.3)';[[0,.47],[.53,1]].forEach(u=>[[0,.34],[.38,1]].forEach(v=>{c.beginPath();[[u[0],v[0]],[u[1],v[0]],[u[1],v[1]],[u[0],v[1]]].forEach(q=>c.lineTo(...P(q[0],q[1])));c.fill();}));}
      c.restore();return;}
    const up=(i,c)=>{g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,this.tx[i]);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,c);};
    up(0,this.paint);up(1,this.wet);if(this.wearDirty){up(2,this.wear);this.wearDirty=false;}
    g.viewport(0,0,this.cv.width,this.cv.height);g.uniform2f(this.u.R,this.w,this.h);g.uniform1f(this.u.S,this.sun);
    const m=this.w<700,s=this.opt.sun||(m?[.62,.5]:[.70,.25]);g.uniform2f(this.u.T,this.w*s[0],this.w*s[1]);g.uniform1f(this.u.L,this.L);g.drawArrays(g.TRIANGLES,0,3);}
  tick(){const now=performance.now();if(now<this.wetT){const w=this.wc;w.save();w.globalCompositeOperation='destination-out';w.fillStyle='rgba(0,0,0,.03)';w.fillRect(0,0,this.wet.width,this.wet.height);w.restore();this.dirty=true;}
    else if(this.wetT){this.wc.clearRect(0,0,this.wet.width,this.wet.height);this.wetT=0;this.dirty=true;}
    if(this.dirty)this.render();}
}
/* keretbe kerülő festésminták, amíg nincs fotó */
function minta(cv,tipus,szin){
  const w=cv.width,h=cv.height,x=cv.getContext('2d'),mix=(a,b,t)=>{a=hex(a);b=hex(b);return '#'+a.map((q,i)=>Math.round(q*(1-t)+b[i]*t).toString(16).padStart(2,'0')).join('');};
  const feher='#F7F7F3',vil=mix(szin,'#FFFFFF',.55),mely=mix(szin,'#23302B',.34),alap=mix(szin,'#FFFFFF',.82);
  x.fillStyle=alap;x.fillRect(0,0,w,h);
  const rw=Math.round(w/4.2);
  const roll=(c,x0,y0,x1,y1,s,vert)=>{x.save();x.beginPath();x.rect(x0,y0,x1-x0,y1-y0);x.clip();const st=strip(rw,c,s);
    if(vert===false){for(let y=y0;y<y1;y+=rw*.9){x.save();x.translate(0,y+rw);x.rotate(-Math.PI/2);for(let i=x0;i<x1;i+=512)x.drawImage(st,0,i);x.restore();}}
    else for(let q=x0-rw*.05;q<x1;q+=rw*.9)for(let y=y0;y<y1;y+=512)x.drawImage(st,q,y);x.restore();};
  if(tipus==='falszin'){roll(szin,0,0,w,h,5);const g=x.createLinearGradient(0,0,w,h*.6);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(.55,'rgba(255,255,255,0)');g.addColorStop(.56,'rgba(255,255,255,.2)');g.addColorStop(.86,'rgba(255,255,255,.2)');g.addColorStop(.87,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,w,h);}
  if(tipus==='labazat'){roll(vil,0,0,w,h,9);roll(mely,0,h*.62,w,h,3);x.fillStyle=feher;x.fillRect(0,h*.62-5,w,7);}
  if(tipus==='probak'){x.fillStyle=feher;x.fillRect(0,0,w,h);[vil,szin,mely].forEach((c,i)=>{const b=w*.08,t=(w-2*b)/3;roll(c,b+i*t+8,h*(.2+.04*i),b+(i+1)*t-8,h*(.74+.04*i),13+i*4);});}
  if(tipus==='sarok'){roll(szin,0,0,w*.56,h,21);roll(mely,w*.56,0,w,h,8);x.fillStyle='rgba(20,30,26,.12)';x.fillRect(w*.56-1,0,3,h);}
  if(tipus==='csik'){x.fillStyle=feher;x.fillRect(0,0,w,h);const n=7;for(let i=0;i<n;i+=2)roll(i%4?vil:szin,i*w/n,0,(i+1)*w/n,h,30+i);}
  if(tipus==='felig'){roll(vil,0,0,w,h,4);const st=strip(rw,szin,17);[.93,.7,.84,.46,.3].forEach((q,i)=>{const H=h*q;x.save();x.beginPath();x.rect(0,0,w,H);x.clip();for(let y=0;y<H;y+=512)x.drawImage(st,i*rw*.9-4,y);x.restore();});}
}
window.SzuWall=Wall;window.SzuMinta=minta;
})();
