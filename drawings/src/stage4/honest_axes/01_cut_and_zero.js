// size: 2000x1100
// Reader gets: a cut axis and a-to-z order make Hue look like nothing and hide the ranking.
const cities = [['Da Lat',85143],['Da Nang',316520],['Hanoi',394020],['Ho Chi Minh City',262941],['Hoi An',120358],['Hue',21018]];
const panel = (x0, rows, floor, title, sub) => {
  text(title, x0+450, 90, 56); text(sub, x0+450, 150, 40, 'middle', GREY);
  const base = x0+320;
  rows.forEach(([name,v],i)=>{ const y=230+i*120, w=(v-floor)/(400000-floor)*480;
    text(name, base-20, y+48, 36, 'end');
    rect(base, y, w, 66, {fill:INK,fillStyle:'hachure',strokeWidth:2.6,roughness:0.9});
    text(v.toLocaleString('en-US'), base+w+18, y+48, 36, 'start'); });
  line(base,210,base,950);
  text(floor.toLocaleString('en-US'), base, 1000, 40);
};
highlight(60,822,540,86);
panel(20, cities, 15000, 'misleading', 'axis starts at 15,000, a to z');
panel(1000, [...cities].sort((a,b)=>b[1]-a[1]), 0, 'honest', 'axis starts at 0, sorted');
line(990,60,990,990,{strokeWidth:2,stroke:GREY});
text('paid revenue by city, March 2026 (USD)', 800, 1060, 40, 'middle', GREY);
signature();
