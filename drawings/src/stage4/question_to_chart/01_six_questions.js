// size: 2070x1200
// Reader gets: each kind of question has its own chart.
const cell = (col,row) => [60 + col*640, 50 + row*560];
const axes = (x,y) => { line(x+70,y+40,x+70,y+330); line(x+70,y+330,x+530,y+330); };
const bar = (x,y,w,h,fill=INK) => rect(x,y,w,h,{fill,fillStyle:'hachure',strokeWidth:2.6});
const label = (x,y,a,b,name) => { text(name,x+300,y+420,52); text(a,x+300,y+475,36,'middle',GREY); text(b,x+300,y+520,36,'middle',GREY); };
let x,y;
// real rows of the practice database; visits and paid bookings are one value per day of March 2026
const visitsMar=[2442,1798,1900,1864,2031,2460,2427,2469,1851,2088,2089,2048,2514,2334,2576,1782,1933,1854,2010,2564,2516,2374,1857,1984,2009,1927,2469,2458,2412,1855,2011];
const bookedMar=[101,64,78,85,85,106,107,107,71,87,82,87,100,98,107,73,73,74,82,109,108,107,75,81,84,86,99,105,102,77,79];
const tick = (s,px,py,anchor='middle') => text(s,px,py,34,anchor,GREY);
// line: visits on each day of March
[x,y]=cell(0,0); axes(x,y);
visitsMar.map((v,i)=>[x+90+i*14,y+330-v/2600*280]).reduce((p,q)=>{line(p[0],p[1],q[0],q[1],{strokeWidth:3.5,roughness:0.6});return q;});
tick('0',x+55,y+340,'end'); tick('2,600',x+80,y+40,'start');
label(x,y,'how did visits change','each day in March?','line');
// bar: paid bookings by channel, March 2026
[x,y]=cell(1,0); axes(x,y);
[['search',1143],['social',719],['direct',660],['partner',257]].forEach(([n,v],i)=>{const h=v/1143*230; bar(x+100+i*108,y+330-h,78,h); tick(n,x+139+i*108,y+315-h);});
label(x,y,'which channel brought','the most bookings?','bar');
// stacked bar: paid bookings by city (Hanoi, Da Nang, the other four), five quarters
[x,y]=cell(2,0); axes(x,y);
[[1654,1273,2133],[2026,1449,2585],[2298,1844,2899],[2639,2009,3315],[2611,2025,3358]].forEach((s,i)=>{let base=y+330;s.forEach((v,j)=>{const h=v/8000*260;base-=h;bar(x+95+i*84,base,60,h,[INK,GREY,'none'][j]);});});
tick('Q1 2025',x+125,y+365); tick('Q1 2026',x+461,y+365);
tick('Hanoi, Da Nang, other cities',x+300,y+30);
label(x,y,'how did the cities split','bookings in each quarter?','stacked bar');
// scatter: one dot per day of March, visits on x and paid bookings on y
[x,y]=cell(0,1); axes(x,y);
visitsMar.forEach((v,i)=>ell(x+90+(v-1700)/900*420,y+310-(bookedMar[i]-60)/55*260,14,14,{fill:INK,fillStyle:'solid',roughness:0.6}));
tick('1,700 visits',x+90,y+365,'start'); tick('2,600',x+510,y+365,'end');
label(x,y,'do days with more visits','get more bookings?','scatter');
// histogram: number of days in each band of 200 visits, all 455 days
[x,y]=cell(1,1); axes(x,y);
[7,48,73,79,86,73,41,29,19].forEach((n,i)=>bar(x+100+i*46,y+330-n/86*270,46,n/86*270));
tick('800',x+100,y+365); tick('2,600 visits',x+514,y+365);
label(x,y,'how many visits does','a usual day get?','histogram');
// single number
[x,y]=cell(2,1); highlight(x+120,y+140,360,120);
rect(x+70,y+60,460,270);
text('1,989',x+300,y+235,120);
text('guests, March 2026',x+300,y+300,36,'middle',GREY);
label(x,y,'how many guests paid','this month?','single number');
signature();
