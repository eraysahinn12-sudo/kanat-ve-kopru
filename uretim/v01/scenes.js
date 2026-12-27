const DUR=177;
const CAPS=[
[.4,4,"11.000 metredesin ve camında *bir delik var.*"],
[4.1,7.2,"Dışarısı *eksi 56 derece,* hava çok ince."],
[7.3,10.2,"Korkma. O deliği *mühendisler açtı.*"],
[10.3,13.6,"Peki bir uçak camında *neden delik olur?*"],
[18.2,21.8,"Uçak yükseldikçe dışarıdaki *hava incelir.*"],
[21.9,26.4,"11.000 metrede dış basınç, yerdekinin yaklaşık *beşte biridir.*"],
[26.5,30.6,"Kabin ise rahat nefes alman için *basınçlı tutulur.*"],
[30.7,35,"İçerideki yüksek basınç, camı sürekli *dışarı iter.*"],
[35.5,39,"Ne kadar mı? Bir *A4 kâğıdı* düşün."],
[39.1,43.6,"O kadarcık alana yaklaşık *330 kilogramlık* kuvvet biner."],
[43.7,47.7,"Yani tek bir kâğıdın üstünde *dört yetişkin!*"],
[48.4,52,"Bu yüzden pencere *tek parça değildir.*"],
[52.1,56.6,"*Dış cam* en güçlüsüdür. Basıncı o taşır."],
[56.7,61,"*Orta cam* yedektir. O delik tam burada."],
[61.1,65.8,"*İç panel* dokunduğun kısım. Ötekileri çizilmekten korur."],
[65.9,69.5,"Üstelik üçü de cam değil, *akriliktir.*"],
[70.2,74.4,"Delik, kabin havasını *iki camın arasına* sızdırır."],
[74.5,78.8,"Böylece orta camın *iki yanında basınç eşitlenir.*"],
[78.9,83,"Bütün yük dış cama kalır. *Orta cam dinlenir.*"],
[83.1,86.4,"Peki ya *dış cam çatlarsa?*"],
[86.5,91,"Yedek devreye girer: yükü *orta cam* devralır."],
[91.1,96,"Az hava kaçar, kabin sistemi bunu *rahatça karşılar.*"],
[96.7,100.4,"Deliğin ikinci görevi: *buğuyu önlemek.*"],
[100.5,104.6,"Camların arasında biriken nem *bu delikten çıkar.*"],
[104.7,109,"Çevresinde *buz kristalleri* görürsen korkma. Bu normal."],
[109.8,113.8,"Pencerelerin bir sırrı daha var: *köşeleri yuvarlaktır.*"],
[113.9,117,"Bunun arkasında *acı bir ders* var."],
[117.4,121.6,"1952: *Comet,* tarifeli yolcu taşıyan ilk jet uçağı oldu."],
[121.9,126.4,"1954: İki Comet *havada parçalandı.* 56 kişi öldü."],
[126.9,130.8,"Mühendisler bir Comet gövdesini *dev bir su tankına* koydu."],
[130.9,135.2,"Basıncı verip boşalttılar. *Tekrar, tekrar, tekrar.*"],
[135.3,139.6,"Toplam yaklaşık *3.060 uçuşta* gövde yırtıldı."],
[140.1,144.4,"Çatlak, köşeli bir pencerenin *köşesinde* başlamıştı."],
[144.5,148.8,"Keskin köşe, kuvveti *tek noktada toplar.*"],
[148.9,153.4,"Yuvarlak kenar ise kuvveti *çevreye dağıtır.*"],
[154,158,"Yani o küçük delik bir *hata değil.*"],
[158.1,162.6,"Yüzlerce insanı koruyan *zekice bir tasarım.*"]];
function caption(t){for(const[a,b,s]of CAPS){if(t<a||t>b)continue;const size=62;c.save();c.font=`800 ${size}px Mont`;c.textBaseline='middle';c.textAlign='left';
 let hi=false;const words=[];s.split(' ').forEach(w=>{let st=w.startsWith('*');if(st){hi=true;w=w.slice(1)}let en=w.endsWith('*');if(en)w=w.slice(0,-1);words.push([w,hi]);if(en)hi=false});
 const sp=c.measureText(' ').width,ws=words.map(w=>c.measureText(w[0]).width);let tot=ws.reduce((x,y)=>x+y,0)+sp*(words.length-1);
 let lines=[[]];const max=tot>1690?Math.max(tot/2+140,...ws):1e9;let lw=0;words.forEach((w,i)=>{if(lw>0&&lw+ws[i]>max){lines.push([]);lw=0}lines[lines.length-1].push(i);lw+=ws[i]+sp});
 const lh=80,LW=lines.map(l=>l.reduce((x,i)=>x+ws[i],0)+sp*(l.length-1)),bw=Math.max(...LW)+88,bh=lines.length*lh+34,cy=1080-54-bh/2;
 const al=ss(a,a+.22,t)*(1-ss(b-.2,b,t));c.globalAlpha=al;rr(960-bw/2,cy-bh/2,bw,bh,26);c.fillStyle='rgba(5,13,28,.86)';c.fill();
 let n=0;lines.forEach((l,j)=>{let x=960-LW[j]/2;const y=cy-(lines.length-1)*lh/2+j*lh+3;l.forEach(i=>{const k=ss(a+.08+n*.075,a+.3+n*.075,t);n++;c.globalAlpha=al*k;c.fillStyle=words[i][1]?ORG:CREAM;c.fillText(words[i][0],x,y+(1-k)*16);x+=ws[i]+sp})});c.restore()}}

