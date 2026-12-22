// size: 2000x1200
// Reader gets: skipping empty days draws a line over them; a full list of days shows the zeros.
// real paid revenue in Hue for each day of March 2026, 0 = no booking
const v=[804,526,718,402,0,1627,1244,0,201,1129,0,2326,0,1033,1340,0,1426,1407,0,526,421,0,842,0,527,1369,814,316,814,402,804];
const X=i=>300+i*52.5;
function chart(base,title,pts){
  const Y=a=>base-a/2400*300;
  text(title,300,base-345,44,'start');
  line(270,base,1900,base,{strokeWidth:3}); line(270,base,270,base-310,{strokeWidth:3});
  [0,1000,2000].forEach(a=>{text('$'+a,250,Y(a)+12,34,'end',GREY); line(262,Y(a),278,Y(a),{strokeWidth:2});});
  for(let k=1;k<pts.length;k++)line(X(pts[k-1]),Y(v[pts[k-1]]),X(pts[k]),Y(v[pts[k]]),{strokeWidth:3,roughness:0.6});
  pts.forEach(i=>ell(X(i),Y(v[i]),14,14,{fill:INK,fillStyle:'solid',strokeWidth:1.5}));
  [0,7,14,21,30].forEach(i=>text('Mar '+(i+1),X(i),base+48,34,'middle',GREY));
}
const all=v.map((_,i)=>i), booked=all.filter(i=>v[i]>0);
highlight(290,1040,1600,44);
chart(460,'GROUP BY day: 23 rows, the line skips 8 days',booked);
chart(1060,'every day listed: 31 rows, 8 of them are 0',all);
signature();
