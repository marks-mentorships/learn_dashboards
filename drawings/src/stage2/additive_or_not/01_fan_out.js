// size: 2000x1100
// Reader gets: a join repeats the visits row once for each booking, so summing visits is wrong.
function table(x,y,cols,widths,rows,name){
  const w=widths.reduce((a,b)=>a+b,0), h=(rows.length+1)*74;
  text(name,x+w/2,y-28,44);
  for(let i=0;i<=rows.length+1;i++)line(x,y+i*74,x+w,y+i*74,{strokeWidth:i===1?3.2:2});
  let cx=x; [...widths,0].forEach((cw,i)=>{line(cx,y,cx,y+h,{strokeWidth:2});
    if(i<widths.length){[cols,...rows].forEach((r,j)=>text(r[i],cx+cw/2,y+j*74+50,36)); cx+=cw;}});
}
table(90,120,['visit_date','channel','visits'],[260,210,160],[['2025-12-12','partner','141']],'fct_visits');
table(1130,120,['booking_id','created_at','channel'],[240,260,240],[['27153','2025-12-12','partner'],['27155','2025-12-12','partner']],'fct_bookings');
text('2 of the 10 paid bookings that day',1500,400,36,'middle',GREY);
text('join on day and channel',750,330,40);
arrow([[405,280],[430,400],[560,520]],{strokeWidth:3});
arrow([[1480,430],[1420,500],[1320,540]],{strokeWidth:3});
highlight(1270,618,140,142);
table(520,540,['visit_date','channel','booking_id','visits'],[260,210,270,160],[['2025-12-12','partner','27153','141'],['2025-12-12','partner','27155','141']],'joined rows');
text('sum(visits) =',1010,885,44,'end');
text('282',1100,885,56);
line(1040,880,1165,855,{strokeWidth:5});
line(1040,855,1165,885,{strokeWidth:5});
text('right answer: 141',1210,885,44,'start',BLUE);
text('with all 10 bookings the sum is 1410',1000,975,40,'middle',GREY);
signature();