// ===== S1/S6/S8 cabin window
const HX=960,HY=700;
function cabin(t,{z=1,fx=960,fy=430,sun=0,fog=0,clear=0,ice=0,ring=0,wisps=-1,shake=1}={}){
 c.save();const sx=Math.sin(t*1.3)*3*shake,sy=Math.sin(t*1.9+1)*3*shake;c.translate(960+sx,430+sy);c.scale(z,z);c.translate(-fx,-fy);
 c.fillStyle=lg(0,-300,0,1300,[0,sun?'#E8D6CB':'#E6EAF0'],[.6,sun?'#CDB4A8':'#C3CCD8'],[1,sun?'#8E7B7D':'#94A1B3']);c.fillRect(-900,-600,3700,2400);
 // side windows + seams
 [-1,1].forEach(d=>{const X=960+d*900;c.fillStyle='rgba(60,75,100,.16)';c.fillRect(960+d*450-3,-600,6,2400);c.fillStyle='rgba(255,255,255,.5)';c.fillRect(960+d*450+3,-600,3,2400);win(X,t,sun,false)});
 c.fillStyle='rgba(50,65,90,.14)';c.fillRect(-900,868,3700,8);c.fillStyle='rgba(255,255,255,.45)';c.fillRect(-900,876,3700,4);
 win(960,t,sun,true);
 // fog on glass
 if(fog>0){c.save();rr(960-205,430-300,410,600,190);c.clip();c.globalAlpha=fog;const R=clear*760;if(clear>0)c.fillStyle=rg(HX,HY,Math.max(0,R*.55),Math.max(1,R),[0,'rgba(226,238,248,0)'],[1,'rgba(226,238,248,.93)']);else c.fillStyle='rgba(226,238,248,.93)';c.fillRect(700,100,520,680);c.restore()}
 if(ice>0){c.save();rr(960-205,430-300,410,600,190);c.clip();c.beginPath();c.arc(HX,HY,ice*82,0,7);c.clip();c.globalAlpha=.95;c.drawImage(ICE,HX-82,HY-82,164,164);c.restore()}
 if(wisps>=0){const q=rng(9);for(let i=0;i<70;i++){const st=q()*3.6,a=-Math.PI/2+(q()-.5)*2.7,r0=110+q()*190,k=(wisps-st)/1.5;const p=k-Math.floor(k);if(wisps<st*0.6)continue;const r=r0*(1-p*p);c.globalAlpha=.75*Math.sin(Math.PI*p);c.fillStyle='#fff';c.beginPath();c.arc(HX+Math.cos(a)*r,HY+Math.sin(a)*r,2.6,0,7);c.fill()}c.globalAlpha=1}
 // the hole
 c.fillStyle='rgba(255,255,255,.55)';c.beginPath();c.arc(HX,HY,9.4,0,7);c.fill();c.fillStyle=rg(HX-1.5,HY-2,1,8,[0,'#0A1526'],[.8,'#1C3150'],[1,'#6D86A3']);c.beginPath();c.arc(HX,HY,7.4,0,7);c.fill();c.strokeStyle='rgba(255,255,255,.9)';c.lineWidth=1.4;c.beginPath();c.arc(HX,HY,8.6,.5,2.4);c.stroke();
 if(ring>0){c.strokeStyle=ORG;c.lineWidth=5;c.lineCap='round';c.beginPath();for(let i=0;i<=60*ring;i++){const a=-2+i/60*6.7,r=34+i*.045;c.lineTo(HX+Math.cos(a)*r*1.06,HY+Math.sin(a)*r*.97)}c.stroke()}
 c.restore();c.drawImage(VIG,0,0)}
function win(X,t,sun,mainW){const x=X-250,y=70,w=500,h=720;
 // outer moulding
 [[34,'#AEB9C7'],[26,'#F6F8FB'],[8,'#D6DDE6'],[0,'#B4BFCD']].forEach(([m,k])=>{rr(x-m,y-m,w+2*m,h+2*m,235+m);c.fillStyle=k;c.fill()});
 rr(x+10,y+10,w-20,h-20,225);c.fillStyle=lg(x,y,x,y+h,[0,'#8795A8'],[.5,'#C7D0DB'],[1,'#EEF2F6']);c.fill();
 const gx=X-205,gy=130,gw=410,gh=600;c.save();rr(gx,gy,gw,gh,190);c.clip();
 c.save();c.translate(gx-80,gy-20);c.scale(.6,.6);c.fillStyle=sky(.75,sun);c.fillRect(0,0,W,1100);
 if(sun){c.fillStyle=rg(620,560,20,420,[0,'rgba(255,245,210,1)'],[.12,'rgba(255,225,160,.9)'],[1,'rgba(255,180,110,0)']);c.fillRect(0,0,W,1100)}
 cloudRow(t,560,.7,34,.75,11+X,5);
 // wing
 c.fillStyle=lg(0,560,0,800,[0,sun?'#F3D9CB':'#F2F6FA'],[1,sun?'#8D7F92':'#8EA1B9']);c.beginPath();c.moveTo(1000,980);c.lineTo(1000,800);c.lineTo(420,640);c.lineTo(345,560);c.lineTo(325,560);c.lineTo(352,665);c.closePath();c.fill();
 c.fillStyle=ORG;c.beginPath();c.moveTo(420,640);c.lineTo(345,560);c.lineTo(325,560);c.lineTo(352,665);c.closePath();c.fill();c.strokeStyle='rgba(60,80,110,.35)';c.lineWidth=4;c.beginPath();c.moveTo(1000,890);c.lineTo(400,668);c.stroke();
 cloudRow(t,800,1.1,70,.95,21+X,4);
 if(sun){c.globalCompositeOperation='multiply';c.fillStyle='rgba(255,214,180,.55)';c.fillRect(0,560,W,600);c.globalCompositeOperation='source-over'}
 c.restore();
 // reflections
 c.fillStyle='rgba(255,255,255,.13)';c.beginPath();c.moveTo(gx-20,gy+330);c.lineTo(gx+270,gy-20);c.lineTo(gx+360,gy-20);c.lineTo(gx-20,gy+450);c.fill();c.beginPath();c.moveTo(gx-20,gy+490);c.lineTo(gx+395,gy-20);c.lineTo(gx+420,gy-20);c.lineTo(gx-20,gy+520);c.fill();
 c.fillStyle=lg(0,gy,0,gy+90,[0,'rgba(20,35,60,.35)'],[1,'rgba(20,35,60,0)']);c.fillRect(gx,gy,gw,90);
 // blind
 c.fillStyle='#EFF2F6';c.fillRect(gx,gy-10,gw,62);c.fillStyle='#C3CCD8';c.fillRect(gx,gy+44,gw,8);c.restore();
 c.strokeStyle='rgba(40,60,90,.35)';c.lineWidth=5;rr(gx,gy,gw,gh,190);c.stroke()}
function s1(t){const k=io(1,3.7,t),b=io(9.6,10.6,t);const z=lerp(lerp(1,3.3,k),2.0,b);cabin(t,{z:z+t*.008,fx:lerp(960,HX,k),fy:lerp(430,lerp(HY-10,HY-60,b),k),ring:io(2.7,3.9,t)});
 {const a=ss(.6,1.1,t)*(1-ss(10,10.4,t));chip('11.000 m',330,170,{size:58,a});chip('−56 °C',1610,170,{size:58,a:ss(4.3,4.8,t)*(1-ss(10,10.4,t))})}
 if(t>10.4){const k2=back(10.5,11.1,t);if(k2>0){c.save();c.translate(1500,300);c.rotate(.12+Math.sin(t*2)*.03);c.scale(k2,k2);txt('?',0,0,420,ORG,{w:900});c.restore()}}}
function title(t){c.fillStyle=sky(.6);c.fillRect(0,0,W,H);cloudRow(t,600,1.1,40,1,31,5);cloudRow(t,780,1.7,90,1,33,4);plane(lerp(-700,2700,(t-13.4)/4.6),240,.55,-.05);
 const a=back(13.9,14.6,t);c.save();c.translate(960,520);c.scale(.8+.2*a,.8+.2*a);c.globalAlpha*=clamp(a);txt('CAMDAKİ DELİK',0,0,178,'#0B1C38',{w:900,ls:-3});c.fillStyle=ORG;rr(-430*ss(14.4,15.1,t),112,860*ss(14.4,15.1,t),12,6);c.fill();txt('Uçak pencerelerinin gizli mühendisliği',0,186,54,'#12305C',{w:700,a:ss(14.7,15.3,t)});c.restore()}
