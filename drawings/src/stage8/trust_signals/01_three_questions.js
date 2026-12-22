// size: 2000x1100
// Reader gets: the page itself says how new the data is, what a number means and who to ask.
const win=frame(70,60,1240,960,'browser','homestay');
text('Homestay revenue',130,win+110,68,'start');
highlight(122,win+145,610,72);
text('Data through 2026-03-31',130,win+195,42,'start',GREY);
text('Paid bookings',130,win+320,46,'start');
ell(465,win+304,52,52,{strokeWidth:2.6}); text('?',465,win+319,40);
text('2,779',130,win+420,96,'start');
// the open tooltip
rect(430,win+360,820,200,{fill:'#fff',fillStyle:'solid',strokeWidth:2.6});
lines(['Number of bookings with status','paid, by booking date.'],465,win+440,42,64);
line(470,win+332,520,win+360,{strokeWidth:2.4});
// the open expander
rect(130,win+620,1120,240,{strokeWidth:2.6});
text('v  Definitions',165,win+685,44,'start');
line(130,win+715,1250,win+715,{strokeWidth:1.8});
lines(['Paid bookings: Number of bookings with','status paid, by booking date. Owner: An'],165,win+775,40,58);
// callouts
text('how new is it?',1680,200,56);
arrow([[1430,195],[1100,170],[760,win+180]],{strokeWidth:3,stroke:BLUE});
text('what does it mean?',1680,win+385,56);
arrow([[1450,win+400],[1360,win+420],[1270,win+430]],{strokeWidth:3});
text('who do i ask?',1680,win+650,56);
arrow([[1520,win+670],[1350,win+790],[1010,win+845]],{strokeWidth:3});
signature();
