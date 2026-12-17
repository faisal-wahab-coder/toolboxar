from helpers import field, select, fields, buttons, btn, RESULT

TOOLS = []

# ---------------------------------------------------------------- Percentage
TOOLS.append(dict(
slug="percentage-calculator", cat="everyday", icon="％", name="Percentage Calculator",
short="X% of Y, percentage change, and what percent one number is of another.",
keywords=["percent", "percent change", "percent off", "discount"],
title="Percentage Calculator — % of a Number, % Change & More | Toolboxar",
meta="Free percentage calculator: find X% of Y, what percent X is of Y, percentage increase or decrease, and the price after a discount. Instant results with formulas.",
h1="Percentage Calculator",
sub="Four calculators in one — results update as you type.",
related=["tip-calculator", "salary-to-hourly-calculator", "sales-tax-calculator", "grade-calculator", "gpa-calculator", "compound-interest-calculator", "currency-converter"],
ui="""
<h3 style="margin-top:0">What is X% of Y?</h3>
<div class="row">What is <input id="a1" type="number" value="15" style="width:110px"> % of <input id="b1" type="number" value="200" style="width:140px"> = <b id="r1" class="pill"></b></div>
<h3>X is what percent of Y?</h3>
<div class="row"><input id="a2" type="number" value="30" style="width:110px"> is what % of <input id="b2" type="number" value="120" style="width:140px"> = <b id="r2" class="pill"></b></div>
<h3>Percentage change from X to Y</h3>
<div class="row">From <input id="a3" type="number" value="80" style="width:110px"> to <input id="b3" type="number" value="100" style="width:140px"> = <b id="r3" class="pill"></b></div>
<h3>Price after discount</h3>
<div class="row"><input id="a4" type="number" value="25" style="width:110px"> % off <input id="b4" type="number" value="59.99" style="width:140px"> = <b id="r4" class="pill"></b></div>
""",
js="""
function f(n){return isFinite(n)?(+n.toFixed(6)).toLocaleString('en-US',{maximumFractionDigits:4}):'—'}
function calc(){var g=function(i){return parseFloat(TBX.$(i).value)};
 TBX.$('r1').textContent=f(g('a1')/100*g('b1'));
 TBX.$('r2').textContent=f(g('a2')/g('b2')*100)+'%';
 var c=(g('b3')-g('a3'))/Math.abs(g('a3'))*100;TBX.$('r3').textContent=(c>0?'+':'')+f(c)+'% '+(c>0?'increase':c<0?'decrease':'');
 var save=g('a4')/100*g('b4');TBX.$('r4').textContent=f(g('b4')-save)+' (save '+f(save)+')';}
document.querySelectorAll('#tool input').forEach(function(i){i.addEventListener('input',calc)});calc();
""",
content="""
<h2>How to calculate percentages</h2>
<p>A percentage is a number expressed as a fraction of 100. “Per cent” literally means “per hundred”. Every percentage question boils down to one of a few simple formulas, which this calculator handles instantly.</p>
<h3>1. Finding X% of a number</h3>
<span class="formula">Result = (X ÷ 100) × Y</span>
<p>Example: 15% of 200 = 0.15 × 200 = <b>30</b>. This is how you work out tips, sales tax and commissions.</p>
<h3>2. What percent is X of Y?</h3>
<span class="formula">Percent = (X ÷ Y) × 100</span>
<p>Example: 30 out of 120 = 30 ÷ 120 × 100 = <b>25%</b>. Use this for test scores, completion rates and market share.</p>
<h3>3. Percentage increase or decrease</h3>
<span class="formula">Change = (new − old) ÷ |old| × 100</span>
<p>Example: a price rising from 80 to 100 is (100 − 80) ÷ 80 × 100 = <b>25% increase</b>. A fall from 100 to 80 is a <b>20% decrease</b> — note that percentage changes are not symmetrical, because the starting value is different.</p>
<h3>4. Price after a discount</h3>
<span class="formula">Sale price = price × (1 − discount ÷ 100)</span>
<p>Example: 25% off $59.99 = 59.99 × 0.75 = <b>$44.99</b>, saving $15.00.</p>
<h2>Percentage vs percentage points</h2>
<p>If an interest rate goes from 4% to 5%, it rose by <b>1 percentage point</b> but by <b>25 percent</b> (because 1 is 25% of 4). News reports often mix these up, so it's worth knowing the difference.</p>
<h2>Quick mental math tricks</h2>
<ul><li>10% of any number: move the decimal one place left (10% of 85 = 8.5).</li><li>5% is half of 10%; 20% is double 10%.</li><li>X% of Y equals Y% of X — so 8% of 50 is the same as 50% of 8 = 4.</li></ul>
""",
faq=[
("How do I calculate a percentage of a total?", "Divide the part by the total and multiply by 100. For example, 45 out of 60 is 45 ÷ 60 × 100 = 75%."),
("How do I add a percentage to a number?", "Multiply by 1 plus the percentage as a decimal. Adding 8% tax to $50 is 50 × 1.08 = $54."),
("How do I reverse a percentage?", "Divide by 1 plus the percentage. If $54 includes 8% tax, the pre-tax price is 54 ÷ 1.08 = $50."),
]))