// ===== S2 pressure
const P=h=>1013.25*Math.pow(1-.0225577*h,5.25588);
function gauge(x,label,val,col,a){if(a<=0)return;c.save();c.globalAlpha*=a;const y=190,w=120,h=470;rr(x-w/2-10,y-10,w+20,h+20,40);c.fillStyle='rgba(6,15,30,.8)';c.fill();rr(x-w/2,y,w,h,32);c.fillStyle='rgba(255,255,255,.12)';c.fill();c.save();rr(x-w/2,y,w,h,32);c.clip();const f=val/1013*h;c.fillStyle=col;c.fillRect(x-w/2,y+h-f,w,f);c.fillStyle='rgba(255,255,255,.35)';c.fillRect(x-w/2,y+h-f,w,6);c.restore();for(let i=1;i<5;i++){c.fillStyle='rgba(255,255,255,.35)';c.fillRect(x-w/2,y+h*i/5,24,3)}chip(label,x,y-56,{size:36});chip(Math.round(val)+' hPa',x,y+h+58,{size:40,bg:'rgba(255,255,255,.94)',col:INK});c.restore()}
function s2(t){const h=11*io(18,25.6,t);const hk=h/11;c.fillStyle=sky(hk);c.fillRect(0,0,W,H);
 const gy=lerp(700,1900,ss(0,.35,hk));if(gy<1200){c.fillStyle='#7FB56B';c.beginPath();c.moveTo(0,gy+120);c.bezierCurveTo(400,gy-60,700,gy+150,1100,gy+60);c.bezierCurveTo(1400,gy-20,1700,gy+120,1920,gy+40);c.lineTo(1920,1200);c.lineTo(0,1200);c.fill();c.fillStyle='#5E9A56';c.beginPath();c.moveTo(0,gy+220);c.bezierCurveTo(500,gy+100,900,gy+300,1920,gy+170);c.lineTo(1920,1200);c.lineTo(0,1200);c.fill()}
 cloudRow(t*2.2,lerp(-420,700,ss(.05,.8,hk)),1.3,60,ss(.02,.15,hk),41,5);cloudRow(t*3,lerp(-900,800,ss(.25,1,hk)),1.7,80,ss(.1,.4,hk),43,4);
 const out=ss(30.4,31.1,t);if(out<1){c.save();c.globalAlpha*=1-out;const px=lerp(520,720,ss(18,24,t)),py=lerp(620,400,ss(18,25,t))+Math.sin(t*1.4)*8;plane(px,py,.95,lerp(-.3,-.02,ss(23,26,t)));
  chip(Math.round(h*1000/50)*50>=1000?(Math.round(h*20)/20).toFixed(3).replace('.','.'):Math.round(h*1000/50)*50+' m',330,150,{size:0.01,a:0});const m=Math.round(h*1000/50)*50;chip((m>=1000?Math.floor(m/1000)+'.'+String(m%1000).padStart(3,'0'):m)+' m',300,150,{size:64});c.restore()}
 // cross-section
 if(out>0){c.save();c.globalAlpha*=out;const X=650,Y=430,R=300;c.beginPath();c.arc(X,Y,R+16,0,7);c.fillStyle='#8FA3BC';c.fill();c.beginPath();c.arc(X,Y,R,0,7);c.fillStyle='#FFE9CF';c.fill();c.save();c.clip();c.fillStyle='#5C6E86';c.fillRect(X-R,Y+95,2*R,16);c.fillStyle='#93A3B8';c.fillRect(X-R,Y+111,2*R,200);c.restore();
  [-190,-125,-60,60,125,190].forEach((d,i)=>{c.fillStyle='#2F5D9E';rr(X+d-24,Y+20,48,75,12);c.fill();rr(X+d-24,Y-40,48,70,14);c.fill();c.fillStyle=['#F2C29B','#D99A6C','#8C5A3C','#F0B98D','#B97850','#E8B089'][i];c.beginPath();c.arc(X+d,Y-52,22,0,7);c.fill()});
  [-1,1].forEach(d=>{c.save();c.translate(X+d*(R+2),Y-40);c.rotate(d*-.13);rr(-14,-55,28,110,12);c.fillStyle='#BFE4FB';c.fill();c.strokeStyle=ORG;c.lineWidth=6;c.stroke();c.restore()});
  const p=.5+.5*Math.sin(t*5);for(let i=0;i<12;i++){const a=i/12*6.283+.0,side=Math.abs(Math.cos(a))>.93;arrow(X+Math.cos(a)*(R+34),Y+Math.sin(a)*(R+34),X+Math.cos(a)*(R+88+p*16+(side?26:0)),Y+Math.sin(a)*(R+88+p*16+(side?26:0)),side?26:15,side?ORG:'#FFFFFF',.95)}
  c.restore()}
 gauge(1330,'DIŞARISI',P(h),SKY,ss(18.6,19.3,t));gauge(1640,'KABİN',P(Math.min(2.438,h*.32)),ORG,ss(26.4,27.1,t));
 if(t>30.9){const a=ss(31.2,31.8,t);c.save();c.globalAlpha*=a;const y1=190+470*(1-753/1013),y2=190+470*(1-226/1013);c.strokeStyle=CREAM;c.lineWidth=6;c.setLineDash([14,10]);c.beginPath();c.moveTo(1395,y1);c.lineTo(1575,y1);c.moveTo(1395,y2);c.lineTo(1575,y2);c.stroke();c.setLineDash([]);arrow(1485,y2-6,1485,y1+8,16,CREAM);chip('FARK',1485,(y1+y2)/2,{size:32,bg:ORG,col:INK});c.restore()}
 c.drawImage(VIG,0,0)}
