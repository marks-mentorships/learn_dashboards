// size: 2000x1150
// Reader gets: revenue fell 10% from January to March mostly because conversion fell, in every channel.
text('january to march 2026',1000,75,44,'middle',GREY);
// root
rect(730,110,540,190);
text('paid revenue',1000,170,52); text('1,333,160 to 1,200,000',1000,225,40); text('-10.0%',1000,280,48);
// three branches
highlight(765,480,470,190);
[360,1000,1640].forEach(x=>line(1000,305,x,475,{strokeWidth:3}));
const branch=(x,name,vals,pct)=>{rect(x-250,480,500,190); text(name,x,540,50); text(vals,x,595,40); text(pct,x,650,48);};
branch(360,'visits','63,779 to 66,906','+4.9%');
branch(1000,'conversion','4.62% to 4.15%','-10.1%');
branch(1640,'avg booking value','452.38 to 431.81','-4.5%');
text('×',680,595,70); text('×',1320,595,70);
// conversion by channel
text('conversion by channel',110,760,40,'start',GREY);
[['social','-11.6%'],['direct','-11.0%'],['search','-9.9%'],['partner','-8.7%']].forEach(([c,p],i)=>{
  const x=400+i*400; line(1000,675,x,850,{strokeWidth:2.4});
  rect(x-160,855,320,150); text(c,x,915,48); text(p,x,975,46);
});
signature();