# ---------------------------------------------------------------- Age
TOOLS.append(dict(
slug="age-calculator", cat="everyday", icon="🎂", name="Age Calculator",
short="Exact age in years, months and days, plus your next birthday.",
keywords=["birthday", "how old am i", "date of birth"],
title="Age Calculator: How Old Am I in Years, Months & Days",
meta="Calculate your exact age in years, months, weeks, days and hours from your date of birth, and find how many days until your next birthday.",
h1="Age Calculator",
sub="Find your exact age — or anyone's age on any date.",
related=["date-difference-calculator", "time-card-calculator", "percentage-calculator", "gpa-calculator"],
ui=fields(field("dob", "Date of birth", "1995-06-15", type="date"), field("asof", "Age on this date", "", type="date", hint="Leave as today, or pick any date.")) + buttons(btn("go", "Calculate age")) + RESULT,
js="""
var t=new Date();TBX.$('asof').value=t.toISOString().slice(0,10);
function calc(){
 var b=new Date(TBX.$('dob').value+'T00:00'),a=new Date(TBX.$('asof').value+'T00:00');
 if(isNaN(b)||isNaN(a)||a<b){TBX.$('out').innerHTML='<span class="err">Enter a birth date before the comparison date.</span>';return}
 var y=a.getFullYear()-b.getFullYear(),m=a.getMonth()-b.getMonth(),d=a.getDate()-b.getDate();
 if(d<0){m--;d+=new Date(a.getFullYear(),a.getMonth(),0).getDate()}if(m<0){y--;m+=12}
 var days=Math.round((a-b)/864e5);
 var nb=new Date(a.getFullYear(),b.getMonth(),b.getDate());if(nb<a)nb.setFullYear(nb.getFullYear()+1);
 var until=Math.round((nb-a)/864e5);
 var wd=b.toLocaleDateString('en-US',{weekday:'long'});
 TBX.$('out').innerHTML='<div>Age</div><div class="big">'+y+' years, '+m+' months, '+d+' days</div><div class="stats"><div class="stat"><b>'+TBX.fmt(y*12+m,0)+'</b><span>Total months</span></div><div class="stat"><b>'+TBX.fmt(Math.floor(days/7),0)+'</b><span>Total weeks</span></div><div class="stat"><b>'+TBX.fmt(days,0)+'</b><span>Total days</span></div><div class="stat"><b>'+TBX.fmt(days*24,0)+'</b><span>Total hours</span></div><div class="stat"><b>'+(until===0?'Today! 🎉':until+' days')+'</b><span>Until next birthday</span></div><div class="stat"><b>'+wd+'</b><span>Day you were born</span></div></div>';
}
TBX.$('go').onclick=calc;calc();
""",
content="""
<h2>How the age calculator works</h2>
<p>Enter a date of birth and the date you want to measure age on (today by default). The calculator counts complete years first, then complete months, then the remaining days — the same way people normally state their age. It also shows the total number of months, weeks, days and hours you've been alive, the weekday you were born on and a countdown to your next birthday.</p>
<h2>Calculating age by hand</h2>
<ol>
<li>Subtract the birth year from the current year.</li>
<li>If this year's birthday hasn't happened yet, subtract 1.</li>
<li>For months and days, count forward from the last birthday to today. If the day of the month is smaller than the birth day, borrow the number of days in the previous month.</li>
</ol>
<p><b>Example:</b> someone born on June 15, 1995 is, on December 9, 2026, <b>31 years, 5 months and 24 days</b> old.</p>
<h2>Leap-year birthdays</h2>
<p>People born on February 29 legally turn a year older on February 28 or March 1 in non-leap years, depending on the country. This calculator treats March 1 as the birthday in non-leap years.</p>
<h2>Common uses</h2>
<ul><li>Checking age eligibility for school enrollment, sports leagues, licenses or retirement benefits.</li><li>Working out “chronological age” for developmental and educational assessments.</li><li>Finding someone's age on a past or future date — set the second date to any day.</li></ul>
""",
faq=[
("How do I calculate my age on a specific date?", "Change the “Age on this date” field to any past or future date."),
("Why might my age in days differ from another calculator?", "Some tools count the birth day itself or use time zones. We count full days between the two dates."),
("Is my birth date stored?", "No. The calculation runs in your browser and nothing is sent anywhere."),
]))