// ===== S3 A4
function person(x,y,s,col,skin,hair){c.save();c.translate(x,y);c.scale(s,s);c.fillStyle='#1E3557';rr(-34,-150,30,150,12);c.fill();rr(4,-150,30,150,12);c.fill();c.fillStyle=INK;rr(-42,-14,40,16,7);c.fill();rr(2,-14,40,16,7);c.fill();c.fillStyle=col;rr(-50,-300,100,170,36);c.fill();c.fillStyle='rgba(0,0,0,.12)';rr(-50,-280,18,120,9);c.fill();rr(32,-280,18,120,9);c.fill();c.fillStyle=skin;rr(-14,-326,28,40,10);c.fill();c.beginPath();c.arc(0,-352,38,0,7);c.fill();c.fillStyle=hair;c.beginPath();c.arc(0,-358,40,Math.PI*1.02,Math.PI*1.98);c.quadraticCurveTo(10,-376,-39,-356);c.fill();c.restore()}
function s3(t){c.fillStyle=lg(0,0,0,H,[0,'#1B4C8F'],[1,'#0B1C38']);c.fillRect(0,0,W,H);c.fillStyle=rg(960,420,60,820,[0,'rgba(124,196,240,.42)'],[1,'rgba(124,196,240,0)']);c.fillRect(0,0,W,H);
 const drop=[40,40.8,41.6,42.4],kg=[0,1,2,3].reduce((s,i)=>s+ss(drop[i]+.32,drop[i]+.62,t)*82.5,0);const imp=drop.reduce((s,d)=>s+(t>d+.35?Math.exp(-(t-d-.35)*7)*Math.cos((t-d-.35)*26):0),0);
 const Y=600+imp*9;const pk=io(35.3,36.4,t),lay=io(38.2,39.3,t);
 // scale body
 c.save();c.globalAlpha*=ss(38.1,38.9,t);rr(610,660,700,124,28);c.fillStyle='#D5DEE9';c.fill();rr(610,740,700,44,22);c.fillStyle='#A3B3C6';c.fill();rr(800,676,320,76,16);c.fillStyle='#07162B';c.fill();txt(Math.round(kg)+' kg',960,716,58,ORG,{w:900});c.restore();
 // paper: flat->lying (perspective quad)
 const q=(u,v)=>{const px=lerp((u-.5)*330,(u-.5)*(560-150*(1-v)),lay),py=lerp((v-.5)*467,(v-.5)*92,lay);return[960+px,lerp(lerp(-400,390,pk),Y+8,lay)+py]};
 const pts=[q(0,0),q(1,0),q(1,1),q(0,1)];c.fillStyle='rgba(0,0,0,.28)';c.beginPath();pts.forEach(p=>c.lineTo(p[0]+8,p[1]+14));c.fill();c.fillStyle='#FFFFFF';c.beginPath();pts.forEach(p=>c.lineTo(p[0],p[1]));c.closePath();c.fill();
 c.strokeStyle='rgba(120,150,190,.5)';c.lineWidth=3;for(let i=2;i<10;i++){const a=q(.12,i/11),b=q(i%3==1?.6:.88,i/11);c.beginPath();c.moveTo(...a);c.lineTo(...b);c.stroke()}
 const la=(1-lay)*ss(36,36.6,t);if(la>0){txt('A4',960,392,120,'#12305C',{w:900,a:la});arrow(960-60,662,960-163,662,8,CREAM,la);arrow(960+60,662,960+163,662,8,CREAM,la);txt('21 cm',960,664,34,CREAM,{a:la});txt('29,7 cm',1220,392,34,CREAM,{a:la})}
 const ppl=[[-168,'#FF8B3D','#F2C29B','#3B2417'],[-56,'#6FE0B5','#C98A5E','#1A120E'],[56,'#7CC4F0','#F0B98D','#6B3F1E'],[168,'#FFD166','#8C5A3C','#0E0A08']];ppl.forEach(([dx,col,sk,hr],i)=>{const k=clamp((t-drop[i])/.35);if(k<=0)return;person(960+dx,lerp(-60,Y+22,k*k),1.12,col,sk,hr)});
 if(t>43.7){const a=back(43.8,44.4,t);chip('Her cm²’ye ≈ 0,5 kg',1540,330,{size:50,bg:ORG,col:INK,sc:a,pad:36})}c.drawImage(VIG,0,0)}
// ===== S4 panes
function pane(x,y,s,{tint,edge,a=1,hole=0,th=14,glow=0,dirty=0}){c.save();c.globalAlpha*=a;c.translate(x,y);c.scale(s,s);c.transform(.66,-.2,0,1,0,0);
 if(glow>0){c.strokeStyle=ORG;c.globalAlpha*=1;c.lineWidth=22*glow;rr(-190,-275,380,550,175);c.stroke()}
 for(let i=th;i>0;i-=2){rr(-190+i*1.1,-275+i*.35,380,550,175);c.fillStyle=edge;c.fill()}
 rr(-190,-275,380,550,175);c.fillStyle=tint;c.fill();c.save();c.clip();c.fillStyle='rgba(255,255,255,.32)';c.beginPath();c.moveTo(-200,60);c.lineTo(80,-280);c.lineTo(160,-280);c.lineTo(-200,170);c.fill();c.beginPath();c.moveTo(-200,215);c.lineTo(200,-270);c.lineTo(200,-240);c.lineTo(-200,245);c.fill();
 if(dirty>0){c.strokeStyle=`rgba(20,40,70,${.5*dirty})`;c.lineWidth=3;const q=rng(5);for(let i=0;i<9;i++){const X=(q()-.5)*240,Y=(q()-.5)*340;c.beginPath();c.moveTo(X,Y);c.lineTo(X+40+q()*50,Y-20-q()*30);c.stroke()}}c.restore();
 rr(-190,-275,380,550,175);c.strokeStyle='rgba(255,255,255,.85)';c.lineWidth=4;c.stroke();
 if(hole){c.fillStyle='#07162B';c.beginPath();c.arc(0,205,15,0,7);c.fill();c.strokeStyle='#fff';c.lineWidth=4;c.stroke();if(hole>1){c.strokeStyle=ORG;c.lineWidth=8;c.beginPath();c.arc(0,205,34+6*Math.sin((hole-1)*40),0,7);c.stroke()}}c.restore()}
function s4(t){c.drawImage(GRID,0,0);const d=back(49.4,50.8,t)*470+30;const f=(a,b)=>ss(a,a+.4,t)*(1-ss(b-.3,b+.1,t));const f1=f(52.1,56.6),f2=f(56.7,61),f3=f(61.1,65.8),any=Math.max(f1,f2,f3);const al=k=>1-.62*any*(1-k);const Y=410+Math.sin(t)*6;
 // hand touching inner panel
 pane(960+d,Y,1+.06*f3,{tint:'rgba(255,214,170,.34)',edge:'rgba(255,190,130,.6)',th:8,a:al(f3),glow:f3,dirty:f3});
 pane(960,Y,1+.06*f2,{tint:'rgba(124,196,240,.38)',edge:'rgba(90,150,205,.8)',th:12,a:al(f2),glow:f2,hole:f2>0?1+t%1*.16+.001:1});
 pane(960-d,Y,1+.06*f1,{tint:'rgba(90,165,230,.55)',edge:'rgba(60,120,185,.95)',th:30,a:al(f1),glow:f1});
 const la=ss(50.4,51,t);chip('DIŞ CAM',960-d,Y+345,{size:40,a:la*al(f1),bg:f1>.5?ORG:undefined,col:f1>.5?INK:CREAM});chip('ORTA CAM',960,Y+345,{size:40,a:la*al(f2),bg:f2>.5?ORG:undefined,col:f2>.5?INK:CREAM});chip('İÇ PANEL',960+d,Y+345,{size:40,a:la*al(f3),bg:f3>.5?ORG:undefined,col:f3>.5?INK:CREAM});
 txt('GÖKYÜZÜ',130,410,36,CREAM,{a:la*.75,w:700});txt('SEN',1800,410,36,CREAM,{a:la*.75,w:700});
 if(f1>0)for(let i=0;i<4;i++){const p=Math.sin(t*6)*8;arrow(960-d+215,Y-170+i*105,960-d+130+p,Y-150+i*105,20,ORG,f1)}
 if(t>65.9){const k=back(66.3,66.9,t);chip('AKRİLİK',960,Y-10,{size:120,bg:ORG,col:INK,sc:k,pad:60})}
 c.drawImage(VIG,0,0)}
