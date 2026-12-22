// size: 2000x1100
// Reader gets: push bookings up, but the cancellation rate must stay under the 8% rail.
text('push this up',360,150,46,'middle',GREY);
arrow([[360,850],[364,560],[360,240]],{strokeWidth:9,stroke:BLUE});
text('paid bookings',360,930,54);
text('cancellation rate must stay under this',1330,150,46,'middle',GREY);
// February crossed the rail
highlight(1225,190,210,100);
// the rail at 8%
line(760,480,1900,478,{strokeWidth:7});
[820,1000,1180,1360,1540,1720,1860].forEach(x=>line(x,480,x-34,440,{strokeWidth:2}));
text('8% limit',760,420,46,'start');
// real months: y = 480 - (rate - 8) * 260
const pts=[['january','7.8%',930,540],['february','8.7%',1330,285],['march','7.2%',1730,700]];
pts.slice(1).forEach((p,i)=>line(pts[i][2],pts[i][3],p[2],p[3],{strokeWidth:2.4,roughness:0.8}));
pts.forEach(([m,v,x,y])=>{ell(x,y,30,30,{fill:INK,fillStyle:'solid'});
  text(v,x,m==='february'?y-35:y+80,52); text(m,x,930,48);});
text('2026',1330,995,40,'middle',GREY);
signature();