# ---------------------------------------------------------------- Date difference
TOOLS.append(dict(
slug="date-difference-calculator", cat="everyday", icon="📆", name="Days Between Dates Calculator",
short="Count days, weeks and business days between two dates.",
keywords=["days between dates", "business days", "date duration", "how many days until"],
title="Days Between Dates Calculator — Including Business Days | Toolboxar",
meta="Count the number of days, weeks, months and business days between two dates. Option to include the end date and exclude weekends. Also add or subtract days from a date.",
h1="Days Between Dates Calculator",
sub="Count calendar days and business days between any two dates — or add days to a date.",
related=["age-calculator", "time-card-calculator", "percentage-calculator", "salary-to-hourly-calculator"],
ui=fields(field("d1", "Start date", "", type="date"), field("d2", "End date", "", type="date"),
          select("inc", "Include end date?", [("0", "No"), ("1", "Yes (count both days)")], "0")) + buttons(btn("go", "Count days")) + RESULT +
"""<h3 style="margin-top:28px">Add or subtract days</h3>""" + fields(field("d3", "Start date", "", type="date"), field("n", "Days to add (use − to subtract)", "30"), select("bd", "Count", [("cal", "Calendar days"), ("biz", "Business days (Mon–Fri)")], "cal")) + buttons(btn("go2", "Calculate date")) + '<div class="result" id="out2"></div>',
js="""
var today=new Date(),iso=function(d){return d.toISOString().slice(0,10)};
TBX.$('d1').value=iso(today);var e=new Date(today.getFullYear(),11,31);TBX.$('d2').value=iso(e);TBX.$('d3').value=iso(today);
function P(v){return new Date(v+'T12:00')}
function calc(){
 var a=P(TBX.$('d1').value),b=P(TBX.$('d2').value);if(isNaN(a)||isNaN(b))return;
 var sign=b<a?-1:1;if(sign<0){var t=a;a=b;b=t}
 var days=Math.round((b-a)/864e5)+(+TBX.$('inc').value),biz=0,c=new Date(a);
 for(var i=0;i<days;i++){var w=c.getDay();if(w!==0&&w!==6)biz++;c.setDate(c.getDate()+1)}
 TBX.$('out').innerHTML='<div class="big">'+TBX.fmt(days,0)+' days</div><div class="stats"><div class="stat"><b>'+Math.floor(days/7)+' weeks, '+days%7+' days</b><span>Weeks</span></div><div class="stat"><b>'+TBX.fmt(biz,0)+'</b><span>Business days (Mon–Fri)</span></div><div class="stat"><b>'+TBX.fmt(days-biz,0)+'</b><span>Weekend days</span></div><div class="stat"><b>'+(days/30.4375).toFixed(1)+'</b><span>Months (approx.)</span></div><div class="stat"><b>'+TBX.fmt(days*24,0)+'</b><span>Hours</span></div></div>';
}
function calc2(){var d=P(TBX.$('d3').value),n=Math.round(TBX.num('n'));if(isNaN(d))return;
 if(TBX.$('bd').value==='cal'){d.setDate(d.getDate()+n)}else{var s=n<0?-1:1,k=Math.abs(n);while(k>0){d.setDate(d.getDate()+s);var w=d.getDay();if(w!==0&&w!==6)k--}}
 TBX.$('out2').innerHTML='<div class="big">'+d.toLocaleDateString('en-US',{weekday:'long',year:'numeric',month:'long',day:'numeric'})+'</div>'}
TBX.$('go').onclick=calc;TBX.$('go2').onclick=calc2;calc();calc2();
""",
content="""
<h2>How to count the days between two dates</h2>
<p>Pick a start date and an end date and the calculator returns the number of calendar days between them, plus the equivalent in weeks, months and hours. By default the count excludes the end date — the same way you'd count nights in a hotel stay. Choose “Include end date” if you want both the first and last day counted, which is common for event durations and leave requests.</p>
<h2>Business days</h2>
<p>The business-day count includes only Monday to Friday. It's useful for shipping estimates, payment terms (such as “net 30 business days”), notice periods and project schedules. Public holidays vary by country and are not removed automatically, so subtract any that fall in your range.</p>
<h2>Adding or subtracting days</h2>
<p>Use the second calculator to find the date a certain number of days from a starting date — for example, a deadline 90 days from today, or the date 30 business days ago. Enter a negative number to go backwards.</p>
<h2>Examples</h2>
<ul><li>January 1 to December 31 of a non-leap year is <b>364 days</b> (365 if you include the end date).</li><li>90 calendar days from March 1 is May 30.</li><li>A four-week period contains 20 business days.</li></ul>
""",
faq=[
("Does the calculator handle leap years?", "Yes. It uses real calendar dates, so February 29 is counted correctly in leap years."),
("Why is my count one day off?", "Check the “Include end date” option. Counting both the start and end date adds one day."),
("Are holidays excluded from business days?", "No — only weekends are excluded, because public holidays differ by country and region."),
]))

