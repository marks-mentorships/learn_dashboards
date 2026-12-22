// size: 2000x900
// Reader gets: the chosen value goes into the ? of the query, and the result comes back to the metric.
text('selectbox',330,120,46);
rect(130,170,400,90); text('Channel: social',330,228,44);
text('the query',1320,120,46);
frame(760,160,1120,400,'editor','sql');
highlight(1085,438,70,60);
lines(['SELECT count(*) AS bookings','FROM fct_bookings',"WHERE status = 'paid'"],800,295,40,56);
text('AND channel = ?',830,480,40,'start');
arrow([[330,285],[420,460],[700,610],[980,600],[1090,560],[1120,505]],{stroke:BLUE,strokeWidth:4});
text('"social"',270,500,48);
text('March 2026 only',1850,520,38,'end',GREY);
rect(130,640,520,180); text('Paid bookings',390,705,44); text('719',390,785,72);
arrow([[1500,575],[1380,720],[1000,770],[680,735]]);
text('result',1150,710,46);
signature();