// ===== S5 how the hole works
const BRK=85.2;
function pgap(t){return t<BRK?lerp(226,753,ss(71.2,77.6,t)):lerp(753,226,ss(BRK,BRK+.7,t))}
function dot(x,y,r,col){c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,7);c.fill()}
function s5(t){const sh=t>BRK?Math.exp(-(t-BRK)*5)*14:0;c.save();c.translate(Math.sin(t*70)*sh,Math.cos(t*61)*sh);
 c.fillStyle=lg(0,0,0,H,[0,'#123A78'],[1,'#5BA3DD']);c.fillRect(-20,-20,540,1120);c.save();c.beginPath();c.rect(-20,-20,540,1120);c.clip();c.globalAlpha=.5;cloudRow(t*2,560,1,60,.8,61,4);c.restore();
 const g=pgap(t),gf=(g-226)/527;c.fillStyle=mix('#3F86C6','#FFDDB4',gf);c.fillRect(500,-20,390,1120);if(t>BRK){c.save();c.globalAlpha=ss(BRK,BRK+.7,t);c.fillStyle=lg(0,0,0,H,[0,'#123A78'],[1,'#5BA3DD']);c.fillRect(500,-20,390,1120);c.beginPath();c.rect(500,-20,388,1120);c.clip();c.globalAlpha*=.5;cloudRow(t*2,560,1,60,.8,61,4);c.restore()}
 c.fillStyle=lg(890,0,1920,0,[0,'#FFDDB4'],[1,'#FFEBD3']);c.fillRect(888,-20,1050,1120);
 // passenger
 c.fillStyle='#2F5D9E';rr(1560,330,250,470,50);c.fill();c.fillStyle='#264D86';rr(1470,690,330,110,40);c.fill();c.fillStyle='#F2C29B';c.beginPath();c.arc(1600,300,74,0,7);c.fill();c.fillStyle='#3B2417';c.beginPath();c.arc(1614,284,80,Math.PI*1.05,Math.PI*2.35);c.quadraticCurveTo(1640,250,1536,276);c.fill();c.fillStyle='#F2C29B';c.beginPath();c.arc(1530,312,13,0,7);c.fill();c.fillStyle=MINT;rr(1520,380,190,330,70);c.fill();c.fillStyle='#4CBF95';rr(1400,470,230,62,31);c.fill();c.fillStyle='#F2C29B';c.beginPath();c.arc(1402,501,32,0,7);c.fill();c.fillStyle=INK;c.beginPath();c.arc(1557,292,7,0,7);c.fill();c.strokeStyle=INK;c.lineWidth=5;c.lineCap='round';c.beginPath();c.arc(1556,322,18,1.2,2.6);c.stroke();
 // particles
 const q=rng(77);for(let i=0;i<120;i++){const x=tri(925+q()*975+(q()-.5)*260*t,928,1905),y=tri(115+q()*675+(q()-.5)*260*t,20,860);dot(x,y,7.5,'rgba(232,112,40,.78)')}
 const q1=rng(78);for(let i=0;i<20;i++){const x=tri(q1()*480+(q1()-.5)*300*t,10,488),y=tri(q1()*800+(q1()-.5)*300*t,20,860);dot(x,y,7.5,'rgba(215,238,255,.9)')}
 const q2=rng(79);for(let i=0;i<32;i++){const ax=q2(),ay=q2(),vx=(q2()-.5)*230,vy=(q2()-.5)*230,dl=q2()*.5;const X=tri(600+ax*240+vx*t,592,850),Y=tri(130+ay*640+vy*t,20,860);let x=X,y=Y;if(i>=10){const ti=71.2+(i-10)*.28,k=(t-ti)/1.0;if(k<0)continue;if(k<1){if(k<.45){x=lerp(1090,866,k/.45);y=658}else{const m=ss(.45,1,k);x=lerp(866,X,m);y=lerp(658,Y,m)}}}
  if(t>BRK){const k=(t-BRK-dl*.6);if(k>0){x-=k*k*1500+k*500;y+=k*60*(ay-.5)}}if(x>-20)dot(x,y,7.5,'rgba(232,112,40,.85)')}
 if(t>86.2){for(let i=0;i<9;i++){const ph=((t-86.2)*.55+i/9),k=ph-Math.floor(ph);if(ph-i/9<0||(t-86.2)*.55<1-0&&k>(t-86.2)*.55+.001)continue;const x=lerp(1100,-60,k),sp=clamp((860-x)/900);dot(x,658+Math.sin(i*2.3)*150*sp*sp+Math.sin(t*5+i)*4,7,'rgba(255,160,90,.95)')}}
 // panes
 const glass=(x,w,hole)=>{const G=lg(x,0,x+w,0,[0,'rgba(190,226,250,.95)'],[.35,'rgba(236,248,255,.98)'],[1,'rgba(140,190,228,.95)']);c.fillStyle=G;if(hole){c.fillRect(x,-20,w,656);c.fillRect(x,680,w,500);c.strokeStyle='#4C7FB0';c.lineWidth=4;c.strokeRect(x,-30,w,666);c.strokeRect(x,680,w,500)}else{c.fillRect(x,-20,w,1200);c.strokeStyle='#4C7FB0';c.lineWidth=4;c.strokeRect(x,-30,w,1200)}};
 glass(860,52,true);c.fillStyle='rgba(120,140,165,.75)';c.fillRect(1110,-20,24,780);
 if(t<BRK){glass(500,80,false);const k=ss(83.5,85,t);if(k>0){c.save();c.beginPath();c.rect(500,-20,80,1200);c.clip();c.strokeStyle='#0B1C38';c.lineWidth=5;c.lineJoin='round';const q3=rng(5);for(let j=0;j<8;j++){let x=540,y=400,a=j/8*6.28+q3()*.5;c.beginPath();c.moveTo(x,y);for(let s=0;s<10*k;s++){a+=(q3()-.5)*.9;x+=Math.cos(a)*14;y+=Math.sin(a)*42;c.lineTo(x,y)}c.stroke()}c.restore()}}
 else{const q4=rng(6),dt=t-BRK;for(let i=0;i<22;i++){const y0=i*50-10,x=500+20*q4()-dt*(500+q4()*700),y=y0+dt*dt*260*(.3+q4())+dt*(q4()-.5)*200,a=dt*(q4()-.5)*9,h=46+q4()*20;if(x<-150)continue;c.save();c.translate(x+40,y+25);c.rotate(a);c.fillStyle='rgba(215,238,252,.92)';c.strokeStyle='#4C7FB0';c.lineWidth=3;c.beginPath();c.moveTo(-40,-h/2);c.lineTo(38,-h/2+q4()*14);c.lineTo(30+q4()*10,h/2);c.lineTo(-36,h/2-q4()*16);c.closePath();c.fill();c.stroke();c.restore()}}
 // hole ring
 const rk=pulse(70.4,74.6,t)+pulse(91.1,96,t);if(rk>0){c.strokeStyle=ORG;c.lineWidth=9;c.globalAlpha=clamp(rk);c.beginPath();c.arc(886,658,56+6*Math.sin(t*6),0,7);c.stroke();c.globalAlpha=1}
 // load arrows
 const wob=Math.sin(t*6)*6;[210,320,430,540].forEach(y=>{if(t<BRK){const L=gf*150;if(L>14)arrow(586+L+wob,y,588,y,24,RED)}const M=(1-gf)*150;if(M>14)arrow(918+M+wob,y,918,y,24,RED)});
 if(t>79){const a=pulse(79.2,83.1,t);chip('TÜM YÜK BURADA',330,400,{size:36,bg:RED,col:'#fff',a});chip('YÜK YOK',1040,400,{size:36,bg:MINT,col:INK,a})}
 if(t>87)chip('YEDEK DEVREDE',1290,205,{size:40,bg:MINT,col:INK,sc:back(87.2,87.8,t),a:1-ss(95.8,96.2,t)});
 chip('DIŞARISI',215,60,{size:34});const ga=1-ss(BRK,BRK+.6,t);chip('ARA BOŞLUK',720,60,{size:34,a:ga});chip('KABİN',1520,60,{size:34});
 chip('226 hPa',215,132,{size:40,bg:'rgba(255,255,255,.92)',col:INK});chip(Math.round(g)+' hPa',720,132,{a:ga,size:40,bg:'rgba(255,255,255,.92)',col:INK});chip('753 hPa',1520,132,{size:40,bg:'rgba(255,255,255,.92)',col:INK});
 if(t<BRK)chip('DIŞ CAM',540,826,{size:28});{const a=1-ss(90.6,91,t);chip('ORTA CAM',886,826,{size:28,a});chip('İÇ PANEL',1122,826,{size:28,a})}c.restore();c.drawImage(VIG,0,0)}