# ---------------------------------------------------------------- Time card
TOOLS.append(dict(
slug="time-card-calculator", cat="everyday", icon="🕘", name="Time Card Calculator",
short="Add up weekly work hours with breaks and calculate pay.",
keywords=["hours calculator", "timesheet", "work hours", "time sheet"],
title="Time Card Calculator — Weekly Hours & Pay with Breaks | Toolboxar",
meta="Free time card calculator: enter clock-in and clock-out times for each day, subtract breaks, and get total weekly hours, overtime and gross pay.",
h1="Time Card Calculator",
sub="Enter start and end times for each day to total your hours, overtime and pay.",
related=["paycheck-calculator", "salary-to-hourly-calculator", "date-difference-calculator", "percentage-calculator", "age-calculator"],
ui="""<div class="scroll" style="max-height:none"><table class="tbl" id="tc"><thead><tr><th>Day</th><th>Start</th><th>End</th><th>Break (min)</th><th>Hours</th></tr></thead><tbody></tbody></table></div>""" +
fields(field("rate", "Hourly rate ($)", "20"), field("ot", "Overtime after (hours/week)", "40"), field("otm", "Overtime multiplier", "1.5")) + RESULT,
js="""
var days=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],tb=document.querySelector('#tc tbody');
days.forEach(function(d,i){var we=i>4;tb.insertAdjacentHTML('beforeend','<tr><td>'+d+'</td><td><input type="time" value="'+(we?'':'09:00')+'"></td><td><input type="time" value="'+(we?'':'17:30')+'"></td><td><input type="number" value="'+(we?0:30)+'" style="width:80px"></td><td class="h">0</td></tr>')});
function mins(v){if(!v)return null;var p=v.split(':');return +p[0]*60+ +p[1]}
function calc(){var tot=0;tb.querySelectorAll('tr').forEach(function(r){var i=r.querySelectorAll('input'),s=mins(i[0].value),e=mins(i[1].value),h=0;
 if(s!==null&&e!==null){if(e<s)e+=1440;h=Math.max(0,(e-s-(+i[2].value||0))/60)}r.querySelector('.h').textContent=h.toFixed(2);tot+=h});
 var rate=TBX.num('rate'),otl=TBX.num('ot'),reg=Math.min(tot,otl),ot=Math.max(0,tot-otl),pay=reg*rate+ot*rate*TBX.num('otm');
 var hh=Math.floor(tot),mm=Math.round((tot-hh)*60);
 TBX.$('out').innerHTML='<div>Total hours this week</div><div class="big">'+tot.toFixed(2)+' h <span style="font-size:1rem">('+hh+'h '+mm+'m)</span></div><div class="stats"><div class="stat"><b>'+reg.toFixed(2)+'</b><span>Regular hours</span></div><div class="stat"><b>'+ot.toFixed(2)+'</b><span>Overtime hours</span></div><div class="stat"><b>'+TBX.money(pay)+'</b><span>Gross pay</span></div></div>'}
document.getElementById('tool').addEventListener('input',calc);calc();
""",
content="""
<h2>How to use the time card calculator</h2>
<ol><li>Enter your clock-in and clock-out time for each day you worked. Leave days you didn't work blank.</li><li>Enter unpaid break time in minutes (for example, a 30-minute lunch).</li><li>Add your hourly rate and overtime rules to see gross pay.</li></ol>
<p>Hours update instantly. Shifts that cross midnight (for example 10:00 PM to 6:00 AM) are handled automatically.</p>
<h2>Converting minutes to decimal hours</h2>
<p>Payroll systems usually record time as decimal hours. Divide minutes by 60: 15 minutes = 0.25 h, 30 minutes = 0.5 h, 45 minutes = 0.75 h. So 7 hours 45 minutes is 7.75 hours.</p>
<h2>Overtime rules</h2>
<p>Under the US Fair Labor Standards Act, non-exempt employees must be paid at least 1.5 times their regular rate for hours worked over 40 in a workweek. Some states, such as California, also require daily overtime after 8 hours. Adjust the threshold and multiplier fields to match your situation.</p>
<h2>Example</h2>
<p>Working 9:00 AM to 5:30 PM with a 30-minute lunch, Monday to Friday, totals 8 hours a day and <b>40 hours</b> a week. At $20/hour that's $800 gross pay with no overtime.</p>
""",
faq=[
("Can I use this for overnight shifts?", "Yes. If the end time is earlier than the start time, the calculator assumes the shift ended the next day."),
("Are breaks paid?", "Short rest breaks are often paid, while meal breaks of 30 minutes or more are usually unpaid. Enter only unpaid break minutes."),
("Is gross pay my take-home pay?", "No. Gross pay is before taxes and deductions."),
]))

