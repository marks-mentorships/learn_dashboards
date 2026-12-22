// size: 2000x1050
// Reader gets: each table has its own grain, and many bookings point to one homestay and one visits row.
const table=(x,w,name,cols,y=270)=>{rect(x,y,w,110+cols.length*62);line(x,y+80,x+w,y+80,{strokeWidth:2.4});
  text(name,x+w/2,y+57,44);cols.forEach((c,i)=>text(c,x+40,y+138+i*62,38,'start'));};
highlight(765,150,470,75);
text('one row = one homestay',300,200,40);
text('one row = one booking',1000,200,40);
text('one row = one channel',1700,148,40);
text('on one day',1700,200,40);
table(60,480,'dim_listings',['listing_id','listing_name','city','price_per_night']);
table(760,480,'fct_bookings',['booking_id','user_id','listing_id','created_at','channel','status','nights','amount']);
table(1460,480,'fct_visits',['visit_date','channel','visits']);
// joins: many bookings on the middle side, one row on the outer side
line(540,400,650,400);line(650,400,650,532);line(650,532,760,532);
text('1',570,385,40);text('many',710,507,36);text('listing_id',652,590,38);
line(1240,613,1350,613);line(1350,613,1350,427);line(1350,427,1460,427);
text('many',1295,588,36);text('1',1430,410,40);
text('channel + day',1420,680,40,'start');
text('created_at = visit_date',1420,735,36,'start');
lines(['direct on 2025-01-01:','1 visits row (141 visits)','12 booking rows'],1420,810,40,58);
signature();
