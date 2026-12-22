// size: 2000x1000
// Reader gets: the first call goes to DuckDB, the same call again stops at the cache.
text('first rerun',300,190,48);
rect(80,220,520,110); text('load_revenue("Hanoi")',340,290,40);
text('second rerun',300,640,48);
rect(80,670,520,110); text('load_revenue("Hanoi")',340,740,40);
highlight(880,400,420,190);
rect(860,210,460,580); text('cache',1090,720,56);
rect(900,420,380,150); text('"Hanoi"',1090,480,42); text('$445,970',1090,540,48);
// the clock
ell(1320,210,130,130,{fill:'#fff',fillStyle:'solid'}); line(1320,210,1320,165); line(1320,210,1350,225);
text('ttl=600',1410,190,48,'start');
cyl(1600,200,300,300); text('DuckDB',1750,380,48);
arrow([[615,275],[1000,285],[1400,290],[1585,300]]);
text('runs the query',1470,345,38);
arrow([[1590,430],[1450,500],[1300,510]]);
text('stored',1470,560,38);
arrow([[615,725],[740,690],[850,570]],{stroke:BLUE,strokeWidth:4});
text('stops here: no query',1090,870,48);
signature();