# ---------------------------------------------------------------- GPA
TOOLS.append(dict(
slug="gpa-calculator", cat="everyday", icon="🎓", name="GPA Calculator",
short="Calculate semester and cumulative GPA on a 4.0 scale.",
keywords=["grade point average", "college gpa", "high school gpa", "cumulative gpa"],
title="GPA Calculator — Semester & Cumulative GPA (4.0 Scale) | Toolboxar",
meta="Free GPA calculator for high school and college. Enter letter grades and credit hours to get your semester GPA, then combine with past credits for a cumulative GPA.",
h1="GPA Calculator",
sub="Enter your classes, grades and credits to calculate your GPA on a 4.0 scale.",
related=["grade-calculator", "percentage-calculator", "age-calculator", "date-difference-calculator"],
ui="""<div id="rows"></div><div class="btns"><button class="btn ghost" id="add" type="button">+ Add class</button></div>""" +
fields(field("pg", "Current cumulative GPA (optional)", ""), field("pc", "Credits already completed (optional)", "")) + RESULT,
js="""
var G={'A+':4,'A':4,'A-':3.7,'B+':3.3,'B':3,'B-':2.7,'C+':2.3,'C':2,'C-':1.7,'D+':1.3,'D':1,'D-':0.7,'F':0};
var opts=Object.keys(G).map(function(k){return '<option>'+k+'</option>'}).join('');
function row(n,g,c){TBX.$('rows').insertAdjacentHTML('beforeend','<div class="fields gr" style="margin-bottom:8px"><div class="field"><label>Class</label><input type="text" value="'+n+'"></div><div class="field"><label>Grade</label><select>'+opts.replace('<option>'+g+'<','<option selected>'+g+'<')+'</select></div><div class="field"><label>Credits</label><input type="number" value="'+c+'"></div></div>')}
[['English','A',3],['Calculus','B+',4],['Biology','A-',4],['History','B',3]].forEach(function(r){row(r[0],r[1],r[2])});
TBX.$('add').onclick=function(){row('Class','A',3);calc()};
function calc(){var pts=0,cr=0;document.querySelectorAll('.gr').forEach(function(r){var c=+r.querySelectorAll('input')[1].value||0;pts+=G[r.querySelector('select').value]*c;cr+=c});
 var g=cr?pts/cr:0,pg=parseFloat(TBX.$('pg').value),pc=parseFloat(TBX.$('pc').value),cum='';
 if(pg>=0&&pc>0){cum='<div class="stat"><b>'+((pg*pc+pts)/(pc+cr)).toFixed(2)+'</b><span>New cumulative GPA</span></div>'}
 TBX.$('out').innerHTML='<div>Semester GPA</div><div class="big">'+g.toFixed(2)+'</div><div class="stats"><div class="stat"><b>'+cr+'</b><span>Credits</span></div><div class="stat"><b>'+pts.toFixed(1)+'</b><span>Quality points</span></div>'+cum+'</div>'}
TBX.$('tool').addEventListener('input',calc);TBX.$('tool').addEventListener('change',calc);calc();
""",
content="""
<h2>How GPA is calculated</h2>
<p>Grade point average converts letter grades into points, weights each class by its credit hours, and averages the result. On the standard US 4.0 scale an A is 4 points, a B is 3, a C is 2, a D is 1 and an F is 0, with plus and minus grades adjusting by about 0.3.</p>
<span class="formula">GPA = Σ(grade points × credits) ÷ Σ credits</span>
<h2>Example</h2>
<p>English (A, 3 credits) = 12 points; Calculus (B+, 4 credits) = 13.2; Biology (A−, 4 credits) = 14.8; History (B, 3 credits) = 9. Total = 49 quality points over 14 credits, so the GPA is 49 ÷ 14 = <b>3.50</b>.</p>
<h2>Cumulative GPA</h2>
<p>To combine this semester with past semesters, enter your current cumulative GPA and the credits you've already completed. The calculator multiplies them to recover your past quality points, adds this semester's points and divides by the new total credits.</p>
<h2>Grade scale used</h2>
<p>A+/A = 4.0, A− = 3.7, B+ = 3.3, B = 3.0, B− = 2.7, C+ = 2.3, C = 2.0, C− = 1.7, D+ = 1.3, D = 1.0, D− = 0.7, F = 0. Some schools give A+ a 4.3 or use weighted scales for honors and AP classes (often adding 0.5 or 1.0). Check your school's policy.</p>
<h2>Tips to raise your GPA</h2>
<ul><li>High-credit classes have the biggest effect — focus extra effort there.</li><li>Early semesters matter most while total credits are small.</li><li>Use our <a href="/grade-calculator/">final grade calculator</a> to see what you need on an exam.</li></ul>
""",
faq=[
("What is a good GPA?", "A 3.0 is often considered solid, 3.5+ is strong, and many competitive programs look for 3.7 or higher."),
("Is this weighted or unweighted?", "Unweighted (4.0 scale). For weighted GPA, add your school's honors/AP bonus to those classes."),
("How do pass/fail classes affect GPA?", "Usually they earn credits but no grade points, so leave them out of the calculation."),
]))

