from helpers import field, select, fields, buttons, btn, RESULT

TOOLS = []

# ---------------------------------------------------------------- Percentage
TOOLS.append(dict(
slug="percentage-calculator", cat="everyday", icon="％", name="Percentage Calculator",
short="X% of Y, percentage change, and what percent one number is of another.",
keywords=["percent", "percent change", "percent off", "discount"],
title="Percentage Calculator — % of a Number, % Change & More | Toolboxar",
meta="Free percentage calculator: find X% of Y, what percent X is of Y, percentage increase or decrease, and the price after a discount, with formulas shown.",
h1="Percentage Calculator",
sub="Four calculators in one — results update as you type.",
related=["tip-calculator", "fraction-calculator", "weighted-average-calculator", "sales-tax-calculator", "grade-calculator", "gpa-calculator", "salary-to-hourly-calculator", "currency-converter"],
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
related=["date-difference-calculator", "week-number-calculator", "time-card-calculator", "percentage-calculator", "gpa-calculator"],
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
meta="Count the days, weeks, months and business days between two dates, with options to include the end date or skip weekends. Add or subtract days too.",
h1="Days Between Dates Calculator",
sub="Count calendar days and business days between any two dates — or add days to a date.",
related=["age-calculator", "week-number-calculator", "due-date-calculator", "time-card-calculator", "percentage-calculator", "salary-to-hourly-calculator"],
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
related=["paycheck-calculator", "salary-to-hourly-calculator", "date-difference-calculator", "week-number-calculator", "percentage-calculator", "age-calculator"],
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
meta="Free GPA calculator for high school and college. Enter letter grades and credit hours for your semester GPA, then add past credits for your cumulative GPA.",
h1="GPA Calculator",
sub="Enter your classes, grades and credits to calculate your GPA on a 4.0 scale.",
related=["grade-calculator", "weighted-average-calculator", "percentage-calculator", "standard-deviation-calculator", "date-difference-calculator"],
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
meta="Find the score you need on your final exam to reach your target grade, from your current grade and the final\'s weight. Plus a weighted grade calculator.",
h1="Final Grade Calculator",
sub="Find out exactly what you need on the final exam to get the grade you want.",
related=["gpa-calculator", "weighted-average-calculator", "percentage-calculator", "standard-deviation-calculator", "date-difference-calculator"],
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

# ---------------------------------------------------------------- Fraction calculator
TOOLS.append(dict(
slug="fraction-calculator", cat="everyday", icon="➗", name="Fraction Calculator",
short="Add, subtract, multiply and divide fractions and mixed numbers, with steps.",
keywords=["fractions", "mixed numbers", "simplify fraction", "add fractions", "divide fractions", "lowest terms", "improper fraction"],
title="Fraction Calculator: Add, Subtract, Multiply, Divide",
meta="Add, subtract, multiply or divide fractions and mixed numbers. Get the answer in lowest terms, as a mixed number and a decimal, with every step shown.",
h1="Fraction Calculator",
sub="Fractions and mixed numbers, answered in lowest terms with the working shown.",
related=["percentage-calculator", "weighted-average-calculator", "standard-deviation-calculator", "unit-converter", "grade-calculator"],
ui=fields(
    field("a", "First fraction", "1 1/2", type="text", hint="Like 3/4, 1 1/2, -5/8, 2 or 0.25", attrs='inputmode="text" autocomplete="off"'),
    select("op", "Operation", [("+", "+ Add"), ("-", "− Subtract"), ("*", "× Multiply"), ("/", "÷ Divide")], "+"),
    field("b", "Second fraction", "2/3", type="text", hint="A space separates the whole number: 2 3/4", attrs='inputmode="text" autocomplete="off"'),
) + buttons(btn("go", "Calculate"), btn("cp", "Copy answer", ghost=True)) + RESULT,
js="""
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){var t=a%b;a=b;b=t}return a||1}
function lcm(a,b){return Math.abs(a/gcd(a,b)*b)}
function parse(s){
 s=String(s).trim().replace(/\\s+/g,' ').replace(/[\\u2212\\u2013]/g,'-');if(!s)return null;var m;
 if((m=s.match(/^(-)?(\\d+) (\\d+)\\/(\\d+)$/))){var d=+m[4];if(!d)return 'z';var n=+m[2]*d+(+m[3]);return [m[1]?-n:n,d,s]}
 if((m=s.match(/^(-?\\d+)\\/(-?\\d+)$/))){var n2=+m[1],d2=+m[2];if(!d2)return 'z';if(d2<0){n2=-n2;d2=-d2}return [n2,d2,s]}
 if((m=s.match(/^(-)?(\\d*)\\.(\\d{1,9})$/))){var p=Math.pow(10,m[3].length),n3=(+(m[2]||0))*p+(+m[3]);return [m[1]?-n3:n3,p,s]}
 if(/^-?\\d+$/.test(s))return [+s,1,s];
 return null}
function F(n,d){return d===1?String(n):n+'/'+d}
function mixed(n,d){if(d===1||Math.abs(n)<d)return F(n,d);var w=Math.trunc(n/d),r=Math.abs(n%d);return r?w+' '+r+'/'+d:String(w)}
function dec(n,d){var x=n/d,t=d;while(t%2===0)t/=2;while(t%5===0)t/=5;var exact=t===1;
 var s=exact?String(+x.toFixed(10)):TBX.fmt(x,6);return (exact?'':'≈ ')+s}
var last='';
function calc(){
 var A=parse(TBX.$('a').value),B=parse(TBX.$('b').value),op=TBX.$('op').value,o=TBX.$('out');
 if(A==='z'||B==='z'){o.innerHTML='<span class="err">A denominator cannot be 0.</span>';return}
 if(!A||!B){o.innerHTML='<span class="err">Enter two fractions such as 3/4, 1 1/2, 5 or 0.25.</span>';return}
 var a=A[0],b=A[1],c=B[0],d=B[1],n,den,st=[];
 var imp=[];if(A[2]!==F(a,b))imp.push(TBX.esc(A[2])+' = '+F(a,b));if(B[2]!==F(c,d))imp.push(TBX.esc(B[2])+' = '+F(c,d));
 if(imp.length)st.push('Write each number as a fraction: '+imp.join(', ')+'.');
 if(op==='+'||op==='-'){
  var L=lcm(b,d),ka=L/b,kc=L/d,sg=op==='+'?'+':'−';
  if(b!==d)st.push('Find a common denominator: the least common multiple of '+b+' and '+d+' is '+L+'. So '+F(a,b)+' = '+(a*ka)+'/'+L+' and '+F(c,d)+' = '+(c*kc)+'/'+L+'.');
  n=op==='+'?a*ka+c*kc:a*ka-c*kc;den=L;
  st.push((op==='+'?'Add':'Subtract')+' the numerators: '+(a*ka)+'/'+L+' '+sg+' '+(c*kc)+'/'+L+' = '+n+'/'+L+'.');
 }else if(op==='*'){
  n=a*c;den=b*d;st.push('Multiply the numerators and the denominators: ('+a+' × '+c+') / ('+b+' × '+d+') = '+n+'/'+den+'.');
 }else{
  if(c===0){o.innerHTML='<span class="err">You cannot divide by 0.</span>';return}
  var rc=c<0?-d:d,rd=Math.abs(c);
  st.push('Dividing is multiplying by the reciprocal: flip '+F(c,d)+' to '+F(rc,rd)+'.');
  n=a*rc;den=b*rd;st.push('Multiply: ('+a+' × '+rc+') / ('+b+' × '+rd+') = '+n+'/'+den+'.');
 }
 if(!Number.isSafeInteger(n)||!Number.isSafeInteger(den)){o.innerHTML='<span class="err">These numbers are too large to calculate exactly. Try smaller numerators and denominators.</span>';return}
 var g=gcd(n,den),sn=n/g,sd=den/g;
 if(g>1)st.push('Simplify: divide the top and bottom by their greatest common divisor, '+g+': '+n+'/'+den+' = '+F(sn,sd)+'.');
 else if(den!==1)st.push(n+'/'+den+' is already in lowest terms.');
 var mx=mixed(sn,sd);if(mx!==F(sn,sd))st.push('As a mixed number: '+F(sn,sd)+' = '+mx+'.');
 last=F(sn,sd)+(mx!==F(sn,sd)?' = '+mx:'')+' ('+dec(sn,sd).replace('≈ ','≈')+')';
 o.innerHTML='<div>Answer in lowest terms</div><div class="big">'+F(sn,sd)+'</div>'+
 '<div class="stats"><div class="stat"><b>'+mx+'</b><span>Mixed number</span></div><div class="stat"><b>'+dec(sn,sd)+'</b><span>Decimal</span></div><div class="stat"><b>'+dec(sn*100,sd)+'%</b><span>Percent</span></div></div>'+
 '<ol style="margin:12px 0 0 18px;line-height:1.6">'+st.map(function(x){return '<li>'+x+'</li>'}).join('')+'</ol>';
}
['a','b'].forEach(function(id){TBX.$(id).addEventListener('input',calc)});TBX.$('op').addEventListener('change',calc);
TBX.$('go').onclick=calc;TBX.$('cp').onclick=function(){if(last)TBX.copy(last)};calc();
""",
content="""
<h2>How to use the fraction calculator</h2>
<p>Type the first number, choose an operation and type the second number. The answer appears straight away in lowest terms, as a mixed number, as a decimal and as a percentage, with each step of the working underneath so you can follow it or copy it into homework.</p>
<ul>
<li><b>Simple fractions:</b> type them with a slash, like <code>3/4</code> or <code>-5/8</code>.</li>
<li><b>Mixed numbers:</b> put a space between the whole number and the fraction, like <code>2 3/4</code>. A minus sign in front applies to the whole mixed number, so <code>-1 1/2</code> means −1.5.</li>
<li><b>Whole numbers and decimals:</b> <code>5</code> or <code>0.375</code> work too. A decimal is turned into an exact fraction first, so 0.375 becomes 375/1000, which simplifies to 3/8.</li>
</ul>
<p>Use <b>Copy answer</b> to copy the result in the form "13/6 = 2 1/6 (≈2.166667)".</p>

<h2>The rules the calculator follows</h2>
<span class="formula">a/b + c/d = (a×d + c×b) / (b×d), using the least common denominator</span>
<span class="formula">a/b × c/d = (a×c) / (b×d)</span>
<span class="formula">a/b ÷ c/d = a/b × d/c</span>
<ul>
<li><b>Adding and subtracting:</b> fractions can only be added when they have the same denominator. The calculator finds the <b>least common denominator</b> (the least common multiple of the two denominators), rewrites both fractions over it, then adds or subtracts the numerators.</li>
<li><b>Multiplying:</b> multiply the numerators together and the denominators together. No common denominator is needed.</li>
<li><b>Dividing:</b> flip the second fraction (take its reciprocal) and multiply.</li>
<li><b>Simplifying:</b> divide the numerator and denominator by their greatest common divisor (GCD). The result is in lowest terms when the GCD is 1.</li>
<li><b>Mixed numbers:</b> an improper fraction such as 13/6 is split into the whole part (13 ÷ 6 = 2) and the remainder (1), giving 2 1/6.</li>
</ul>

<h2>Worked examples</h2>
<p><b>Adding a mixed number and a fraction: 1 1/2 + 2/3</b></p>
<ol>
<li>Write 1 1/2 as an improper fraction: 1 × 2 + 1 = 3, so it is 3/2.</li>
<li>The least common multiple of 2 and 3 is 6. So 3/2 = 9/6 and 2/3 = 4/6.</li>
<li>Add the numerators: 9/6 + 4/6 = 13/6.</li>
<li>13 and 6 share no common factor, so 13/6 is already in lowest terms.</li>
<li>As a mixed number, 13/6 = <b>2 1/6</b>, about 2.166667.</li>
</ol>
<p><b>Dividing: 3/4 ÷ 2/5.</b> Flip 2/5 to 5/2 and multiply: (3 × 5) / (4 × 2) = 15/8 = <b>1 7/8</b>, exactly 1.875.</p>
<p><b>Multiplying and simplifying: 2/3 × 9/10.</b> (2 × 9) / (3 × 10) = 18/30. The GCD of 18 and 30 is 6, so the answer is <b>3/5</b>, or 0.6.</p>

<h2>Where fractions come up</h2>
<ul>
<li><b>Cooking:</b> doubling 3/4 cup gives 3/4 × 2 = 1 1/2 cups; halving 2/3 cup gives 1/3 cup.</li>
<li><b>Building and DIY:</b> inch measurements on a tape are in halves, quarters, eighths and sixteenths. 5 3/8 in + 2 7/16 in = 7 13/16 in. To switch to centimetres, use the <a href="/unit-converter/">unit converter</a>.</li>
<li><b>Homework:</b> the step list shows the same method teachers use, so you can check each line of your own working, not just the final answer.</li>
<li><b>Percentages and ratios:</b> 3/8 is 37.5%. For other percentage questions, use the <a href="/percentage-calculator/">percentage calculator</a>.</li>
</ul>

<h2>Tips</h2>
<ul>
<li>When you multiply, you can cancel common factors before multiplying to keep numbers small: in 2/3 × 9/10, the 3 cancels into the 9 and the 2 into the 10, leaving 1/1 × 3/5.</li>
<li>A fraction whose denominator only has the prime factors 2 and 5 (like 8, 20 or 25) ends as an exact decimal. Anything else, such as 1/3 or 1/6, repeats forever, which is why those decimals are shown with "≈".</li>
<li>To compare two fractions, subtract one from the other: a positive answer means the first is bigger.</li>
</ul>

<h2>Limitations</h2>
<p>The calculator works with exact whole-number numerators and denominators. Decimals are limited to 9 decimal places, and if a numerator or denominator grows beyond about nine quadrillion during the working, it shows a message instead of an inexact answer. It handles two numbers at a time: for a longer sum, calculate the first pair, then use the answer as the first fraction in the next step. Everything runs in your browser.</p>
""",
faq=[
("What is 1 1/2 + 2/3?", "2 1/6, or 13/6 as an improper fraction (about 2.1667). Write 1 1/2 as 3/2, convert both to sixths (9/6 + 4/6) and add the numerators."),
("How do you divide fractions?", "Flip the second fraction and multiply. For example, 3/4 ÷ 2/5 = 3/4 × 5/2 = 15/8, which is 1 7/8."),
("How do I simplify a fraction?", "Divide the numerator and denominator by their greatest common divisor. 18/30 has a GCD of 6, so it simplifies to 3/5. To simplify a single fraction here, multiply it by 1."),
("How do I enter a mixed number?", "Type the whole number, a space, then the fraction, for example 2 3/4. Put a minus sign in front for a negative mixed number: -2 3/4 means −2.75."),
("Can I enter decimals?", "Yes. A decimal like 0.375 is changed into an exact fraction (375/1000 = 3/8) before the calculation, so the answer stays exact."),
]))

# ---------------------------------------------------------------- Standard deviation
TOOLS.append(dict(
slug="standard-deviation-calculator", cat="everyday", icon="📊", name="Standard Deviation Calculator",
short="Sample and population standard deviation, variance and mean, with every step.",
keywords=["standard deviation", "variance", "sample standard deviation", "population standard deviation", "mean", "statistics", "std dev", "sigma"],
title="Standard Deviation Calculator (Sample & Population)",
meta="Paste a list of numbers to get the sample and population standard deviation, variance, mean, median and standard error, with a step-by-step table.",
h1="Standard Deviation Calculator",
sub="Sample and population standard deviation, variance and mean, with the working shown.",
related=["weighted-average-calculator", "percentage-calculator", "fraction-calculator", "grade-calculator", "gpa-calculator"],
ui='<div class="field"><label for="d">Your numbers</label><textarea id="d" style="min-height:110px" placeholder="Separate with commas, spaces or new lines">72, 85, 90, 66, 85, 78, 94, 70</textarea><small>Paste a column from a spreadsheet or type them separated by commas, spaces or new lines.</small></div>' +
fields(select("ty", "Your data is", [("s", "A sample (divide by n − 1)"), ("p", "The whole population (divide by N)")], "s"),
       select("dp", "Decimal places", [("2", "2"), ("3", "3"), ("4", "4"), ("6", "6")], "4")) +
buttons(btn("go", "Calculate"), btn("cp", "Copy results", ghost=True)) + RESULT,
js="""
var txt='';
function calc(){
 var raw=TBX.$('d').value.trim(),o=TBX.$('out'),dp=+TBX.$('dp').value,samp=TBX.$('ty').value==='s';
 if(!raw){o.innerHTML='<span class="err">Enter at least two numbers.</span>';return}
 var tk=raw.split(/[\\s,;]+/).filter(Boolean),x=[],bad=null;
 tk.forEach(function(t){var v=Number(t.replace(/[\\u2212]/g,'-'));if(t===''||isNaN(v)){if(bad===null)bad=t}else x.push(v)});
 if(bad!==null){o.innerHTML='<span class="err">"'+TBX.esc(bad.slice(0,20))+'" is not a number. Use only numbers, separated by commas, spaces or new lines.</span>';return}
 var n=x.length;if(n<2){o.innerHTML='<span class="err">Enter at least two numbers.</span>';return}
 var sum=x.reduce(function(a,b){return a+b},0),m=sum/n,ss=x.reduce(function(a,v){return a+(v-m)*(v-m)},0);
 var vs=ss/(n-1),vp=ss/n,sds=Math.sqrt(vs),sdp=Math.sqrt(vp),srt=x.slice().sort(function(a,b){return a-b});
 var med=n%2?srt[(n-1)/2]:(srt[n/2-1]+srt[n/2])/2,mn=srt[0],mxv=srt[n-1],se=sds/Math.sqrt(n),f=function(v){return TBX.fmt(v,dp)};
 var sd=samp?sds:sdp,vv=samp?vs:vp,inn=x.filter(function(v){return v>=m-sd&&v<=m+sd}).length;
 txt=['Count (n): '+n,'Sum: '+f(sum),'Mean: '+f(m),'Sample standard deviation (s): '+f(sds),'Sample variance: '+f(vs),'Population standard deviation (σ): '+f(sdp),'Population variance: '+f(vp),'Median: '+f(med),'Min: '+f(mn),'Max: '+f(mxv),'Range: '+f(mxv-mn),'Standard error of the mean: '+f(se)].join('\\n');
 var h='<div>'+(samp?'Sample standard deviation (s)':'Population standard deviation (σ)')+'</div><div class="big">'+f(sd)+'</div>'+
 '<div class="stats"><div class="stat"><b>'+f(m)+'</b><span>Mean</span></div><div class="stat"><b>'+f(vv)+'</b><span>'+(samp?'Sample':'Population')+' variance</span></div>'+
 '<div class="stat"><b>'+f(samp?sdp:sds)+'</b><span>'+(samp?'Population SD (σ)':'Sample SD (s)')+'</span></div><div class="stat"><b>'+n+'</b><span>Count</span></div>'+
 '<div class="stat"><b>'+f(sum)+'</b><span>Sum</span></div><div class="stat"><b>'+f(med)+'</b><span>Median</span></div>'+
 '<div class="stat"><b>'+f(mn)+' – '+f(mxv)+'</b><span>Min – max (range '+f(mxv-mn)+')</span></div><div class="stat"><b>'+f(se)+'</b><span>Standard error of the mean</span></div></div>'+
 '<div class="note">'+inn+' of '+n+' values ('+TBX.fmt(inn/n*100,1)+'%) lie within one standard deviation of the mean ('+f(m-sd)+' to '+f(m+sd)+').</div>';
 var lim=Math.min(n,200),rows='';
 for(var i=0;i<lim;i++){var dv=x[i]-m;rows+='<tr><td>'+(i+1)+'</td><td>'+f(x[i])+'</td><td>'+f(dv)+'</td><td>'+f(dv*dv)+'</td></tr>'}
 h+='<div class="scroll" style="max-height:260px"><table class="tbl"><thead><tr><th>#</th><th>x</th><th>x − mean</th><th>(x − mean)²</th></tr></thead><tbody>'+rows+
 '<tr><td><b>Σ</b></td><td><b>'+f(sum)+'</b></td><td><b>'+f(0)+'</b></td><td><b>'+f(ss)+'</b></td></tr></tbody></table></div>'+
 (n>lim?'<div class="note">The table shows the first '+lim+' of '+n+' values; the results use all of them.</div>':'')+
 '<div class="note">'+(samp?'s = √('+f(ss)+' ÷ ('+n+' − 1)) = √'+f(vs)+' = '+f(sds):'σ = √('+f(ss)+' ÷ '+n+') = √'+f(vp)+' = '+f(sdp))+'</div>';
 o.innerHTML=h;
}
TBX.$('d').addEventListener('input',calc);['ty','dp'].forEach(function(id){TBX.$(id).addEventListener('change',calc)});
TBX.$('go').onclick=calc;TBX.$('cp').onclick=function(){if(txt)TBX.copy(txt)};calc();
""",
content="""
<h2>How to use the standard deviation calculator</h2>
<p>Paste or type your numbers into the box. They can be separated by commas, spaces, semicolons or new lines, so you can copy a column straight from Excel or Google Sheets. Then choose whether your numbers are a <b>sample</b> or the <b>whole population</b>. The result updates as you type and shows both versions anyway, along with the mean, variance, median, range and standard error, and a table of every step.</p>

<h2>Sample or population: which one do I need?</h2>
<ul>
<li><b>Population standard deviation (σ)</b> is for when your list contains <i>every</i> member of the group you care about: the marks of every student in one class, the sales of every day last month.</li>
<li><b>Sample standard deviation (s)</b> is for when your list is a sample used to estimate a larger group: 50 customers surveyed out of thousands, 8 test parts out of a production run. This is the usual choice in research, lab work and statistics classes, and it is what Excel's <code>STDEV.S</code> and Google Sheets' <code>STDEV</code> return. <code>STDEV.P</code> gives the population version.</li>
</ul>
<p>The sample version divides by n − 1 instead of n (Bessel's correction). A sample tends to sit a little closer to its own mean than to the true population mean, so dividing by a slightly smaller number makes up for that. The difference matters for small lists and fades as the list grows.</p>

<h2>Formulas</h2>
<span class="formula">mean (x̄) = Σx ÷ n</span>
<span class="formula">population σ = √( Σ(x − x̄)² ÷ N )</span>
<span class="formula">sample s = √( Σ(x − x̄)² ÷ (n − 1) )</span>
<span class="formula">standard error = s ÷ √n</span>
<p>Variance is the same calculation without the square root. Standard deviation is in the same units as your data (points, dollars, centimetres), which is why it is easier to interpret than variance.</p>

<h2>Worked example</h2>
<p>Eight students score 72, 85, 90, 66, 85, 78, 94 and 70 on a test.</p>
<ol>
<li><b>Mean:</b> the sum is 640, so the mean is 640 ÷ 8 = <b>80</b>.</li>
<li><b>Deviations from the mean:</b> −8, 5, 10, −14, 5, −2, 14, −10. They always add up to 0.</li>
<li><b>Squared deviations:</b> 64, 25, 100, 196, 25, 4, 196, 100. Their sum is <b>710</b>.</li>
<li><b>Sample variance:</b> 710 ÷ 7 = 101.4286, so the <b>sample standard deviation is 10.0712</b>.</li>
<li><b>Population variance:</b> 710 ÷ 8 = 88.75, so the <b>population standard deviation is 9.4207</b>.</li>
</ol>
<p>The median is 81.5 (the average of 78 and 85), the range is 66 to 94, and the standard error of the mean is 10.0712 ÷ √8 = 3.5607. Six of the eight scores lie within one sample standard deviation of the mean (69.93 to 90.07); only 66 and 94 fall outside.</p>

<h2>How to read the result</h2>
<ul>
<li>A <b>small</b> standard deviation means the values bunch closely around the mean; a <b>large</b> one means they are spread out. Two classes can both average 80 while one has an SD of 3 and the other 15.</li>
<li>For data that roughly follows a bell curve, about <b>68%</b> of values fall within one standard deviation of the mean, about <b>95%</b> within two and about <b>99.7%</b> within three. The note under the result counts how many of your values really fall within one SD.</li>
<li>The <b>standard error</b> describes how precisely the sample mean estimates the population mean. It shrinks as the sample grows: four times as many values halves it.</li>
<li>To compare spread between data sets with different averages, divide the SD by the mean (the coefficient of variation). Here 10.07 ÷ 80 = 12.6%.</li>
</ul>

<h2>Tips</h2>
<ul>
<li>Check for typing mistakes first: one misplaced decimal point (850 instead of 85) can double the standard deviation.</li>
<li>If some values count more than others, for example grades with different weights, a plain mean is the wrong average. Use the <a href="/weighted-average-calculator/">weighted average calculator</a>.</li>
<li>Thousands separators are not supported because a comma also separates values: type 1250, not 1,250.</li>
</ul>

<h2>Limitations</h2>
<p>This calculator describes a single list of numbers. It doesn't test hypotheses, build confidence intervals or handle grouped frequency tables (enter each value as many times as it occurs instead). The step table shows the first 200 values, but every value is used in the results. Calculations run in your browser and your numbers are never sent anywhere.</p>
""",
faq=[
("What is the difference between sample and population standard deviation?", "Population SD (σ) divides the sum of squared deviations by N and is used when you have every value in the group. Sample SD (s) divides by n − 1 and is used when your values are a sample from a larger group. For 72, 85, 90, 66, 85, 78, 94, 70 they are 9.4207 and 10.0712."),
("Which one does Excel use?", "STDEV.S (and the older STDEV) returns the sample standard deviation. STDEV.P returns the population standard deviation. Google Sheets' STDEV is also the sample version."),
("Can standard deviation be negative?", "No. It is the square root of an average of squared numbers, so it is always zero or positive. It is zero only when every value is the same."),
("What is a good standard deviation?", "There is no universal good value. It depends on the units and the mean. Compare it with the mean (the coefficient of variation) or with the SD of similar data sets."),
("Why do I need at least two numbers?", "With one value there is no spread to measure, and the sample formula would divide by n − 1 = 0."),
]))

# ---------------------------------------------------------------- Weighted average
TOOLS.append(dict(
slug="weighted-average-calculator", cat="everyday", icon="⚖️", name="Weighted Average Calculator",
short="Weighted mean of grades, prices or scores, with each item's share of the total.",
keywords=["weighted mean", "weighted grade", "weighted average formula", "average cost", "weighted score", "sumproduct"],
title="Weighted Average Calculator (Grades, Prices, Scores)",
meta="Find the weighted average of grades, prices or scores. Enter each value and its weight, in percent, credits or units, and see each item's share.",
h1="Weighted Average Calculator",
sub="Enter values and their weights to get the weighted mean, with the working shown.",
related=["grade-calculator", "gpa-calculator", "percentage-calculator", "standard-deviation-calculator", "fraction-calculator"],
ui='<div id="rows"></div><div class="btns"><button class="btn ghost" id="add" type="button">+ Add row</button></div>' +
buttons(btn("go", "Calculate"), btn("cp", "Copy result", ghost=True)) + RESULT,
js="""
function row(l,v,w){TBX.$('rows').insertAdjacentHTML('beforeend','<div class="wr" style="display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr) minmax(0,1fr) auto;gap:8px;align-items:end;margin-bottom:8px">'+
 '<div class="field"><label>Item</label><input type="text" value="'+TBX.esc(l)+'"></div><div class="field"><label>Value</label><input type="number" step="any" value="'+v+'"></div>'+
 '<div class="field"><label>Weight</label><input type="number" step="any" min="0" value="'+w+'"></div><button class="btn ghost rm" type="button" aria-label="Remove row" style="padding:10px 12px">×</button></div>')}
[['Homework',92,20],['Quizzes',85,15],['Midterm exam',78,25],['Final exam',88,40]].forEach(function(r){row(r[0],r[1],r[2])});
TBX.$('add').onclick=function(){row('Item '+(document.querySelectorAll('.wr').length+1),'','');var r=document.querySelectorAll('.wr');r[r.length-1].querySelectorAll('input')[1].focus()};
TBX.$('rows').addEventListener('click',function(e){var b=e.target.closest('.rm');if(!b)return;if(document.querySelectorAll('.wr').length>1){b.parentNode.remove();calc()}});
var txt='';
function calc(){
 var o=TBX.$('out'),it=[],sw=0,sp=0,neg=false;
 document.querySelectorAll('.wr').forEach(function(r){var i=r.querySelectorAll('input'),v=i[1].value.trim(),w=i[2].value.trim();if(v===''||w==='')return;
  v=parseFloat(v);w=parseFloat(w);if(isNaN(v)||isNaN(w))return;if(w<0)neg=true;it.push([i[0].value||'Item',v,w]);sw+=w;sp+=v*w});
 if(neg){o.innerHTML='<span class="err">Weights cannot be negative.</span>';return}
 if(!it.length||sw===0){o.innerHTML='<span class="err">Enter at least one value with a weight above 0.</span>';return}
 var wa=sp/sw,plain=it.reduce(function(a,x){return a+x[1]},0)/it.length;
 txt='Weighted average: '+TBX.fmt(wa,4)+' (sum of value × weight '+TBX.fmt(sp,4)+' ÷ total weight '+TBX.fmt(sw,4)+')';
 var rows=it.map(function(x){return '<tr><td>'+TBX.esc(x[0])+'</td><td>'+TBX.fmt(x[1],4)+'</td><td>'+TBX.fmt(x[2],4)+'</td><td>'+TBX.fmt(x[2]/sw*100,1)+'%</td><td>'+TBX.fmt(x[1]*x[2],4)+'</td><td>'+TBX.fmt(x[1]*x[2]/sw,4)+'</td></tr>'}).join('');
 o.innerHTML='<div>Weighted average</div><div class="big">'+TBX.fmt(wa,2)+'</div>'+
 '<div class="stats"><div class="stat"><b>'+TBX.fmt(sw,4)+'</b><span>Total weight</span></div><div class="stat"><b>'+TBX.fmt(sp,4)+'</b><span>Σ value × weight</span></div>'+
 '<div class="stat"><b>'+TBX.fmt(plain,2)+'</b><span>Simple (unweighted) average</span></div><div class="stat"><b>'+it.length+'</b><span>Items counted</span></div></div>'+
 '<div class="scroll" style="max-height:300px"><table class="tbl"><thead><tr><th>Item</th><th>Value</th><th>Weight</th><th>Share</th><th>Value × weight</th><th>Adds</th></tr></thead><tbody>'+rows+'</tbody></table></div>'+
 '<div class="note">'+TBX.fmt(sp,4)+' ÷ '+TBX.fmt(sw,4)+' = '+TBX.fmt(wa,4)+'. "Adds" is how much each item contributes to the weighted average.'+(Math.abs(sw-100)>1e-9&&it.length>1?' The weights don\\'t need to add up to 100: each is divided by the total weight.':'')+'</div>';
}
TBX.$('rows').addEventListener('input',calc);TBX.$('go').onclick=calc;TBX.$('cp').onclick=function(){if(txt)TBX.copy(txt)};calc();
""",
content="""
<h2>How to use the weighted average calculator</h2>
<p>Each row is one item: give it a name (optional), its <b>value</b> and its <b>weight</b>. The weight says how much that value counts. It can be a percentage of the final grade, a number of credits, a number of units bought, or any other count. Add as many rows as you need with <b>+ Add row</b> and remove one with ×. Rows with an empty value or weight are skipped.</p>
<p>The result shows the weighted average, the total weight, the sum of value × weight, and a table with each item's share of the total weight and how many points it adds to the average. The simple average is shown next to it so you can see how much the weighting changes things.</p>

<h2>The formula</h2>
<span class="formula">Weighted average = Σ(value × weight) ÷ Σ weight</span>
<p>Multiply each value by its weight, add those products, then divide by the sum of the weights. Because you divide by the total weight, the weights don't have to add up to 100 or to 1: weights of 2, 3 and 5 give exactly the same answer as 20%, 30% and 50%. In a spreadsheet the same calculation is <code>=SUMPRODUCT(values, weights)/SUM(weights)</code>.</p>

<h2>Worked example: a course grade</h2>
<p>A course counts homework for 20%, quizzes for 15%, the midterm for 25% and the final exam for 40%. A student scores 92, 85, 78 and 88.</p>
<ul>
<li>Homework: 92 × 20 = 1,840</li>
<li>Quizzes: 85 × 15 = 1,275</li>
<li>Midterm: 78 × 25 = 1,950</li>
<li>Final exam: 88 × 40 = 3,520</li>
</ul>
<p>The products add up to 8,585 and the weights to 100, so the weighted average is 8,585 ÷ 100 = <b>85.85</b>. The simple average of the four scores is (92 + 85 + 78 + 88) ÷ 4 = 85.75. The weighted grade is a little higher because the strong final exam counts for the most. The final alone adds 35.2 points to the average.</p>
<p>To find what you need on a final exam to reach a target grade, use the <a href="/grade-calculator/">final grade calculator</a>. For letter grades and credit hours, the <a href="/gpa-calculator/">GPA calculator</a> converts letters to grade points for you.</p>

<h2>Other uses</h2>
<ul>
<li><b>Average purchase price:</b> you buy 10 shares at $50 and 30 shares at $40. The value is the price and the weight is the number of shares: (50 × 10 + 40 × 30) ÷ 40 = $42.50 a share, not the $45 a simple average would suggest.</li>
<li><b>Average cost of inventory:</b> the same idea with units received at different prices.</li>
<li><b>Scoring and decisions:</b> rate options on criteria that matter more or less (price 40%, quality 35%, delivery 25%) and compare their weighted scores.</li>
<li><b>Survey and rating averages:</b> the value is the rating (1 to 5) and the weight is how many people gave it.</li>
<li><b>Average interest rate</b> across several loans: the rate is the value and the balance is the weight.</li>
</ul>

<h2>Tips</h2>
<ul>
<li>If your course gives category weights but you have several scores in a category, average each category first, then enter the category averages with their weights.</li>
<li>If a category hasn't been graded yet, leave it out. The calculator divides by the weights you entered, so the result is your current standing on the work done so far.</li>
<li>Weights must be zero or positive. A weight of 0 leaves that item out of the result.</li>
</ul>

<h2>Weighted vs simple average</h2>
<p>A simple average gives every value the same say. A weighted average is the right choice whenever the items aren't equally important or equally large: a 4-credit class should count more than a 1-credit class, and a purchase of 30 shares more than a purchase of 10. When all weights are equal, the two averages are the same. To see how spread out your values are, rather than their centre, use the <a href="/standard-deviation-calculator/">standard deviation calculator</a>.</p>

<h2>Limitations</h2>
<p>The calculator gives the weighted arithmetic mean. It doesn't do weighted medians or weighted geometric means (used, for example, for averaging growth rates). Your school's grading policy may round or drop scores in ways a plain formula can't know about. Everything is calculated in your browser.</p>
""",
faq=[
("How do I calculate a weighted average?", "Multiply each value by its weight, add the results, and divide by the total of the weights. For scores of 92, 85, 78 and 88 weighted 20%, 15%, 25% and 40%, that is 8,585 ÷ 100 = 85.85."),
("Do the weights have to add up to 100%?", "No. The calculator divides by the total weight, so 2, 3 and 5 give the same answer as 20%, 30% and 50%. If some graded work is still to come, the result is your standing on the work so far."),
("What is the difference between a weighted and a simple average?", "A simple average treats every value equally. A weighted average lets some values count more. They are equal only when all the weights are the same."),
("How do I work out my average share price?", "Enter each purchase price as a value and the number of shares as its weight. 10 shares at $50 and 30 at $40 average $42.50 a share."),
]))

# ---------------------------------------------------------------- Week number (added 31 Dec 2026)
TOOLS.append(dict(
slug="week-number-calculator", cat="everyday", icon="🗓️", name="Week Number Calculator",
short="What week of the year it is today or on any date, in ISO 8601 and US numbering.",
keywords=["what week is it", "current week number", "iso week", "week of the year", "calendar week", "kw", "weeknum", "isoweeknum", "week 1"],
title="What Week Is It? Week Number Calculator (ISO & US)",
meta="See today's week number or the week of any date in ISO 8601 (Monday start) and US (Sunday start) numbering, with the week's dates and a full-year list.",
h1="Week Number Calculator",
sub="Find the week number for today or any date, and list every week of the year with its start and end dates.",
related=["date-difference-calculator", "age-calculator", "time-card-calculator", "unix-timestamp-converter", "due-date-calculator"],
ui=fields(field("d", "Date", "", type="date"),
          select("sys", "Numbering", [("iso", "ISO 8601 (weeks start Monday)"), ("us", "US (weeks start Sunday)")], "iso")) +
   buttons(btn("go", "Find week number"), btn("today", "Today", ghost=True), btn("cp", "Copy result", ghost=True), btn("csv", "Download CSV of all weeks", ghost=True)) + RESULT,
js="""
function P(v){return new Date(v+'T12:00')}
function ymd(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function add(d,n){var x=new Date(d);x.setDate(x.getDate()+n);return x}
function L(d,y){return d.toLocaleDateString('en-US',y?{weekday:'short',month:'short',day:'numeric',year:'numeric'}:{weekday:'short',month:'short',day:'numeric'})}
function doy(d){return Math.round((d-new Date(d.getFullYear(),0,1,12))/864e5)+1}
function iso(d){var t=add(d,3-(d.getDay()+6)%7),y=t.getFullYear(),j4=new Date(y,0,4,12),w1=add(j4,-((j4.getDay()+6)%7));return {y:y,w:Math.round((t-w1)/6048e5)+1,mon:add(d,-((d.getDay()+6)%7))}}
function isoWeeks(y){return iso(new Date(y,11,28,12)).w}
function isoStart(y,w){var j4=new Date(y,0,4,12);return add(add(j4,-((j4.getDay()+6)%7)),(w-1)*7)}
function us(d){var j1=new Date(d.getFullYear(),0,1,12);return Math.floor((doy(d)-1+j1.getDay())/7)+1}
function usWeeks(y){return us(new Date(y,11,31,12))}
function usRange(y,w){var j1=new Date(y,0,1,12),s=add(j1,(w-1)*7-j1.getDay()),e=add(s,6),a=s.getFullYear()<y?j1:s,b=e.getFullYear()>y?new Date(y,11,31,12):e;return [a,b]}
var rowsCsv=[],txt='',csvYr='';
TBX.$('d').value=ymd(new Date());
function calc(){
 var o=TBX.$('out'),v=TBX.$('d').value;if(!v){o.innerHTML='<span class="err">Pick a date.</span>';return}
 var d=P(v);if(isNaN(d)){o.innerHTML='<span class="err">Pick a valid date.</span>';return}
 var sys=TBX.$('sys').value,I=iso(d),U=us(d),y=d.getFullYear(),ly=(y%4===0&&y%100!==0)||y%400===0,dl=(ly?366:365)-doy(d);
 var wk,rng,lbl,yr,n,rows=[];
 if(sys==='iso'){wk=I.w;yr=I.y;rng=[I.mon,add(I.mon,6)];n=isoWeeks(yr);lbl=yr+'-W'+('0'+wk).slice(-2)+'-'+((d.getDay()+6)%7+1);
  for(var w=1;w<=n;w++){var s=isoStart(yr,w);rows.push([w,s,add(s,6)])}}
 else{wk=U;yr=y;rng=usRange(y,U);n=usWeeks(y);lbl='Week '+wk+' of '+y;for(var w2=1;w2<=n;w2++){var r=usRange(y,w2);rows.push([w2,r[0],r[1]])}}
 txt=L(d,1)+' is in '+(sys==='iso'?'ISO week '+wk+' of '+yr+' ('+lbl+')':'US week '+wk+' of '+yr)+', '+L(rng[0],1)+' to '+L(rng[1],1)+'.';
 csvYr=yr;rowsCsv=[['week','start','end']].concat(rows.map(function(r){return [r[0],ymd(r[1]),ymd(r[2])]}));
 var tb=rows.map(function(r){var c=r[0]===wk;return '<tr'+(c?' style="background:rgba(163,230,53,.18);font-weight:700"':'')+'><td>'+r[0]+'</td><td>'+L(r[1],r[1].getFullYear()!==yr)+'</td><td>'+L(r[2],r[2].getFullYear()!==yr)+'</td></tr>'}).join('');
 o.innerHTML='<div>'+(sys==='iso'?'ISO week number':'US week number')+'</div><div class="big">Week '+wk+'</div><div style="font-weight:700">'+L(rng[0],1)+' – '+L(rng[1],1)+'</div>'+
 '<div class="stats"><div class="stat"><b>'+lbl+'</b><span>'+(sys==='iso'?'ISO year-week-day':'Week and year')+'</span></div>'+
 '<div class="stat"><b>'+(sys==='iso'?U:I.w+(I.y!==y?' ('+I.y+')':''))+'</b><span>'+(sys==='iso'?'US week number (Sunday start)':'ISO week number (Monday start)')+'</span></div>'+
 '<div class="stat"><b>'+doy(d)+'</b><span>Day of the year</span></div><div class="stat"><b>'+dl+'</b><span>Days left in '+y+'</span></div><div class="stat"><b>'+n+'</b><span>Weeks in '+yr+(sys==='iso'?' (ISO)':' (US)')+'</span></div></div>'+
 (sys==='iso'&&yr!==y?'<div class="note">This date belongs to the last ISO week of '+yr+', because ISO week 1 is the week that contains the first Thursday of the year.</div>':'')+
 '<h3 style="margin:18px 0 8px">All '+n+' weeks of '+yr+'</h3><div class="scroll" style="max-height:340px"><table class="tbl"><thead><tr><th>Week</th><th>Starts</th><th>Ends</th></tr></thead><tbody>'+tb+'</tbody></table></div>';
}
TBX.$('go').onclick=calc;TBX.$('today').onclick=function(){TBX.$('d').value=ymd(new Date());calc()};
TBX.$('tool').addEventListener('change',calc);TBX.$('cp').onclick=function(){if(txt)TBX.copy(txt)};
TBX.$('csv').onclick=function(){if(!rowsCsv.length)return;var b=new Blob([rowsCsv.map(function(r){return r.join(',')}).join('\\n')],{type:'text/csv'}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='week-numbers-'+(TBX.$('sys').value)+'-'+csvYr+'.csv';document.body.appendChild(a);a.click();a.remove()};
calc();
""",
content="""
<h2>How to use the week number calculator</h2>
<p>The calculator opens on today's date and shows the current week number straight away. Pick any other date to see its week, or press <b>Today</b> to jump back. Choose the numbering system you need:</p>
<ul>
<li><b>ISO 8601</b> is the international standard used across Europe, in much of Asia and the Middle East, and by most business software. Weeks run Monday to Sunday.</li>
<li><b>US</b> numbering is what American calendars and Excel's default <code>WEEKNUM</code> use. Weeks run Sunday to Saturday and week 1 is the week that contains 1 January.</li>
</ul>
<p>The result shows the week number, the dates the week starts and ends, the number in the other system, the day of the year and how many weeks the year has. Below it is a list of every week of the year with its dates, and <b>Download CSV of all weeks</b> saves that list for a spreadsheet or planner.</p>

<h2>How ISO week numbers work</h2>
<p>ISO 8601 has three rules:</p>
<ul>
<li>Weeks start on Monday.</li>
<li>Week 1 is the week that contains the year's first Thursday. In other words, it's the week that contains 4 January, and the first week with at least four days in the new year.</li>
<li>Every week belongs to exactly one year, so the first days of January can belong to the last week of the previous year, and the last days of December can belong to week 1 of the next year.</li>
</ul>
<p>To find the ISO week of a date, move to the Thursday of the same Monday-to-Sunday week. The year of that Thursday is the ISO year, and counting that Thursday's weeks from the start of its year gives the week number. Most years have 52 ISO weeks. A year has 53 when it starts on a Thursday, or when it is a leap year that starts on a Wednesday. 2020 and 2026 have 53 weeks; the next one after 2026 is 2032.</p>

<h2>Worked example: the turn of 2026 to 2027</h2>
<p>1 January 2027 is a Friday. The Thursday of its week is 31 December 2026, so in ISO numbering New Year's Day 2027 falls in <b>week 53 of 2026</b>, written 2026-W53-5 (the 5 means Friday, the fifth day of the ISO week). That week runs from Monday 28 December 2026 to Sunday 3 January 2027. ISO week 1 of 2027 starts on Monday 4 January 2027, and 2027 has 52 ISO weeks.</p>
<p>In US numbering the same date is simply <b>week 1 of 2027</b>, because week 1 is whatever week contains 1 January. That US week 1 is only two days long in 2027, Friday 1 and Saturday 2 January, and week 2 starts on Sunday 3 January. So for the first days of January the two systems can differ by a whole week number, and for most of 2027 the US number is one higher than the ISO number.</p>

<h2>Week numbers in Excel, Google Sheets and code</h2>
<ul>
<li><b>Excel and Google Sheets:</b> <code>=ISOWEEKNUM(A1)</code> gives the ISO week. <code>=WEEKNUM(A1)</code> gives the US week (Sunday start), and <code>=WEEKNUM(A1,21)</code> is another way to get the ISO week.</li>
<li><b>Python:</b> <code>date.isocalendar()</code> returns the ISO year, week and weekday, for example (2026, 53, 5) for 1 January 2027.</li>
<li><b>Format strings:</b> in strftime, <code>%V</code> with <code>%G</code> is the ISO week and year, while <code>%U</code> numbers Sunday-start weeks from the first Sunday, which is not the same as Excel's <code>WEEKNUM</code>.</li>
</ul>
<p>Mixing up the ISO year and the calendar year is a common bug. A report that labels 1 January 2027 as "2027-W53" is wrong: it should be 2026-W53. Always pair an ISO week with the ISO year.</p>

<h2>Tips</h2>
<ul>
<li>In Germany, the Nordic countries and the Netherlands, week numbers are written as KW (Kalenderwoche), vecka or week, and they follow ISO 8601.</li>
<li>For shift rotas and pay periods, the CSV list gives every week's Monday and Sunday, ready to paste into a sheet. To total the hours worked in a week, use the <a href="/time-card-calculator/">time card calculator</a>.</li>
<li>To count the days or weeks between two dates, rather than find a week number, use the <a href="/date-difference-calculator/">days between dates calculator</a>.</li>
<li>Pregnancy weeks are counted differently, from the first day of the last period. The <a href="/due-date-calculator/">due date calculator</a> shows those.</li>
</ul>

<h2>Limitations</h2>
<p>The calculator covers the ISO 8601 and US systems. Some organisations use their own fiscal weeks, for example a retail 4-4-5 calendar or a financial year that starts in April, and those numbers won't match either system. Middle Eastern work weeks that start on Saturday or Sunday still use ISO week numbers in most software. Dates are worked out in your browser using your device's calendar, so "today" follows your own time zone.</p>
""",
faq=[
("What week number is it today?", "The calculator opens on today's date and shows the current week in ISO 8601 numbering, with the US number next to it. Switch the numbering to US if your calendar starts weeks on Sunday."),
("Which week is 1 January 2027 in?", "In ISO numbering it is week 53 of 2026, because ISO week 1 of 2027 starts on Monday 4 January 2027. In US numbering it is week 1 of 2027."),
("Does 2026 have 53 weeks?", "Yes. 2026 starts on a Thursday, so it has 53 ISO weeks, from Monday 29 December 2025 to Sunday 3 January 2027. 2027 has 52."),
("Why do ISO and US week numbers differ?", "ISO weeks start on Monday and week 1 must contain the year's first Thursday. US weeks start on Sunday and week 1 is the week with 1 January in it, even if that week is only one day long."),
("How do I get the week number in Excel?", "Use =ISOWEEKNUM(date) for ISO weeks, or =WEEKNUM(date) for US weeks that start on Sunday."),
]))
