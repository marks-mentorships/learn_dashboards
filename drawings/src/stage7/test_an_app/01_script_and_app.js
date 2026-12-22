// size: 2000x1000
// Reader gets: a test script runs the app in memory, changes a filter and reads values, with no browser.
const y1=frame(80,110,780,720,'editor','test_revenue.py');
lines(['at = AppTest.from_file(...)','at.run()','','at.selectbox(key="city")','  .select("Da Nang").run()','','at.metric[0].value'],120,y1+90,44,80);
rect(1330,110,590,720,{strokeLineDash:[18,16]});
text('the app, in memory',1625,185,50);
text('no browser window',1625,250,40,'middle',GREY);
text('Paid revenue, March 2026',1625,370,40);
rect(1420,420,410,80); text('city: Da Nang',1625,474,44);
highlight(1465,590,320,100);
text('Paid revenue',1625,570,40);
text('$316,520',1625,665,76);
arrow([[880,310],[1080,270],[1305,280]],{strokeWidth:3});
text('1. run',1100,245,48);
arrow([[880,520],[1100,470],[1400,462]],{strokeWidth:3,stroke:BLUE});
text('2. select',1100,440,48);
arrow([[1450,665],[1150,720],[880,700]],{strokeWidth:3});
text('3. read',1100,780,48);
signature();
