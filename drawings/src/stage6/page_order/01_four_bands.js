// size: 2000x1200
// Reader gets: a page reads from top to bottom in four bands: KPI row, trend, breakdown, detail.
highlight(540,190,330,85);
frame(480,40,1220,1120,'browser','homestay, January 2026');
[345,590,885].forEach(y=>line(480,y,1700,y,{strokeWidth:2}));
// reading order
arrow([[110,150],[106,600],[110,1100]],{strokeWidth:4});
text('read down',130,110,40);
[['1. KPI row',235],['2. trend',480],['3. breakdown',750],['4. detail',1030]].forEach(([s,y])=>text(s,160,y,46,'start'));
// band 1: three numbers
[['paid revenue','$1,333,160',705],['paid bookings','2,947',1090],['avg booking value','$452',1475]].forEach(([l,v,x])=>{
  text(l,x,172,36,'middle',GREY); text(v,x,258,66);});
// band 2: paid revenue by month, real totals, y from zero
text('paid revenue by month',510,395,36,'start',GREY);
const pts=[1106140,1093260,1167320,1193310,1232800,1333160].map((v,i)=>[640+i*185,528-v/1333160*115]);
line(600,530,1640,530,{strokeWidth:2});
for(let i=1;i<pts.length;i++)line(...pts[i-1],...pts[i],{strokeWidth:3.6});
pts.forEach(p=>ell(p[0],p[1],14,14,{fill:INK,fillStyle:'solid'}));
['Aug','Sep','Oct','Nov','Dec','Jan'].forEach((m,i)=>text(m,640+i*185,566,34));
// band 3: paid revenue by city, adds up to the first KPI
text('paid revenue by city',510,635,36,'start',GREY);
[['Hanoi',445970],['Da Nang',349410],['Ho Chi Minh City',296330],['Hoi An',120680],['Da Lat',97800],['Hue',22970]].forEach(([c,v],i)=>{
  const y=655+i*37, w=v/445970*620;
  text(c,860,y+28,34,'end'); rect(880,y+4,w,27,{strokeWidth:2,fill:BLUE,fillStyle:'solid',roughness:0.8});
  text(v.toLocaleString('en-US'),895+w,y+30,34,'start');});
// band 4: real rows
const cols=[600,825,1080,1350,1580];
['booking_id','created_at','city','channel','amount'].forEach((h,i)=>text(h,cols[i],940,36,'middle',GREY));
line(500,958,1680,958,{strokeWidth:2});
[['32329','2026-01-31','Hanoi','partner','140'],['32328','2026-01-31','Da Nang','partner','340'],['32325','2026-01-31','Da Nang','partner','130']]
  .forEach((r,j)=>r.forEach((v,i)=>text(v,cols[i],1010+j*55,36)));
signature();
