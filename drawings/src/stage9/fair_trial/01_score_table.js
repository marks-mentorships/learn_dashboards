// size: 2000x1000
// Reader gets: the second-best total is still out, because it scored 0 on the must-have.
const cols=[180,450,680,910,1140,1370,1690];
[['tool'],['speaks','SQL'],['data in','place'],['team can','run it'],['modeling','layer'],['fits','ELT'],['total']]
  .forEach((h,i)=>lines(h,cols[i],h.length>1?105:130,42,50,'middle'));
text('must-have',cols[4],215,36,'middle',BLUE);
text('weight',cols[0],285,38,'middle',GREY);
[2,1,2,2,1].forEach((w,i)=>text(String(w),cols[i+1],285,38,'middle',GREY));
line(70,315,1850,315);
highlight(1080,465,120,90);
[['Harbor',3,3,2,3,3,22],['Pebble',3,3,3,0,3,18],['Lotus',1,3,2,3,2,17],['Bamboo',2,1,3,2,1,16]].forEach((r,i)=>{
  const y=400+i*130;
  r.forEach((v,j)=>text(String(v),cols[j],y+(j?0:0),j?50:48));
  line(70,y+48,1850,y+48,{strokeWidth:1.8});
});
// strike the name and the total only, so the scores and the 0 stay readable
line(90,515,280,505,{strokeWidth:5}); line(1630,515,1760,505,{strokeWidth:5});
text('out',1830,520,48,'start',BLUE);
text('total = sum of score × weight',960,920,44);
signature();
