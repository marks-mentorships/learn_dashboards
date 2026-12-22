// size: 2000x1000
// Reader gets: hold the same five questions next to any BI tool; the modeling layer is the one to look at first.
rect(90,90,930,830);
rect(430,60,250,70,{fill:'#fff',fillStyle:'solid'});
highlight(130,600,850,100);
['speaks SQL?','data queried in place?','our team can run it?','modeling layer?','built for ELT?'].forEach((s,i)=>{
  const y=230+i*140;
  rect(150,y-50,66,66);
  line(162,y-20,180,y,{strokeWidth:4}); line(180,y,230,y-70,{strokeWidth:4});
  text(s,270,y+4,52,'start');
});
const yt=frame(1290,240,600,430,'browser','any BI tool');
[[1360,130],[1450,210],[1540,170],[1630,260]].forEach(([x,h])=>rect(x,640-h,60,h));
line(1330,640,1760,640);
arrow([[1270,470],[1150,450],[1040,470]]);
text('ask before you buy',1590,760,44,'middle',GREY);
signature();
