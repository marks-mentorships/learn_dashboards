// size: 2000x1150
// Reader gets: one definition card with seven parts feeds every dashboard the same number.
rect(80,60,1100,1000);
line(80,180,1180,180);
text('paid revenue',630,142,64);
const parts=[['expression','add up amount'],['table','fct_bookings'],['filter','paid bookings only'],
  ['time column','booking date'],['unit','US dollars'],['description','pending, cancelled left out'],['owner','An']];
parts.forEach(([part,value],i)=>{const y=270+i*120;
  text(part,120,y,44,'start',GREY); text(value,480,y,46,'start');
  if(i<6) line(110,y+48,1150,y+48,{strokeWidth:1.6});
});
highlight(465,460,470,75);
[[120,'marketing (Hoa)'],[600,'sales (Bao)']].forEach(([y,name])=>{
  const yt=frame(1420,y,540,360,'browser',name);
  text('March 2026',1690,yt+85,42);
  text('$1.20M',1690,yt+210,90);
});
arrow([[1190,450],[1300,370],[1405,320]]);
arrow([[1190,650],[1300,730],[1405,780]]);
signature();