function s6(t){const fog=ss(96.4,98.4,t);cabin(t,{z:2.15+(t-96)*.02,fx:960,fy:625,fog,clear:io(100.6,104.4,t),wisps:t>100.4&&t<104.8?t-100.4:-1,ice:io(104.6,107.6,t),ring:0,shake:.5});if(t>104.7)chip('buz kristalleri',1530,560,{size:44,a:ss(106.4,107,t)})}
// ===== S7a corners
function s7a(t){c.drawImage(GRID,0,0);const k=io(113.9,115.2,t),w=lerp(410,440,k),h=lerp(560,440,k),r=lerp(190,0,k),x=960-w/2,y=430-h/2;rr(x-34,y-34,w+68,h+68,r+34*(1-k));c.fillStyle='rgba(214,226,240,.95)';c.fill();c.save();rr(x,y,w,h,r);c.clip();c.fillStyle=sky(.6);c.fillRect(0,0,W,H);cloudRow(t,420,.7,40,1,71,6);c.restore();rr(x,y,w,h,r);c.strokeStyle='#0B1C38';c.lineWidth=6;c.stroke();
 const a=ss(111.2,112,t);c.save();c.globalAlpha=a;c.strokeStyle=mix(ORG,RED,k);c.lineWidth=16;c.lineCap='round';const R=Math.max(r,1),L=lerp(0,70,k);[[1,-1],[1,1],[-1,1],[-1,-1]].forEach(([sx,sy])=>{c.save();c.translate(960+sx*w/2,430+sy*h/2);c.scale(sx,sy);c.beginPath();c.moveTo(-R-L,0);if(r>2)c.arc(-R,-R,R,Math.PI/2,0,true);else{c.lineTo(0,0)}c.lineTo(0,-R-L);c.stroke();c.restore()});c.restore();
 chip(k<.5?'BUGÜN':'1950’LER',960,60,{size:44,bg:k<.5?ORG:RED,col:k<.5?INK:'#fff',a:ss(110,110.6,t)});c.drawImage(VIG,0,0)}
function s7b(t){c.drawImage(PAPER,0,0);c.save();c.globalAlpha=.16;txt('1952',960,430,720,'#3A2A12',{w:900,ls:-20});c.restore();const x=lerp(500,1120,(t-117)/5);c.save();c.globalAlpha=.25;c.fillStyle='#3A2A12';for(let i=0;i<4;i++){rr(x-1500-i*60,330+i*62,760-i*90,7,4);c.fill()}c.restore();plane(x,430+Math.sin(t*1.6)*9,1.25,-.03,{comet:true,body:['#FBF6EA','#CDBF9F'],acc:'#1F3E6E'});chip('de Havilland Comet',960,110,{size:50,bg:'rgba(40,28,10,.88)',col:'#FBF3E0',a:ss(118,118.6,t)})}
function s7c(t){c.fillStyle=lg(0,0,0,H,[0,'#0A1428'],[.6,'#13284B'],[1,'#0A1A33']);c.fillRect(0,0,W,H);c.fillStyle=rg(960,560,10,900,[0,'rgba(150,190,235,.22)'],[1,'rgba(150,190,235,0)']);c.fillRect(0,0,W,H);
 for(let j=0;j<6;j++){c.fillStyle=mix('#1A3A66','#081527',j/5);const y=620+j*70;c.beginPath();c.moveTo(0,H);for(let x=0;x<=W;x+=24)c.lineTo(x,y+Math.sin(x*.006*(1+j*.12)+t*(.7+j*.1)+j*2)*(8+j*2.5));c.lineTo(W,H);c.fill()}
 txt('1954',960,170,190,CREAM,{w:900,a:ss(122,122.8,t),ls:-4});
 [['10 OCAK','Elba açıkları','35 kişi',122.9],['8 NİSAN','Napoli yakınları','21 kişi',123.9]].forEach(([d,p,n,s],i)=>{const a=ss(s,s+.6,t),x=560+i*800;c.save();c.globalAlpha=a;c.translate(0,(1-a)*24);rr(x-320,310,640,250,30);c.fillStyle='rgba(8,18,36,.72)';c.fill();c.strokeStyle='rgba(255,246,230,.35)';c.lineWidth=3;c.stroke();txt(d,x,365,46,ORG,{w:900});txt(p,x,430,44,CREAM,{w:700});txt(n,x,502,58,CREAM,{w:900});c.restore()});c.drawImage(VIG,0,0)}
