// Animação do exemplo. scene(t) desenha o quadro do instante t; w(linha,palavra,n) dá o tempo em que a palavra é dita.
const CAPA=()=>w('d7','quentinho')-.2;
function scene(t){
 g.fillStyle='#000';g.fillRect(0,0,1920,1080);
 const a2=s('a2'),b6=s('b6'),c1=s('c1'),c2=s('c2'),c3=w('c3','LLM'),d1=s('d1'),e1=s('e1'),f1=s('f1'),g1=s('g1'),robo=w('a2','robô');
 const AX=tr(t,960,[a2,1500,1.1],[c1,960,1.1],[f1,1500,1.1],[g1,960,1.1]),AY=tr(t,520,[d1,220],[e1,500],[f1,520],[g1,450]);
 const AW=tr(t,470,[robo-.3,340],[c3,400],[d1,340]),AH=tr(t,150,[c3,190],[d1,150]);
 // documents read by the program
 const docs=(a,b,fn)=>{for(let i=0;i<46;i++){const per=3.2,o=i/46*per,u=((t-a-o)%per+per)%per/per,born=t-u*per;if(t<a||born<a||born>b)continue;const[x,y,al]=fn(i+Math.floor((t-a-o)/per)*7,ez(u)*.6+u*.4);g.save();g.globalAlpha=al*.85;icon('file',x,y,46,i%3?GR:SAND);g.restore()}};
 docs(c2+.2,w('c3')-.6,(i,u)=>{const A=i*2.39996,R=1150*(1-u);return[960+Math.cos(A)*R,520+Math.sin(A)*R*.75,Math.min(1,u*5,(1-u)*6)]});
 if(t>g1)docs(w('g2','aprende'),END-1,(i,u)=>[lerp(120,900,u),450+Math.sin(i*2.4)*230*(1-u),Math.min(1,u*5,(1-u)*5)]);
 const es=w('g2','escreve');if(t>es){['um','pedaço','de','cada','vez'].forEach((q,i)=>{const W=mw(q,40,500,1)+28,xs=[1218,1358,1498,1614,1742],u=ez((t-es-.35*i-.2)/.9);if(u>0){g.save();g.globalAlpha=u;const x=lerp(960,xs[i],u);rect(x,450,W,76,SAND);g.globalAlpha=ez((u-.6)*2.5);T(t,q,x,452,40,es,1e9,{m:1});g.restore()}})}
 // client and wires
 const cin=w('a2','clientes');
 const CX=tr(t,-260,[cin-.2,330],[c1,-260],[f1+.3,330],[g1,-260]);
 const ex=(q,r,tq,ta,te,rc,o={})=>{T(t,q,905,405,40,tq,o.qe||te,{hl:o.hl});T(t,r,905,642,44,ta+.5,te,{c:rc})};
 const q1=w('a4','qual'),r1=w('a5','das'),q2=w('b1','tá'),r2=w('b2','não',1),q3=w('b3','qual'),r3=w('b4','manda'),q4=w('f2','feriado')-.6,r4=w('f2','sim'),r5=w('f5','não'),f4=s('f4'),f5=s('f5');
 if(t<c1+1||t>f1){const A=t<f1?cin+.6:f1+1.2,Z=t<f1?c1-.1:g1-.1;
  const up=[w('a2','mensagem'),s('a3')+2,q1+.3,q2+.3,q3+.3,s('b5')+1.5,...every(b6,c1),q4+.3,f4+2,f5-.9,...every(s('f6')+.6,g1,3)],dn=[r1-.5,r2-.5,r3-.4,r4-.5,r5-.6];
  wire(t,[[525,470],[1310,470]],A,Z,up);wire(t,[[1310,574],[525,574]],A,Z,dn,SAND)}
 ex('Qual o horário de vocês?','Das 7h às 19h.',q1,r1,s('b1')-.5,SAND,{hl:'horário'});
 ex('Tá aberto amanhã cedo?','Não entendi.',q2,r2,s('b3')-.5,RED);
 ex('Qual o horário do ônibus que passa aí?','Das 7h às 19h.',q3,r3,c1-.3,RED,{hl:'horário'});
 ex('Vocês abrem no feriado?','Sim, das 8h às 13h.',q4,r4,w('f3','falso')-.5,SAND,{qe:g1-.3});
 T(t,'Sim, das 8h às 13h.',905,642,44,w('f3','falso')-.1,f4,{c:RED});
 T(t,'Não abrimos no feriado.',905,642,44,r5+.3,g1-.3,{c:GRN});
 T(t,'Alucinação',960,200,64,w('f3','alucinação'),f4,{c:RED});
 T(t,'Contexto',960,200,64,w('f4','contexto'),s('f6')+.1,{c:SAND});
 const cf=w('f6','importante');
 box(t,CX,520,340,150,cin-.3,1e9,[['Cliente',cin,'user']],{c:env(t,r1+.5)>.2||env(t,r5+.5)>.2?SAND:LN});
 box(t,905,800,400,110,cf,g1-.3,[['Confira',cf,'search']],{c:BLUE});
 // rule
 const ru=w('a3','regra'),RY=tr(t,800,[c1,520]);
 wire(t,[[1500,738],[1500,606]],ru+.5,c1-.1,[w('a3','manda'),r1-1.3,r3-1.3,...every(b6+1,c1,3)],SAND);
 box(t,tr(t,1500,[c1,960,1.1]),RY,500,110,ru-.2,c1+.4,[['“horário” → 7h às 19h',w('a3','horário')-.3,'rule']],{z:34,c:env(t,w('b5','letras')-.4,2)>.1?RED:env(t,r3-1,1.6)>.1?SAND:LN});
 [['aberto',330],['abre',560],['funciona',790],['fecha',1030]].forEach(([q,x],i)=>{const a=w('b6',q);box(t,tr(t,x,[c1+i*.07,960,1]),tr(t,800,[c1+i*.07,520,1]),200,90,a-.1,c1+.5,[[q,a]],{z:32,c:SAND})});
 [['Vai abrir domingo?',410],['Até que horas?',750],['Já fechou?',1060]].forEach(([q,x],i)=>{const a=w('b7','outro')+i*.7;box(t,tr(t,x,[c1+i*.07,960,1]),tr(t,930,[c1+i*.07,520,1]),i==0?350:i==1?290:250,86,a,c1+.5,[[q,a]],{z:30,c:RED})});
 // unknown bakery, then context sheet
 const pk=w('f1','padaria'),fi=w('f4','ficha');
 wire(t,[[1500,738],[1500,606]],fi+.5,g1-.2,[w('f4','contexto')-.6,w('f5','fechado'),...every(s('f6'),g1,2.6)],SAND);
 box(t,1500,800,500,110,pk-.2,g1-.1,[['Padaria da Rita',pk,'shop'],['Ficha da padaria',fi+.1,'file'],['Feriado: fechado',w('f5','feriado'),'file']],{z:36,c:t>fi?SAND:LN,tc:t>fi?INK:GR});
 // product names
 const pA=w('c4','Claude'),pB=w('c4','ChatGPT');
 T(t,'Modelo de linguagem grande',960,310,56,w('c3','modelo'),d1-.4,{c:SAND});
 wire(t,[[900,620],[900,700],[660,700],[660,782]],pA-.3,d1-.2,every(pA+.3,d1,1.8));wire(t,[[1020,620],[1020,700],[1260,700],[1260,782]],pB-.3,d1-.2,every(pB+.3,d1,1.8));
 box(t,660,845,360,110,pA-.1,d1-.1,[['Claude',pA,'chat']],{});box(t,1260,845,360,110,pB-.1,d1-.1,[['ChatGPT',pB,'chat']],{});
 // next-piece prediction
 const ts=w('d2','pão')-.3,tk=w('d9','tokens'),pt=w('d9','parte')-.6,ds=e1-.2,c_=[w('d5','do'),w('d6','forno'),w('d7','quentinho')];
 const it=[['O',ts],['pão',ts+.15],['saiu',ts+.35],['do',c_[0]],['forno',c_[1]],['quent',c_[2]],['inho',c_[2]]];
 if(t>d1&&t<e1+1){
  wire(t,[[960,312],[960,tr(t,425,[tk-.5,470])]],d1+.8,ds,[d1+2,...c_.map(x=>x-.9),s('d8')+.3,s('d8')+1.7,...every(tk,e1,2.2)]);
  const gp=tr(t,40,[tk-.4,64]),g2=tr(t,0,[pt-.3,64]),ws=it.map(q=>mw(q[0],72,500,1)),sh=q=>ez((t-q+.5)/.6);
  let tot=ws[0]+ws[1]+ws[2]+2*gp+sh(c_[0])*(ws[3]+gp)+sh(c_[1])*(ws[4]+gp)+sh(c_[2])*(ws[5]+ws[6]+gp+g2);let X=960-tot/2;const Y=tr(t,490,[tk-.5,550]);
  it.forEach(([q,a],i)=>{const W=ws[i],cx=X+W/2;X+=W+(i==5?g2:gp);
   if(i<3)T(t,q,cx,Y,72,a,ds,{m:1});
   else{const f=ez((t-a)/.75);if(f>0){const wx=i==6?ws[5]:0;const sx=lerp(640-(i>=5?mw('quentinho',40,500,1):mw(q,40,500,1))+(i==6?mw('quent',40,500,1):0)+mw(q,40,500,1)/2,cx,f),sy=lerp(650,Y,f),z=lerp(40,72,f);g.save();g.globalAlpha=1-ez((t-ds)/.4);g.font=font(z,500,1);g.textAlign='center';g.textBaseline='middle';g.fillStyle=t<a+2?SAND:INK;g.fillText(q,sx,sy);g.restore()}}
   const ol=on(t,tk+i*.09,ds,.4);if(ol>0){const j=i>=5&&g2<30;if(!(j&&i==6)){const WW=j?ws[5]+ws[6]+g2+36:W+36,CX2=j?cx-W/2+(ws[5]+ws[6]+g2)/2:cx;g.save();g.globalAlpha=ol;g.beginPath();g.roundRect(CX2-WW/2,Y-60,WW,120,6);g.strokeStyle=i>=5&&t>pt?SAND:BLUE;g.lineWidth=3;g.stroke();g.restore()}}});
  const R=[[w('d3','chance')-.2,c_[0],[['do',70,w('d4','do')],['quente',20,w('d4','quente')],['caro',10,w('d4','caro')]]],[w('d6','prevê')-.1,c_[1],[['forno',82],['mercado',11],['carro',7]]],[Math.min(s('d7'),c_[1]+.75),c_[2],[['quentinho',64],['agora',25],['cedo',11]]]];
  const ta=R[0][0],te=c_[2]+.5;
  [650,750,850].forEach((y,j)=>{const k=on(t,ta+j*.12,te+j*.05,.5);if(k<=0)return;g.save();g.globalAlpha=k;g.beginPath();g.roundRect(690,y-18,600*k,36,4);g.fillStyle='#1B2229';g.fill();g.restore();
   R.forEach(([a,c,rw])=>{const[q,p,t0=a+j*.1]=rw[j],z=c+.35,v=ez((t-t0)/.6)*(1-ez((t-z)/.4));if(v<=0)return;if(v>.01){g.save();g.beginPath();g.roundRect(690,y-18,Math.max(6,600*p/100*v),36,4);g.fillStyle=j?'#5C6874':SAND;g.fill();g.restore()}
    if(!(j==0&&t>c))T(t,q,640,y,40,t0,z,{l:'right',m:1});T(t,p+'%',1330,y,40,t0,z,{l:'left',m:1,c:j?GR:INK})})});
  box(t,960,490,150,110,w('d1','próximo')-.2,ts-.7,[['?',w('d1','próximo')]],{z:56,c:BLUE,tc:BLUE});
  T(t,'Tokens',960,800,64,tk+.1,ds,{c:BLUE});
 }
 // training phases
 if(t>e1-.2&&t<f1+1){const fz=f1-.2,du=w('e1','duas'),e2=s('e2'),e3=s('e3'),e3b=s('e3b'),e4=s('e4'),e5=s('e5'),e6=s('e6'),e7=s('e7');
  box(t,650,160,480,110,du-.2,fz,[['1. Pré-treino',w('e2','pré-treino')-.2,'file']],{c:t>e2&&t<e6?SAND:LN});box(t,1270,160,480,110,du,fz,[['2. Ajuste fino',w('e6','ajuste')-.2,'adj']],{c:t>e6?SAND:LN});
  if(t<w('e2','pré-treino')+.1)T(t,'1',650,162,44,du+.2,w('e2','pré-treino')-.6,{c:GR});if(t<w('e6','ajuste'))T(t,'2',1270,162,44,du+.4,w('e6','ajuste')-.6,{c:GR});
  const le=w('e2','lê'),gs=w('e2','adivinhar'),aj=w('e3','ajusta'),pr=w('e3','números'),e3z=e3b-.2;
  wire(t,[[960,672],[960,586]],le+.3,e3z,[le+.8,e3+.2,aj]);
  T(t,'A padaria abre às',900,730,56,le,e3z);const gx=900+mw('A padaria abre às',56)/2+24;
  T(t,'___',gx,730,56,le+.5,gs,{l:'left',c:GR});T(t,'terça',gx,730,56,gs+.3,aj-.1,{l:'left',c:RED});T(t,'sete',gx,730,56,aj+.4,e3z,{l:'left',c:GRN});
  for(let i=0;i<72;i++){const x=960+(i%24-11.5)*44,y=850+Math.floor(i/24)*44,k=on(t,pr+(i%24)*.02,e4-.3+(i%24)*.01,.4);if(k<=0)continue;const v=.5+.5*Math.sin(i*12.9+Math.floor(i*7.7)+t*(1+i%5*.35));g.save();g.globalAlpha=k*(.2+.8*v);g.fillStyle=i%4?BLUE:SAND;g.beginPath();g.roundRect(x-14,y-14,28,28,4);g.fill();g.restore()}
  T(t,'Parâmetros',960,1010,44,w('e3','parâmetros'),e4-.3,{c:GR});
  T(t,'GPT-3, 2020',960,650,40,w('e3b','GPT-3'),e4-.3,{c:GR});T(t,'175 bilhões',960,745,100,w('e3b','cento'),e4-.3,{w:600});
  const jt=w('e4','jeitos'),e4z=e5-.2;
  [['Tá aberto amanhã?',360],['Vai abrir domingo?',500],['Até que horas?',640]].forEach(([q,y],i)=>{const a=w('e4','muitos')+i*.35;wire(t,y==500?[[612,500],[768,500]]:[[612,y],[680,y],[680,y<500?470:530],[768,y<500?470:530]],a+.4,e4z,every(a+.9+i*.5,e5,2.2));box(t,370,y,460,100,a,e4z,[[q,a,'chat']],{z:34})});
  wire(t,[[1152,500],[1300,500]],jt+.3,fz,[...every(jt+1,e5-.5,2.2),w('e5','virar')-.2,e7+.4,w('e7','responder')],SAND);
  box(t,1540,500,460,110,jt+.5,e4z,[['Horário da padaria',jt+.6,'check']],{z:36,c:GRN});
  const pq=e5+.5,ls=w('e5','lista');
  wire(t,[[612,500],[768,500]],pq,fz,[pq+.3,ls-.8,...every(e6+.5,f1,2.6)]);
  box(t,360,500,490,110,pq-.2,fz,[['Qual a capital da França?',pq-.1,'user']],{z:32});
  const ev=w('e6','avaliam');
  [['Qual a capital da Itália?',400],['Qual a capital do Japão?',540]].forEach(([q,y],i)=>box(t,1560,y+30,490,110,ls+i*.4-.3,e7+.1,[[q,ls+i*.4,'chat'],...(0?[]:[])],{z:32,c:t>ev?RED:LN,ic:t>ev?RED:INK}));
  const ps=w('e6','pessoas'),bo=w('e6','boas');
  wire(t,[[960,778],[960,586]],ps+.4,fz,[bo-.2,ev,...every(ev+1.6,f1,2.2)],SAND);
  box(t,960,840,340,110,ps-.1,fz,[['Pessoas',ps,'users']]);
  box(t,tr(t,1380,[e7,1560,1]),tr(t,840,[e7,500,1]),280,110,bo-.2,fz,[['É Paris.',bo,'check']],{c:GRN,ic:GRN});
 }
 // the actor, always on screen
 const act=env(t,r1-1.2)+env(t,r3-1.3)+env(t,r4-1.2)+env(t,r5-1.3)+c_.reduce((q,x)=>q+env(t,x-1),0);
 const pg=w('c1','programa');
 box(t,AX,AY,AW,AH,.1,1e9,[['Padaria da Rita',.4,'shop'],['Robô',robo,'bot'],['Programa',pg,'cpu'],['LLM',c3,'cpu']],{z:t>c3?52:42,c:t>c3||act>.1?SAND:LN,lw:2.5+2*cl(act),w:t>c3?600:500});
 T(t,'Aprende com muito texto.',960,740,56,w('g2','aprende'));T(t,'Escreve um pedaço de cada vez.',960,840,56,es);
}
