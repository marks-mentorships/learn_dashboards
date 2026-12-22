// size: 2000x900
// Reader gets: a clean table becomes a trusted dashboard only after six stops.
// the table: three real rows of fct_bookings
const rows=[['booking_id','status','amount'],['1','paid','600'],['2','paid','180'],['3','paid','1150']];
text('fct_bookings',330,110,50);
[90,310,470,630].forEach(x=>line(x,140,x,420));
[0,1,2,3,4].forEach(i=>line(90,140+i*70,630,140+i*70,{strokeWidth:i===1?3.2:2}));
rows.forEach((r,i)=>r.forEach((v,j)=>text(v,[200,390,550][j],188+i*70,i?42:38)));
// the dashboard
highlight(1440,270,390,100);
const yt=frame(1330,70,600,380,'browser','homestay');
text('paid revenue, March 2026',1630,yt+70,40);
text('$1,200,000',1630,yt+215,80);
text('data through 2026-03-31',1630,yt+285,38,'middle',GREY);
// the path with six stops
curve([[330,445],[330,560],[420,640],[700,650],[1000,640],[1300,650],[1560,640],[1640,570],[1640,490]],{strokeWidth:3});
arrow([[1640,540],[1641,505],[1640,468]],{strokeWidth:3});
['definition','query','chart','app','test','owner'].forEach((s,i)=>{const x=425+i*225;
  ell(x,645,56,56,{fill:'#fff',fillStyle:'solid'}); text(String(i+1),x,660,40); text(s,x,740,48);});
signature();
