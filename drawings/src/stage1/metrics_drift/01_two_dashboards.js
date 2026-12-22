// size: 2000x1150
// Reader gets: two dashboards differ by exactly the pending bookings, 0.15M.
// two dashboards
[[220,'marketing (Hoa)','$1.20M'],[1120,'sales (Bao)','$1.35M']].forEach(([x,name,value])=>{
  const yt=frame(x,60,660,330,'browser',name);
  text('revenue, March 2026',x+330,yt+80,42);
  text(value,x+330,yt+200,90);
});
// one shared bar: 1600 wide is 1.35M, so pending is 178 wide
highlight(1622,530,178,150);
rect(200,530,1600,150);
line(1622,530,1622,680);
text('paid  1.20M',911,625,56);
text('pending',1711,595,38);
text('0.15M',1711,650,42);
// what each team counts
const bracket=(x1,x2,y,label)=>{line(x1,y-30,x1,y);line(x1,y,x2,y);line(x2,y,x2,y-30);text(label,(x1+x2)/2,y+60,46);};
bracket(200,1622,740,'Hoa counts: paid');
bracket(200,1800,900,'Bao counts: paid + pending');
signature();