// ===== S7d tank
const CRK=137;
function s7d(t){const sh=t>CRK?Math.exp(-(t-CRK)*4)*16:0;c.drawImage(GRID,0,0);c.save();c.translate(Math.sin(t*66)*sh,Math.cos(t*59)*sh);
 const wl=lerp(780,250,io(127,129.2,t));const f=clamp((t-130.9)/6.1);const ph=6.283*((t-130.9)*.55+f*f*6.5);const p=t<130.9?0:t<CRK?.5-.5*Math.cos(ph):Math.max(0,1-(t-CRK)*3);
 // fuselage
 const FX=790,FY=520;c.save();c.translate(FX,FY);const s=1+.022*p;c.scale(1+.006*p,s);rr(-470,-125,940,250,125);c.fillStyle=lg(0,-125,0,125,[0,'#FFFFFF'],[.5,'#E3EAF2'],[1,'#9FB1C7']);c.fill();c.strokeStyle='#5C7291';c.lineWidth=5;c.stroke();c.fillStyle='#1F3E6E';c.fillRect(-455,42,910,12);
 for(let i=0;i<7;i++){const x=-330+i*110;c.fillStyle=mix('#15294A','#FFB36B',p*.85);c.fillRect(x-36,-62,72,72);c.strokeStyle='#5C7291';c.lineWidth=6;c.strokeRect(x-36,-62,72,72)}
 if(t>136.2){const k=ss(136.2,137.5,t);c.strokeStyle='#B3140A';c.lineWidth=9;c.lineJoin='round';const cr=[[146,-62],[162,-78],[158,-92],[176,-108],[172,-122]],c2=[[74,10],[60,28],[66,46],[48,70],[54,96],[40,118]];[cr,c2].forEach(P=>{c.beginPath();P.forEach((q,i)=>{if(i/(P.length-1)<=k)c.lineTo(q[0],q[1])});c.stroke()})}
 if(p>.05)[-300,-100,100,300].forEach(x=>{arrow(x,-132,x,-150-46*p,17,ORG,p);arrow(x,132,x,150+46*p,17,ORG,p)});c.restore();
 // water
 c.save();c.beginPath();c.rect(210,200,1160,590);c.clip();c.beginPath();c.moveTo(210,790);for(let x=210;x<=1370;x+=20)c.lineTo(x,wl+Math.sin(x*.02+t*3)*6);c.lineTo(1370,790);c.closePath();c.fillStyle=lg(0,wl,0,790,[0,'rgba(80,180,240,.42)'],[1,'rgba(20,90,170,.5)']);c.fill();
 const q=rng(12);for(let i=0;i<26;i++){const bx=250+q()*1080,sp=60+q()*90,y=780-((t*sp+q()*600)%600);if(y>wl+14){c.strokeStyle='rgba(255,255,255,.5)';c.lineWidth=3;c.beginPath();c.arc(bx,y,4+q()*7,0,7);c.stroke()}}
 if(t>CRK){for(let i=0;i<60;i++){const dt=t-CRK-q()*.7;const a=-1.57+(q()-.5)*2.6,v=220+q()*360;if(dt<0){continue}const X=FX+158+Math.cos(a)*v*dt*.8,Y=FY-110+Math.sin(a)*v*dt;if(Y<wl+8)continue;c.fillStyle='rgba(255,255,255,.7)';c.beginPath();c.arc(X,Y,4+q()*9,0,7);c.fill()}}c.restore();
 c.strokeStyle='#C9D6E6';c.lineWidth=14;c.beginPath();c.moveTo(210,190);c.lineTo(210,797);c.lineTo(1370,797);c.lineTo(1370,190);c.stroke();chip('SU TANKI',330,140,{size:38});
 // gauge
 const GX=1640,GY=330;dot(GX,GY,150,'#D5DEE9');dot(GX,GY,132,'#0B1C38');for(let i=0;i<=10;i++){const a=2.36+i/10*4.71;c.strokeStyle=i>7?RED:CREAM;c.lineWidth=6;c.beginPath();c.moveTo(GX+Math.cos(a)*102,GY+Math.sin(a)*102);c.lineTo(GX+Math.cos(a)*120,GY+Math.sin(a)*120);c.stroke()}const na=2.5+p*3.9;c.strokeStyle=ORG;c.lineWidth=10;c.lineCap='round';c.beginPath();c.moveTo(GX,GY);c.lineTo(GX+Math.cos(na)*96,GY+Math.sin(na)*96);c.stroke();dot(GX,GY,14,ORG);txt('BASINÇ',GX,GY+82,28,CREAM,{w:700});
 const n=Math.round(lerp(1230,3060,t<130.9?0:Math.pow(f,1.7))/10)*10,ns=Math.floor(n/1000)+'.'+String(n%1000).padStart(3,'0');rr(1470,540,340,210,30);c.fillStyle=t>CRK?'rgba(150,20,14,.92)':'rgba(6,15,30,.88)';c.fill();txt(ns,1640,620,96,t>CRK?'#fff':ORG,{w:900});txt('UÇUŞ',1640,704,40,CREAM,{w:800});c.restore();
 const fl=t>CRK?Math.exp(-(t-CRK)*6)*.6:0;if(fl>.01){c.fillStyle=`rgba(255,255,255,${fl})`;c.fillRect(0,0,W,H)}c.drawImage(VIG,0,0)}
// ===== S7e stress lines
function s7e(t){const m=io(148.9,150.6,t);c.fillStyle=lg(0,0,0,H,[0,'#1B2F52'],[1,'#0A162C']);c.fillRect(0,0,W,H);const CX=960,CY=450,R=165,n=lerp(9,2.15,m);
 rr(150,95,1620,710,26);c.fillStyle=lg(0,95,0,805,[0,'#2A426B'],[1,'#1A2D50']);c.fill();c.strokeStyle='rgba(255,255,255,.2)';c.lineWidth=3;c.stroke();[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([a,b])=>{for(let i=0;i<9;i++)dot(960+a*(120+i*82),450+b*325,7,'rgba(255,255,255,.22)')});
 const corner=[[1,-1],[1,1],[-1,1],[-1,-1]].map(([a,b])=>[CX+a*R*.985,CY+b*R*.985]);const heat=1-m;const gr=.85+.15*Math.sin(t*6);
 c.save();rr(150,95,1620,710,26);c.clip();c.lineCap='round';const N=13,sp=26;for(let s=-1;s<=1;s+=2)for(let i=0;i<N;i++){const psi=(i+.35)*sp;let px=0,py=0;for(let x=-820;x<=820;x+=20){let lo=0,hi=520;for(let k=0;k<16;k++){const y=(lo+hi)/2,rn2=Math.pow(Math.pow(Math.abs(x)/R,n)+Math.pow(y/R,n),2/n);(rn2>1&&y*(1-1/rn2)>=psi)||(rn2>1&&y>R*3)?hi=y:lo=y}const y=hi;const X=CX+x,Y=CY+s*y;if(x>-820){const dx=Math.min(Math.abs(Math.abs((X+px)/2-CX)-R),400),dy=Math.abs(y-R);const near=Math.exp(-(dx*dx+dy*dy)/3800)*heat*gr+m*.18*Math.exp(-(Math.pow(X-CX,2)/30000+dy*dy/5200));c.strokeStyle=mix('#7CC4F0','#FF4B3E',near*1.25);c.lineWidth=4+near*5;c.beginPath();c.moveTo(px,py);c.lineTo(X,Y);c.stroke()}px=X;py=Y}}
 if(heat>.02)corner.forEach(([x,y])=>{c.fillStyle=rg(x,y,0,120,[0,`rgba(255,60,40,${.85*heat*gr})`],[.4,`rgba(255,90,50,${.35*heat*gr})`],[1,'rgba(255,80,40,0)']);c.fillRect(x-120,y-120,240,240)});c.restore();
 // opening
 c.beginPath();for(let i=0;i<=160;i++){const a=i/160*6.2832,C=Math.cos(a),S=Math.sin(a);c.lineTo(CX+Math.sign(C)*Math.pow(Math.abs(C),2/n)*R,CY+Math.sign(S)*Math.pow(Math.abs(S),2/n)*R)}c.closePath();c.fillStyle=sky(.4);c.fill();c.strokeStyle='#DCE6F1';c.lineWidth=10;c.stroke();
 const k=ss(140.8,143.6,t)*(1-ss(148.9,149.4,t));if(k>0){c.save();c.strokeStyle='#150503';c.lineWidth=12;c.lineJoin='round';c.lineCap='round';const P=[[1122,288],[1150,262],[1146,240],[1184,212],[1180,186],[1216,158],[1212,138]];c.beginPath();P.forEach((q,i)=>{if(i/(P.length-1)<=k+.01)c.lineTo(q[0],q[1])});c.stroke();c.strokeStyle='#FFD0C4';c.lineWidth=3;c.stroke();c.restore();chip('ÇATLAK',1370,180,{size:42,bg:RED,col:'#fff',a:ss(142.4,143,t)*(1-ss(148.9,149.4,t))})}
 chip(m<.5?'KÖŞELİ':'YUVARLAK',960,CY,{size:44,bg:m<.5?RED:MINT,col:m<.5?'#fff':INK});txt('KUVVET',330,64,30,CREAM,{w:800,a:.85});arrow(405,64,520,64,9,CREAM,.85);c.drawImage(VIG,0,0)}
