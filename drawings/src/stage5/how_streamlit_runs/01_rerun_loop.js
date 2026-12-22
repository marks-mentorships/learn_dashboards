// size: 2000x1100
// Reader gets: every widget change runs the whole script again, with the new value.
// 1: the script
text('1. the script runs, top to bottom',500,80,46);
frame(80,110,840,380,'editor','app.py');
lines(['st.title("Paid bookings")','city = st.selectbox("City", ...)','result = query(..., [city, city])','st.metric("Paid bookings", ...)'],120,250,38,62);
// 2: the page
text('2. the page appears',1500,80,46);
frame(1140,110,720,380,'browser','localhost:8501');
text('Paid bookings',1180,260,44,'start');
text('City',1180,340,38,'start'); rect(1290,300,400,60); text('All cities',1315,343,38,'start');
text('2,779',1180,450,64,'start');
arrow([[935,290],[1030,270],[1125,290]]);
// 3: the reader picks
text('3. the reader picks a city',1500,640,46);
highlight(1310,710,380,80);
rect(1290,690,420,120); text('Hanoi',1500,767,56);
arrow([[1620,505],[1660,575],[1630,615]]);
// 4: again
text('4. the script runs again from line 1',500,700,46);
text('city is now "Hanoi"',500,790,44);
arrow([[1270,750],[1050,790],[850,775]],{stroke:BLUE,strokeWidth:4});
arrow([[190,740],[60,620],[140,505]]);
signature();