# ---------------------------------------------------------------- Final grade
TOOLS.append(dict(
slug="grade-calculator", cat="everyday", icon="📝", name="Final Grade Calculator",
short="What score do you need on the final exam to get the grade you want?",
keywords=["final exam", "grade needed", "weighted grade", "test score"],
title="Final Grade Calculator — What Do I Need on My Final? | Toolboxar",
meta="Find the score you need on your final exam to reach your target course grade, based on your current grade and the final's weight. Plus a weighted grade calculator.",
h1="Final Grade Calculator",
sub="Find out exactly what you need on the final exam to get the grade you want.",
related=["gpa-calculator", "percentage-calculator", "date-difference-calculator", "age-calculator"],
ui=fields(field("cur", "Current grade (%)", "84"), field("want", "Grade you want (%)", "90"), field("w", "Final exam weight (%)", "25")) + RESULT,
js="""
function calc(){var c=TBX.num('cur'),t=TBX.num('want'),w=TBX.num('w')/100;
 if(w<=0||w>=1){TBX.$('out').innerHTML='<span class="err">Final weight must be between 0 and 100%.</span>';return}
 var need=(t-c*(1-w))/w,msg=need>100?'That\\'s above 100% — not reachable without extra credit.':need<=0?'You\\'ve already secured this grade even with a 0 on the final.':'You can do it!';
 var rows='';[90,80,70,60].forEach(function(g){var n=(g-c*(1-w))/w;rows+='<div class="stat"><b>'+(n<=0?'0%':n.toFixed(1)+'%')+'</b><span>Needed for '+g+'%</span></div>'});
 TBX.$('out').innerHTML='<div>You need on the final</div><div class="big">'+need.toFixed(1)+'%</div><div>'+msg+'</div><div class="stats">'+rows+'</div>'}
TBX.$('tool').addEventListener('input',calc);calc();
""",
content="""
<h2>How to calculate the final exam score you need</h2>
<p>Your final course grade is a weighted average of your current grade and your final exam score:</p>
<span class="formula">Final grade = current × (1 − w) + exam × w</span>
<p>Rearranging gives the exam score you need:</p>
<span class="formula">Needed exam score = (target − current × (1 − w)) ÷ w</span>
<p>where <b>w</b> is the final exam's weight as a decimal (25% = 0.25).</p>
<h2>Example</h2>
<p>You have an 84% in the class, you want a 90%, and the final is worth 25% of your grade. You need (90 − 84 × 0.75) ÷ 0.25 = (90 − 63) ÷ 0.25 = <b>108%</b> — unfortunately not possible without extra credit. For an 85% you'd need 88%, which is achievable.</p>
<h2>Making the most of the result</h2>
<ul><li>The table shows the score needed for several common grade cutoffs at once, so you can set a realistic goal.</li><li>If you need more than 100%, ask your instructor about extra credit or whether grades are curved.</li><li>Check your syllabus for the exact weight of the final and whether it can replace a low test score.</li></ul>
""",
faq=[
("What if my class uses points instead of percentages?", "Convert your current points to a percentage of points possible so far, and the final's points to a percentage of the course total."),
("Does this work for any assignment, not just finals?", "Yes — use it for any remaining assignment with a known weight."),
]))