function s8(t){const k=io(153.6,158,t);cabin(t,{z:lerp(2.6,1.05,k),fx:960,fy:lerp(640,430,k),sun:1,ring:1-ss(156.5,157.5,t)})}
function s8b(t){c.fillStyle=sky(.6,1);c.fillRect(0,0,W,H);c.fillStyle=rg(1380,520,30,700,[0,'rgba(255,246,214,1)'],[.1,'rgba(255,226,160,.85)'],[1,'rgba(255,170,110,0)']);c.fillRect(0,0,W,H);cloudRow(t,560,1.1,40,.9,81,5);plane(lerp(560,1080,(t-157.8)/5),400+Math.sin(t*1.5)*9,1.05,-.05,{body:['#FFF7EC','#D9B9A6']});cloudRow(t,760,1.8,120,.95,83,4);c.globalCompositeOperation='multiply';c.fillStyle='rgba(255,205,170,.38)';c.fillRect(0,0,W,H);c.globalCompositeOperation='source-over';c.drawImage(VIG,0,0)}
function tacoma(x,y,w,h,t){c.save();rr(x,y,w,h,28);c.clip();c.translate(x,y);c.scale(w/800,h/450);c.fillStyle=lg(0,0,0,450,[0,'#5C6B7D'],[.7,'#A9B6C2'],[1,'#C9D2DA']);c.fillRect(0,0,800,450);c.fillStyle='#3E5468';c.fillRect(0,370,800,80);c.fillStyle='#4F677D';for(let i=0;i<9;i++){rr((i*113+t*40)%900-60,385+(i%3)*20,70,5,3);c.fill()}
 c.strokeStyle='rgba(255,255,255,.4)';c.lineWidth=4;c.lineCap='round';for(let i=0;i<6;i++){const X=((i*173+t*420)%1100)-160;c.beginPath();c.moveTo(X,50+i*46);c.quadraticCurveTo(X+60,38+i*46,X+130,52+i*46);c.stroke()}
 const w1=X=>Math.sin((X-190)/420*6.283)*Math.sin(t*4.2)*((X>190&&X<610)?1:0),dk=(X,s)=>268+w1(X)*s*34,cab=X=>X<190?lerp(268,92,X/190):X>610?lerp(92,268,(X-610)/190):92+4*126*((X-190)/420)*(1-(X-190)/420);
 c.fillStyle='#22364C';[190,610].forEach(X=>{c.fillRect(X-22,84,12,310);c.fillRect(X+10,84,12,310);for(let i=0;i<4;i++)c.fillRect(X-22,100+i*46,44,7)});
 c.strokeStyle='#22364C';c.lineWidth=2;for(let X=20;X<800;X+=20){c.beginPath();c.moveTo(X,cab(X));c.lineTo(X,dk(X,1));c.stroke()}c.lineWidth=6;c.beginPath();for(let X=0;X<=800;X+=8)c.lineTo(X,cab(X));c.stroke();
 c.fillStyle='#8A4B2E';c.beginPath();for(let X=0;X<=800;X+=8)c.lineTo(X,dk(X,1));for(let X=800;X>=0;X-=8)c.lineTo(X,dk(X,-1)+24);c.fill();c.fillStyle=ORG;c.beginPath();for(let X=0;X<=800;X+=8)c.lineTo(X,dk(X,1));for(let X=800;X>=0;X-=8)c.lineTo(X,dk(X,1)+9);c.fill();c.restore()}
function end(t){c.fillStyle=lg(0,0,0,H,[0,'#1B4C8F'],[1,'#0A1A33']);c.fillRect(0,0,W,H);c.globalAlpha*=.13;cloudRow(t,820,1.6,40,1,91,5);c.globalAlpha=1;const a=ss(163,163.8,t),b=ss(163.5,164.3,t);c.save();c.globalAlpha=a;c.translate(-(1-a)*50,0);txt('SIRADAKİ VİDEO',120,170,46,ORG,{w:900,al:'left',ls:3});rr(112,232,916,524,36);c.fillStyle=CREAM;c.fill();tacoma(120,240,900,508,t);txt('Rüzgâr koca bir köprüyü',120,826,62,CREAM,{w:900,al:'left'});txt('nasıl yıktı?',120,900,62,CREAM,{w:900,al:'left'});c.restore();
 c.save();c.globalAlpha=b;c.translate((1-b)*50,0);logo(1470,380,.95);txt('Kanat ve Köprü',1470,655,76,CREAM,{w:900});txt('Her hafta yeni bir',1470,728,40,CREAM,{w:600,a:.9});txt('mühendislik hikâyesi',1470,780,40,CREAM,{w:600,a:.9});const p=1+.03*Math.sin(t*4);chip('ABONE OL',1470,892,{size:56,bg:ORG,col:INK,sc:p,pad:56});c.restore();if(t>176)c.fillStyle=`rgba(0,0,0,${ss(176,177,t)})`,c.fillRect(0,0,W,H)}
const SC=[[0,s1],[13.5,title],[17.8,s2],[35.1,s3],[47.9,s4],[69.7,s5],[96.2,s6],[109.3,s7a],[117.1,s7b],[121.6,s7c],[126.6,s7d],[139.7,s7e],[153.6,s8],[157.9,s8b],[162.8,end]];
let OFF=null;const TR=.45;
function draw(t){let i=SC.length-1;while(i>0&&t<SC[i][0])i--;c.globalAlpha=1;const k=i>0?(t-SC[i][0])/TR:1;if(k<1){c.save();SC[i-1][1](t);c.restore();if(!OFF){OFF=document.createElement('canvas');OFF.width=W;OFF.height=H}const s=c;c=OFF.getContext('2d');c.save();SC[i][1](t);c.restore();c=s;c.globalAlpha=k*k*(3-2*k);c.drawImage(OFF,0,0);c.globalAlpha=1}else{c.save();SC[i][1](t);c.restore()}caption(t);if(t<.5){c.fillStyle=`rgba(0,0,0,${1-t/.5})`;c.fillRect(0,0,W,H)}}
