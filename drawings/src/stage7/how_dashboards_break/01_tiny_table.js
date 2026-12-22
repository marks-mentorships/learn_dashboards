// size: 2000x1200
// Reader gets: on five rows you know the answer by hand, so a broken rule shows at once.
const rows=[['booking_id','status'],['1','paid'],['2','paid'],['3','pending'],['4','cancelled'],['5','paid']];
text('five rows',400,80,50);
[100,430,700].forEach(x=>line(x,110,x,110+6*72));
rows.forEach((r,i)=>{line(100,110+i*72,700,110+i*72);text(r[0],265,160+i*72,i?42:38);text(r[1],565,160+i*72,i?42:38);});
line(100,110+6*72,700,110+6*72);
// correct rule
highlight(1010,195,560,110);
text("rule: status = 'paid'",1290,160,44);
text('query gives 3',1290,265,60);
text('by hand I count 3',1290,375,50,'middle',GREY);
arrow([[730,300],[830,270],[960,255]]);
line(1680,265,1720,310,{strokeWidth:7}); line(1720,310,1820,190,{strokeWidth:7});
// broken rule
line(100,640,1900,645,{strokeWidth:1.8,stroke:GREY});
text('same five rows',400,730,50);
[100,430,700].forEach(x=>line(x,760,x,760+6*60));
rows.forEach((r,i)=>{line(100,760+i*60,700,760+i*60);text(r[0],265,803+i*60,36);text(r[1],565,803+i*60,36);});
line(100,760+6*60,700,760+6*60);
text("broken rule: status <> 'cancelled'",1290,820,44,'middle',BLUE);
text('query gives 4',1290,925,60);
text('by hand I count 3',1290,1035,50,'middle',GREY);
arrow([[730,950],[830,920],[960,915]]);
line(1700,870,1810,960,{strokeWidth:7}); line(1810,870,1700,960,{strokeWidth:7});
signature();