# ---------------------------------------------------------------- Tip & bill split
TOOLS.append(dict(
slug="tip-calculator", cat="everyday", icon="🍽️", name="Tip Calculator",
short="Work out the tip, the total and each person's share when you split the bill.",
keywords=["tip", "gratuity", "split the bill", "bill splitter", "restaurant tip", "how much to tip"],
title="Tip Calculator: Work Out the Tip and Split the Bill",
meta="Work out a tip at any percentage, tip on the amount before tax, and split the bill between friends. Round each share up and see the real tip percentage.",
h1="Tip Calculator & Bill Splitter",
sub="Tip, total and each person's share, with optional rounding.",
related=["percentage-calculator", "sales-tax-calculator", "currency-converter", "paycheck-calculator", "salary-to-hourly-calculator"],
ui=fields(
    field("bill", "Bill total ($)", "86.40"),
    field("tp", "Tip (%)", "18", hint="15% to 20% is usual for table service in the US."),
    field("tax", "Tax included in the bill ($)", "0", hint="To tip on the amount before tax, enter the tax here. Otherwise leave 0."),
    field("ppl", "Number of people", "3", step="1", attrs='min="1"'),
    select("rnd", "Rounding", [("none", "No rounding"), ("share", "Round each share up to the next dollar"), ("total", "Round the total up to the next dollar")], "none"),
) + buttons(btn("go", "Calculate")) + RESULT,
js="""
function c2(x){return Math.ceil(x*100-1e-9)/100}
function r2(x){return Math.round(x*100)/100}
function calc(){
 var bill=TBX.num('bill'),p=TBX.num('tp'),tax=TBX.num('tax'),n=Math.max(1,Math.floor(TBX.num('ppl'))||1),rnd=TBX.$('rnd').value;
 if(!bill||bill<0){TBX.$('out').innerHTML='<span class="err">Enter the bill total.</span>';return}
 if(tax<0||tax>=bill){TBX.$('out').innerHTML='<span class="err">The tax must be less than the bill.</span>';return}
 var base=bill-tax,tip=r2(base*p/100),total=r2(bill+tip),share;
 if(rnd==='share'){share=Math.ceil(total/n-1e-9);total=share*n;tip=r2(total-bill)}
 else if(rnd==='total'){total=Math.ceil(total-1e-9);tip=r2(total-bill);share=c2(total/n)}
 else{share=c2(total/n)}
 var extra=r2(share*n-total);
 var o='<div>'+(n>1?'Each person pays':'Total to pay')+'</div><div class="big">'+TBX.money(share)+'</div>'+
 '<div class="stats"><div class="stat"><b>'+TBX.money(tip)+'</b><span>Tip'+(rnd!=='none'?' after rounding':'')+'</span></div>'+
 '<div class="stat"><b>'+TBX.money(total)+'</b><span>Total with tip</span></div>'+
 '<div class="stat"><b>'+TBX.fmt(tip/base*100,1)+'%</b><span>Tip as % of '+(tax>0?'pre-tax amount':'bill')+'</span></div>'+
 (n>1?'<div class="stat"><b>'+TBX.money(c2(tip/n))+'</b><span>Tip per person</span></div>':'')+'</div>';
 if(extra>0)o+='<div class="note">'+n+' × '+TBX.money(share)+' = '+TBX.money(r2(share*n))+': the extra '+TBX.money(extra)+' covers rounding to the cent.</div>';
 var rows=[15,18,20,22,25].map(function(q){var t=r2(base*q/100),tt=r2(bill+t);return '<tr><td>'+q+'%</td><td>'+TBX.money(t)+'</td><td>'+TBX.money(tt)+'</td>'+(n>1?'<td>'+TBX.money(c2(tt/n))+'</td>':'')+'</tr>'}).join('');
 o+='<table class="tbl"><thead><tr><th>Tip</th><th>Tip amount</th><th>Total</th>'+(n>1?'<th>Per person</th>':'')+'</tr></thead><tbody>'+rows+'</tbody></table>';
 TBX.$('out').innerHTML=o;
}
['bill','tp','tax','ppl'].forEach(function(id){TBX.$(id).addEventListener('input',calc)});
TBX.$('rnd').addEventListener('change',calc);TBX.$('go').onclick=calc;calc();
""",
content="""
<h2>How to use the tip calculator</h2>
<p>Enter the bill total, the tip percentage you want to leave and how many people are paying. The calculator shows the tip, the new total and what each person owes, along with a quick table of the usual tip percentages so you can compare.</p>
<ul>
<li><b>Tip on the amount before tax.</b> Many people prefer to tip on the food and drink only, not on the sales tax. Enter the tax shown on the receipt in the tax box and the tip is worked out on the bill minus the tax.</li>
<li><b>Splitting the bill.</b> Set the number of people. Shares are rounded up to the cent so the group never comes up short.</li>
<li><b>Rounding.</b> Choose "round each share up" so everyone pays a whole number of dollars, or "round the total up" for one payer. The calculator shows the tip after rounding and what percentage it really is.</li>
</ul>

<h2>How the tip is calculated</h2>
<span class="formula">Tip = (bill − tax) × tip % ÷ 100</span>
<span class="formula">Total = bill + tip</span>
<span class="formula">Each share = total ÷ number of people (rounded up to the cent)</span>
<p>If you don't enter any tax, the tip is simply the bill × the tip percentage.</p>

<h2>Worked example</h2>
<p>Three friends have dinner and the bill comes to <b>$86.40</b>. They want to leave 18%.</p>
<ul>
<li>Tip: $86.40 × 18% = $15.552, which rounds to <b>$15.55</b>.</li>
<li>Total: $86.40 + $15.55 = <b>$101.95</b>.</li>
<li>Each share: $101.95 ÷ 3 = $33.983…, rounded up to <b>$33.99</b>. Three shares make $101.97, so the extra 2 cents simply go on the tip.</li>
</ul>
<p>With "round each share up to the next dollar", each friend pays <b>$34.00</b>. The total becomes $102.00 and the tip $15.60, which is 18.1% of the bill.</p>
<p>If the $86.40 included $6.40 of sales tax and they tip 18% on the $80.00 before tax, the tip is $14.40 and the total $100.80, or $33.60 each.</p>

<h2>How much to tip</h2>
<p>Customs differ a lot from country to country, so treat these as a starting point:</p>
<ul>
<li><b>United States, sit-down restaurants:</b> 15% to 20% of the bill is the usual range, with more for great service or large groups. Servers are often paid a lower base wage and depend on tips.</li>
<li><b>Bars, delivery, taxis and rideshares, hair salons:</b> tips are common in the US too, often a smaller percentage or a dollar or two per drink.</li>
<li><b>Service charge on the bill:</b> some restaurants, and many in other countries, add a service charge automatically, especially for groups. Check the receipt before you tip so you don't tip twice.</li>
<li><b>Abroad:</b> in many countries, a tip is smaller, optional or rounded up from the bill. Look up local custom before you travel, and use the <a href="/currency-converter/">currency converter</a> to see what the bill means in your own money.</li>
</ul>

<h2>Quick mental tricks</h2>
<ul>
<li><b>10%:</b> move the decimal point one place left. On $86.40 that's $8.64.</li>
<li><b>20%:</b> double the 10% figure: $17.28.</li>
<li><b>15%:</b> 10% plus half of it: $8.64 + $4.32 = $12.96.</li>
<li><b>18%:</b> 20% minus 2%: $17.28 − $1.73 = $15.55.</li>
</ul>
<p>For any other percentage question, such as discounts or price changes, use the <a href="/percentage-calculator/">percentage calculator</a>. To check the tax on a receipt, use the <a href="/sales-tax-calculator/">sales tax calculator</a>.</p>

<h2>Tips for tricky bills</h2>
<ul>
<li><b>Coupons and discounts:</b> many people tip on the price before the discount, since the server did the same work. Enter the undiscounted amount as the bill to see that tip.</li>
<li><b>Large groups:</b> check whether an automatic gratuity was added. If it was, you can leave the tip at 0% and just split the total.</li>
<li><b>Paying by card:</b> write the tip and the new total clearly on the slip, using the figures above, so the amount charged matches.</li>
</ul>

<h2>Limitations</h2>
<p>The calculator splits the bill evenly. If people ordered very different amounts, work out each person's items first and use the tip percentage on each subtotal. Amounts are rounded to the cent the way most card terminals do it, and the calculator doesn't add card fees or a separate service charge.</p>
""",
faq=[
("How much is an 18% tip on $86.40?", "$15.55. The total is $101.95, which is $33.99 each for three people (the extra 2 cents covers rounding)."),
("Should I tip on the amount before or after tax?", "Either is common. Tipping on the pre-tax amount is a little cheaper and is often considered correct, since tax isn't part of the service. Enter the tax from the receipt to tip on the pre-tax amount."),
("How do I split a bill with a tip?", "Add the tip to the bill, then divide the total by the number of people. Round each share up to the cent, or to the next dollar if you want even payments, so the group doesn't come up short."),
("What if a service charge is already on the bill?", "A service charge usually replaces a tip, though some people add a little extra for great service. Check the receipt so you don't tip twice."),
]))
