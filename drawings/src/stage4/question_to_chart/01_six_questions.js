// size: 2000x1200
// Reader gets: each kind of question has its own chart.
const cell = (col,row) => [60 + col*640, 50 + row*560];
const axes = (x,y) => { line(x+70,y+40,x+70,y+330); line(x+70,y+330,x+530,y+330); };
const bar = (x,y,w,h,fill=INK) => rect(x,y,w,h,{fill,fillStyle:'hachure',strokeWidth:2.6});
const label = (x,y,a,b,name) => { text(name,x+300,y+400,52); text(a,x+300,y+455,36,'middle',GREY); text(b,x+300,y+500,36,'middle',GREY); };
let x,y;
// line: change over time
[x,y]=cell(0,0); axes(x,y);
[[110,270],[190,230],[270,245],[350,170],[430,130],[510,90]].reduce((p,q)=>{line(x+p[0],y+p[1],x+q[0],y+q[1],{strokeWidth:4});return q;});
label(x,y,'how did visits change','each day in March?','line');
// bar: paid bookings by channel, March 2026
[x,y]=cell(1,0); axes(x,y);
[1143,719,660,257].forEach((v,i)=>bar(x+100+i*108,y+330-v/1143*270,70,v/1143*270));
label(x,y,'which channel brought','the most bookings?','bar');
// stacked bar
[x,y]=cell(2,0); axes(x,y);
[[90,60,70],[110,70,60],[100,95,80]].forEach((s,i)=>{let base=y+330;s.forEach((h,j)=>{base-=h;bar(x+125+i*140,base,80,h,[INK,GREY,'none'][j]);});});
label(x,y,'how did the status mix','split in each quarter?','stacked bar');
// scatter
[x,y]=cell(0,1); axes(x,y);
[[120,290],[150,250],[190,265],[230,220],[265,235],[300,180],[340,195],[370,150],[415,160],[450,110],[495,95]]
  .forEach(([a,b])=>ell(x+a,y+b,18,18,{fill:INK,fillStyle:'solid'}));
label(x,y,'do days with more visits','get more bookings?','scatter');
// histogram
[x,y]=cell(1,1); axes(x,y);
[80,170,260,200,110,50].forEach((h,i)=>bar(x+100+i*68,y+330-h,68,h));
label(x,y,'how many nights do','most stays last?','histogram');
// single number
[x,y]=cell(2,1); highlight(x+120,y+140,360,120);
rect(x+70,y+60,460,270);
text('1,989',x+300,y+235,120);
text('guests, March 2026',x+300,y+300,36,'middle',GREY);
label(x,y,'how many guests paid','this month?','single number');
signature();
