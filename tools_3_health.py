from helpers import field, select, fields, buttons, btn, RESULT

TOOLS = []

TOOLS.append(dict(
slug="bmi-calculator", cat="health", icon="⚖️", name="BMI Calculator",
short="Body Mass Index in metric or US units with healthy weight range.",
keywords=["body mass index", "healthy weight", "obesity"],
title="BMI Calculator — Body Mass Index (Metric & US Units) | Toolboxar",
meta="Calculate your BMI in pounds and feet or kilograms and centimeters, see your WHO weight category and the healthy weight range for your height.",
h1="BMI Calculator",
sub="Calculate your Body Mass Index and see the healthy weight range for your height.",
related=["calorie-calculator", "macro-calculator", "due-date-calculator", "unit-converter", "age-calculator", "percentage-calculator"],
ui=fields(select("u", "Units", [("us", "US (lb, ft/in)"), ("m", "Metric (kg, cm)")], "us"),
          field("w", "Weight (lb)", "170"), field("hf", "Height (ft)", "5"), field("hi", "Height (in)", "10")) + RESULT,
js="""
function lab(){var us=TBX.$('u').value==='us';document.querySelector('label[for=w]').textContent=us?'Weight (lb)':'Weight (kg)';document.querySelector('label[for=hf]').textContent=us?'Height (ft)':'Height (cm)';TBX.$('hi').parentNode.style.display=us?'':'none'}
TBX.$('u').onchange=function(){var us=this.value==='us';TBX.$('w').value=us?170:77;TBX.$('hf').value=us?5:178;lab();calc()};
function calc(){var us=TBX.$('u').value==='us',w=TBX.num('w'),hm=us?(TBX.num('hf')*12+TBX.num('hi'))*0.0254:TBX.num('hf')/100,kg=us?w*0.45359237:w;
 if(!hm||!kg)return;var b=kg/(hm*hm),cat=b<18.5?['Underweight','var(--warn)']:b<25?['Healthy weight','var(--ok)']:b<30?['Overweight','var(--warn)']:['Obesity','var(--err)'];
 var lo=18.5*hm*hm,hi=24.9*hm*hm,f=function(k){return us?(k/0.45359237).toFixed(0)+' lb':k.toFixed(1)+' kg'};
 TBX.$('out').innerHTML='<div>Your BMI</div><div class="big">'+b.toFixed(1)+'</div><div style="font-weight:700;color:'+cat[1]+'">'+cat[0]+'</div><div class="stats"><div class="stat"><b>'+f(lo)+' – '+f(hi)+'</b><span>Healthy weight for your height</span></div></div><div class="bar"><i style="width:'+Math.min(100,(b-10)/30*100)+'%"></i></div><div class="note">Scale: 10 → 40. Underweight &lt;18.5 · Healthy 18.5–24.9 · Overweight 25–29.9 · Obesity ≥30</div>'}
TBX.$('tool').addEventListener('input',calc);lab();calc();
""",
content="""
<h2>What is BMI?</h2>
<p>Body Mass Index is a simple screening measure that compares your weight to your height. It is used by the World Health Organization (WHO), the US Centers for Disease Control and Prevention (CDC) and doctors worldwide to classify weight categories in adults.</p>
<span class="formula">BMI = weight (kg) ÷ height (m)²</span>
<p>In US units: BMI = 703 × weight (lb) ÷ height (in)².</p>
<h2>BMI categories for adults</h2>
<ul><li><b>Below 18.5</b> — underweight</li><li><b>18.5 – 24.9</b> — healthy weight</li><li><b>25.0 – 29.9</b> — overweight</li><li><b>30.0 and above</b> — obesity (further divided into classes 1, 2 and 3)</li></ul>
<h2>Example</h2>
<p>A person who is 5 ft 10 in (70 inches) and weighs 170 lb has a BMI of 703 × 170 ÷ 70² = <b>24.4</b>, in the healthy range. For that height, a healthy weight is roughly 129–174 lb.</p>
<h2>Limitations of BMI</h2>
<p>BMI does not measure body fat directly. It can overestimate fat in muscular people and athletes and underestimate it in older adults who have lost muscle. It also doesn't show where fat is stored — waist circumference is an important additional measure. Different cut-offs are sometimes recommended for people of Asian descent. BMI for children and teens is interpreted using age- and sex-specific percentiles, not the adult categories above.</p>
<p>BMI is a screening tool, not a diagnosis. Talk to a healthcare provider about what a healthy weight means for you.</p>
""",
faq=[
("Is BMI accurate?", "It's a useful population-level screening tool but doesn't distinguish muscle from fat. Your doctor may also look at waist size, blood pressure and other measures."),
("Can I use this for children?", "No. Children and teens need a BMI-for-age percentile chart, which depends on age and sex."),
("What's a healthy BMI?", "For most adults, 18.5 to 24.9 is considered the healthy range."),
]))

TOOLS.append(dict(
slug="calorie-calculator", cat="health", icon="🔥", name="Calorie & TDEE Calculator",
short="Daily calories to maintain, lose or gain weight (Mifflin-St Jeor).",
keywords=["tdee", "bmr", "calories per day", "maintenance calories"],
title="Calorie Calculator — TDEE & BMR (Mifflin-St Jeor) | Toolboxar",
meta="Estimate how many calories you burn per day (TDEE) and your BMR using the Mifflin-St Jeor equation, with targets for maintaining, losing or gaining weight.",
h1="Calorie Calculator (TDEE & BMR)",
sub="Estimate your daily calorie needs based on age, sex, size and activity level.",
related=["bmi-calculator", "macro-calculator", "unit-converter", "age-calculator", "percentage-calculator"],
ui=fields(select("sex", "Sex", [("m", "Male"), ("f", "Female")], "m"), field("age", "Age", "30"),
          select("u", "Units", [("us", "US (lb, in)"), ("m", "Metric (kg, cm)")], "us"),
          field("w", "Weight", "170"), field("h", "Height", "70", hint="Inches (US) or cm (metric)"),
          select("act", "Activity level", [("1.2", "Sedentary (little exercise)"), ("1.375", "Light (1–3 days/week)"), ("1.55", "Moderate (3–5 days/week)"), ("1.725", "Active (6–7 days/week)"), ("1.9", "Very active (physical job + training)")], "1.375")) + RESULT,
js="""
function calc(){var us=TBX.$('u').value==='us',kg=us?TBX.num('w')*0.45359237:TBX.num('w'),cm=us?TBX.num('h')*2.54:TBX.num('h'),a=TBX.num('age');
 var bmr=10*kg+6.25*cm-5*a+(TBX.$('sex').value==='m'?5:-161),t=bmr*+TBX.$('act').value,r=function(x){return Math.round(x/10)*10};
 TBX.$('out').innerHTML='<div>Maintenance calories (TDEE)</div><div class="big">'+r(t).toLocaleString()+' kcal/day</div><div class="stats"><div class="stat"><b>'+r(bmr).toLocaleString()+'</b><span>BMR (at rest)</span></div><div class="stat"><b>'+r(t-250).toLocaleString()+'</b><span>Mild loss (~0.25 kg / 0.5 lb per week)</span></div><div class="stat"><b>'+r(t-500).toLocaleString()+'</b><span>Loss (~0.5 kg / 1 lb per week)</span></div><div class="stat"><b>'+r(t+300).toLocaleString()+'</b><span>Lean gain</span></div></div>'}
TBX.$('u').onchange=function(){var us=this.value==='us';TBX.$('w').value=us?170:77;TBX.$('h').value=us?70:178;calc()};
TBX.$('tool').addEventListener('input',calc);calc();
""",
content="""
<h2>How many calories do I need?</h2>
<p>Your body burns energy all day just to stay alive — this is your <b>basal metabolic rate (BMR)</b>. Everything you do on top of that, from walking to exercise, raises the total. That total is your <b>total daily energy expenditure (TDEE)</b>: roughly the number of calories you need to maintain your current weight.</p>
<h2>The Mifflin-St Jeor equation</h2>
<p>This calculator uses the Mifflin-St Jeor equation, which research has found to be among the most accurate predictive equations for healthy adults:</p>
<span class="formula">Men: BMR = 10 × kg + 6.25 × cm − 5 × age + 5<br>Women: BMR = 10 × kg + 6.25 × cm − 5 × age − 161</span>
<p>BMR is then multiplied by an activity factor from 1.2 (sedentary) to 1.9 (very active) to estimate TDEE.</p>
<h2>Example</h2>
<p>A 30-year-old man who weighs 170 lb (77.1 kg), is 70 in (177.8 cm) tall and exercises lightly has a BMR of about 1,740 kcal and a TDEE of about <b>2,390 kcal/day</b>.</p>
<h2>Using the results</h2>
<p>A deficit of about 500 calories a day is a commonly cited starting point for losing around 1 lb (0.45 kg) per week, though real-world results vary because metabolism adapts. Very low-calorie diets should only be followed under medical supervision. If you're pregnant, breastfeeding, an athlete, or managing a health condition, ask a doctor or registered dietitian for personalised targets.</p>
""",
faq=[
("How accurate is this?", "Predictive equations are typically within about 10% for most people. Track your weight for a few weeks and adjust."),
("Which activity level should I pick?", "Choose based on your typical week. Most people with desk jobs who exercise a few times a week fit 'Light' or 'Moderate'."),
("Should I eat back exercise calories?", "The activity level already includes typical exercise, so you don't need to add it again."),
]))

# ---------------------------------------------------------------- Pregnancy due date (added 31 Dec 2026)
TOOLS.append(dict(
slug="due-date-calculator", cat="health", icon="🤰", name="Pregnancy Due Date Calculator",
short="Estimated due date and how many weeks pregnant you are, from your last period, conception or IVF transfer.",
keywords=["pregnancy calculator", "how many weeks pregnant am i", "estimated due date", "edd", "naegele's rule", "conception date", "ivf due date", "pregnancy weeks"],
title="Due Date Calculator: When Is My Baby Due?",
meta="Work out your estimated due date and how many weeks pregnant you are from your last period, conception date or IVF transfer, with key pregnancy dates.",
h1="Pregnancy Due Date Calculator",
sub="Find your estimated due date, how far along you are today and the dates of key pregnancy milestones.",
related=["date-difference-calculator", "week-number-calculator", "age-calculator", "bmi-calculator", "calorie-calculator"],
ui=fields(select("m", "Calculate from", [("lmp", "First day of last period"), ("con", "Conception date"), ("ivf5", "IVF transfer (day-5 embryo)"), ("ivf3", "IVF transfer (day-3 embryo)"), ("edd", "Due date I already know")], "lmp"),
          field("d", "First day of last period", "", type="date"),
          field("cy", "Average cycle length (days)", "28", attrs='min="21" max="45"', hint="21 to 45 days. 28 is typical.")) +
   buttons(btn("go", "Calculate due date"), btn("cp", "Copy result", ghost=True)) + RESULT,
js="""
var LBL={lmp:'First day of last period',con:'Conception date',ivf5:'Embryo transfer date',ivf3:'Embryo transfer date',edd:'Your due date'};
function P(v){return new Date(v+'T12:00')}
function ymd(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function add(d,n){var x=new Date(d);x.setDate(x.getDate()+n);return x}
function L(d){return d.toLocaleDateString('en-US',{weekday:'short',year:'numeric',month:'long',day:'numeric'})}
function wd(n){var w=Math.floor(n/7),r=n-w*7;return w+' weeks'+(r?', '+r+' day'+(r>1?'s':''):'')}
var now=new Date();now.setHours(12,0,0,0);TBX.$('d').value=ymd(add(now,-70));
function lab(){var m=TBX.$('m').value;document.querySelector('label[for=d]').textContent=LBL[m];TBX.$('cy').parentNode.style.display=m==='lmp'?'':'none'}
TBX.$('m').onchange=function(){var m=this.value,o={lmp:-70,con:-56,ivf5:-51,ivf3:-53,edd:210};TBX.$('d').value=ymd(add(now,o[m]));lab();calc()};
var txt='';
function calc(){
 var o=TBX.$('out'),m=TBX.$('m').value,v=TBX.$('d').value;if(!v){o.innerHTML='<span class="err">Pick a date.</span>';return}
 var d=P(v),s;if(isNaN(d)){o.innerHTML='<span class="err">Pick a valid date.</span>';return}
 if(m==='lmp'){var c=Math.round(TBX.num('cy'));if(c<21||c>45){o.innerHTML='<span class="err">Cycle length must be between 21 and 45 days.</span>';return}s=add(d,c-28)}
 else if(m==='con')s=add(d,-14);else if(m==='ivf5')s=add(d,-19);else if(m==='ivf3')s=add(d,-17);else s=add(d,-280);
 var due=add(s,280),ga=Math.round((now-s)/864e5),left=Math.round((due-now)/864e5);
 var st;if(ga<0)st='Before the start of pregnancy dating';else if(ga>=294)st='42 weeks or more (post-term)';else st=wd(ga)+' pregnant';
 var tri=ga<0?'—':ga<98?'First trimester':ga<196?'Second trimester':'Third trimester';
 var ms=[[14,'Conception (approximate)'],[97,'End of first trimester (13 weeks, 6 days)'],[140,'Halfway: 20 weeks (anatomy scan is usually at 18–22 weeks)'],[196,'Third trimester begins (28 weeks)'],[259,'Early term (37 weeks)'],[273,'Full term (39 weeks)'],[280,'Estimated due date (40 weeks)'],[287,'Late term (41 weeks)'],[294,'Post-term (42 weeks)']];
 var rows=ms.map(function(x){var dt=add(s,x[0]),p=dt<now;return '<tr'+(p?' style="opacity:.6"':'')+'><td>'+x[1]+'</td><td>'+L(dt)+'</td></tr>'}).join('');
 txt='Estimated due date: '+L(due)+' ('+st+' today)';
 o.innerHTML='<div>Estimated due date</div><div class="big">'+L(due)+'</div>'+
 '<div class="stats"><div class="stat"><b>'+(ga>=0&&ga<294?wd(ga):'—')+'</b><span>How far along today</span></div><div class="stat"><b>'+tri+'</b><span>Trimester</span></div>'+
 '<div class="stat"><b>'+(left>0?TBX.fmt(left,0)+' days':left===0?'Today':'Passed')+'</b><span>Until the due date</span></div><div class="stat"><b>'+L(add(s,259))+' – '+L(add(s,293))+'</b><span>Term window (37 to 41 weeks, 6 days)</span></div></div>'+
 '<div class="scroll" style="max-height:340px"><table class="tbl"><thead><tr><th>Milestone</th><th>Date</th></tr></thead><tbody>'+rows+'</tbody></table></div>'+
 '<div class="note">Weeks are counted from the first day of the last period, even though conception happens about two weeks later. '+(m==='lmp'?'Your cycle length shifts the dates by '+(Math.round(TBX.num('cy'))-28)+' day(s) from a 28-day cycle.':'')+' An early ultrasound dating scan may change the due date your provider uses.</div>';
}
TBX.$('go').onclick=calc;TBX.$('tool').addEventListener('input',calc);TBX.$('cp').onclick=function(){if(txt)TBX.copy(txt)};lab();calc();
""",
content="""
<h2>How to use the due date calculator</h2>
<p>Choose what you know, enter the date and the estimated due date (EDD) appears straight away, along with how many weeks pregnant you are today, your trimester, the days left and a table of key dates.</p>
<ul>
<li><b>First day of last period (LMP):</b> the most common method. Enter the first day of your last menstrual period and, if your cycles are usually longer or shorter than 28 days, your average cycle length.</li>
<li><b>Conception date:</b> if you know when you conceived, for example from ovulation tracking.</li>
<li><b>IVF transfer:</b> enter the embryo transfer date and choose a day-5 (blastocyst) or day-3 embryo. IVF dates are the most precise because the embryo's age is known.</li>
<li><b>Due date I already know:</b> enter the date your doctor or midwife gave you to see how far along you are today and when each milestone falls.</li>
</ul>

<h2>How the due date is calculated</h2>
<p>A pregnancy is dated from the first day of the last period, not from conception. A typical pregnancy lasts 280 days (40 weeks) on that count, which is the rule obstetricians call Naegele's rule:</p>
<span class="formula">Due date = first day of last period + 280 days + (cycle length − 28)</span>
<p>The cycle adjustment matters because ovulation usually comes about 14 days before the next period. With a 32-day cycle you probably ovulated around day 18 rather than day 14, so the due date moves 4 days later. The other methods work back to the same starting point:</p>
<ul>
<li>Conception date + 266 days (38 weeks)</li>
<li>Day-5 embryo transfer + 261 days</li>
<li>Day-3 embryo transfer + 263 days</li>
</ul>

<h2>Worked example</h2>
<p>Your last period started on Wednesday 1 April 2026 and your cycle is 28 days. Adding 280 days gives an estimated due date of <b>Wednesday 6 January 2027</b>. Conception most likely happened around 15 April 2026, the first trimester ends on 7 July 2026, and the third trimester starts on 14 October 2026. Full term, 39 weeks, begins on 30 December 2026.</p>
<p>If the same period started with a 31-day cycle, every date moves 3 days later and the due date becomes 9 January 2027. Choose "First day of last period", enter 2026-04-01 and try both cycle lengths to see the change.</p>

<h2>Trimesters and term</h2>
<ul>
<li><b>First trimester:</b> week 1 to the end of week 13 (13 weeks, 6 days).</li>
<li><b>Second trimester:</b> week 14 to the end of week 27.</li>
<li><b>Third trimester:</b> week 28 until birth.</li>
</ul>
<p>The American College of Obstetricians and Gynecologists (ACOG) describes a birth between 37 weeks and 38 weeks 6 days as <b>early term</b>, 39 weeks to 40 weeks 6 days as <b>full term</b>, 41 weeks to 41 weeks 6 days as <b>late term</b>, and 42 weeks or later as <b>post-term</b>. The calculator shows the dates of each of these for your pregnancy.</p>

<h2>Tips</h2>
<ul>
<li>A due date is an estimate. Only a few percent of babies are born on the exact day, and most arrive within two weeks either side of it.</li>
<li>If you aren't sure when your last period started, or your cycles are irregular, an ultrasound in the first trimester gives a more reliable date. ACOG recommends using the early ultrasound date when it differs from the period-based date by more than a set number of days.</li>
<li>Write down the due date your care team gives you and use the "Due date I already know" option afterwards, so every milestone matches their dating.</li>
<li>To count the days to any other date, such as a planned leave start, use the <a href="/date-difference-calculator/">days between dates calculator</a>. The <a href="/week-number-calculator/">week number calculator</a> shows which calendar week a date falls in, which helps with work rotas and leave forms.</li>
</ul>

<h2>Limitations</h2>
<p>The calculator assumes ovulation about 14 days before the next period. If your luteal phase is longer or shorter, or your cycles vary a lot, the period-based date can be off by a week or more. It can't take account of ultrasound measurements or medical history. It gives general information, not medical advice: your doctor or midwife will confirm your due date. Nothing you enter is saved or sent anywhere, because the calculation runs in your browser.</p>
""",
faq=[
("How is a due date calculated?", "Add 280 days (40 weeks) to the first day of your last period, then add or subtract the difference between your cycle length and 28 days. A last period on 1 April 2026 with a 28-day cycle gives 6 January 2027."),
("How many weeks pregnant am I?", "Count the days from the first day of your last period to today and divide by 7. The calculator shows weeks and days, for example 10 weeks, 0 days, which is 70 days after the period started."),
("Can I calculate my due date from conception?", "Yes. Add 266 days (38 weeks) to the conception date. That gives the same result as the period method, because conception usually happens about two weeks after the period starts."),
("How do I work out an IVF due date?", "Add 261 days to a day-5 (blastocyst) transfer or 263 days to a day-3 transfer. Both count back to the same 280-day dating used for natural pregnancies."),
("Why is my doctor's due date different?", "An early ultrasound measures the baby and can move the due date, especially if your cycles are irregular or you weren't sure of your period date. Use the date your care team gives you."),
]))

# ---------------------------------------------------------------- Macro calculator (added 31 Dec 2026)
TOOLS.append(dict(
slug="macro-calculator", cat="health", icon="🥗", name="Macro Calculator",
short="Daily protein, carbs and fat in grams for your calorie target and goal.",
keywords=["macros", "macronutrient calculator", "protein calculator", "how much protein", "iifym", "carbs fat protein grams", "cutting macros", "bulking macros"],
title="Macro Calculator: Protein, Carbs and Fat in Grams",
meta="Work out your daily macros: grams of protein, carbs and fat for losing, keeping or gaining weight, from your calorie needs, with per-meal amounts.",
h1="Macro Calculator",
sub="Turn your daily calorie needs into grams of protein, carbohydrate and fat for your goal.",
related=["calorie-calculator", "bmi-calculator", "percentage-calculator", "unit-converter"],
ui=fields(select("sex", "Sex", [("m", "Male"), ("f", "Female")], "m"), field("age", "Age", "30"),
          select("u", "Units", [("us", "US (lb, in)"), ("m", "Metric (kg, cm)")], "us"),
          field("w", "Weight (lb)", "170"), field("h", "Height (in)", "70"),
          select("act", "Activity level", [("1.2", "Sedentary (little exercise)"), ("1.375", "Light (1–3 days/week)"), ("1.55", "Moderate (3–5 days/week)"), ("1.725", "Active (6–7 days/week)"), ("1.9", "Very active (physical job + training)")], "1.375"),
          select("g", "Goal", [("-500", "Lose about 1 lb (0.5 kg) a week"), ("-250", "Lose slowly (about 0.5 lb / 0.25 kg a week)"), ("0", "Maintain weight"), ("300", "Gain slowly (lean gain)")], "0"),
          select("p", "Protein", [("1.2", "1.2 g per kg body weight (active adult)"), ("1.6", "1.6 g per kg (regular strength training)"), ("2.0", "2.0 g per kg (high, e.g. while losing weight)"), ("0.8", "0.8 g per kg (adult minimum, RDA)")], "1.6"),
          select("f", "Fat (share of calories)", [("0.25", "25%"), ("0.3", "30%"), ("0.35", "35%"), ("0.2", "20%")], "0.3"),
          select("ml", "Meals per day", [("3", "3"), ("4", "4"), ("5", "5")], "3"),
          field("kc", "Calorie target (optional)", "", hint="Leave empty to use the estimate below.")) +
   buttons(btn("go", "Calculate macros"), btn("cp", "Copy result", ghost=True)) + RESULT,
js="""
function lab(){var us=TBX.$('u').value==='us';document.querySelector('label[for=w]').textContent=us?'Weight (lb)':'Weight (kg)';document.querySelector('label[for=h]').textContent=us?'Height (in)':'Height (cm)'}
TBX.$('u').onchange=function(){var us=this.value==='us';TBX.$('w').value=us?170:77;TBX.$('h').value=us?70:178;lab();calc()};
var txt='';
function calc(){
 var o=TBX.$('out'),us=TBX.$('u').value==='us',kg=us?TBX.num('w')*0.45359237:TBX.num('w'),cm=us?TBX.num('h')*2.54:TBX.num('h'),a=TBX.num('age');
 if(kg<=0||cm<=0||a<=0){o.innerHTML='<span class="err">Enter your age, weight and height.</span>';return}
 var bmr=10*kg+6.25*cm-5*a+(TBX.$('sex').value==='m'?5:-161),tdee=bmr*+TBX.$('act').value,own=TBX.num('kc');
 var cal=own>0?Math.round(own):Math.round((tdee+ +TBX.$('g').value)/10)*10;
 var pg=Math.round(kg*+TBX.$('p').value),fg=Math.round(cal*+TBX.$('f').value/9),cg=Math.round((cal-pg*4-fg*9)/4),n=+TBX.$('ml').value;
 if(cg<0){o.innerHTML='<span class="err">Protein and fat already use more than '+TBX.fmt(cal,0)+' kcal. Lower the protein or fat setting, or raise the calorie target.</span>';return}
 var pc=pg*4/cal*100,fc=fg*9/cal*100,cc=100-pc-fc;
 txt='Daily macros for '+TBX.fmt(cal,0)+' kcal: protein '+pg+' g, carbs '+cg+' g, fat '+fg+' g';
 var low=(TBX.$('sex').value==='f'&&cal<1200)||(TBX.$('sex').value==='m'&&cal<1500);
 o.innerHTML='<div>Daily target</div><div class="big">'+TBX.fmt(cal,0)+' kcal</div>'+
 '<div class="stats"><div class="stat"><b>'+pg+' g</b><span>Protein ('+TBX.fmt(pc,0)+'%)</span></div><div class="stat"><b>'+cg+' g</b><span>Carbohydrate ('+TBX.fmt(cc,0)+'%)</span></div><div class="stat"><b>'+fg+' g</b><span>Fat ('+TBX.fmt(fc,0)+'%)</span></div>'+
 '<div class="stat"><b>'+Math.round(pg/n)+' / '+Math.round(cg/n)+' / '+Math.round(fg/n)+' g</b><span>Per meal over '+n+' meals (P / C / F)</span></div></div>'+
 '<div class="bar" style="display:flex;overflow:hidden"><i style="width:'+pc+'%;background:#A3E635"></i><i style="width:'+cc+'%;background:#fff"></i><i style="width:'+fc+'%;background:#888"></i></div>'+
 '<div class="note">BMR '+TBX.fmt(Math.round(bmr/10)*10,0)+' kcal, maintenance (TDEE) '+TBX.fmt(Math.round(tdee/10)*10,0)+' kcal. Protein '+pg+' g × 4 = '+TBX.fmt(pg*4,0)+' kcal; fat '+fg+' g × 9 = '+TBX.fmt(fg*9,0)+' kcal; carbs fill the rest at 4 kcal per gram.'+(low?' <b>This target is very low. Eating this little should be supervised by a doctor or registered dietitian.</b>':'')+'</div>';
}
TBX.$('go').onclick=calc;TBX.$('tool').addEventListener('input',calc);TBX.$('tool').addEventListener('change',calc);TBX.$('cp').onclick=function(){if(txt)TBX.copy(txt)};lab();calc();
""",
content="""
<h2>How to use the macro calculator</h2>
<p>Enter your sex, age, weight, height and how active you are, then pick a goal. The calculator estimates the calories you burn each day and splits your calorie target into grams of the three macronutrients: <b>protein</b>, <b>carbohydrate</b> and <b>fat</b>. Choose how much protein you want and what share of calories should come from fat, and the carbs fill the rest. The result also shows each macro per meal.</p>
<p>If you already have a calorie target, from the <a href="/calorie-calculator/">calorie calculator</a> or from a dietitian, type it into "Calorie target" and the macros are split from that number instead of the estimate.</p>

<h2>How the macros are worked out</h2>
<p><b>1. Calories.</b> Your resting energy use (BMR) comes from the Mifflin-St Jeor equation:</p>
<span class="formula">Men: BMR = 10 × kg + 6.25 × cm − 5 × age + 5<br>Women: BMR = 10 × kg + 6.25 × cm − 5 × age − 161</span>
<p>BMR times your activity factor (1.2 to 1.9) gives your maintenance calories (TDEE). The goal then subtracts 500 or 250 kcal a day for weight loss or adds 300 kcal for a slow gain, and the target is rounded to the nearest 10 kcal.</p>
<p><b>2. Protein</b> is set per kilogram of body weight, because protein needs scale with body size rather than with calories.</p>
<p><b>3. Fat</b> is a share of the calorie target, then divided by 9 kcal per gram.</p>
<p><b>4. Carbohydrate</b> is whatever calories are left, divided by 4 kcal per gram.</p>

<h2>Worked example</h2>
<p>A 30-year-old man who weighs 170 lb (77.1 kg), is 70 in (177.8 cm) tall and exercises lightly has a BMR of about 1,737 kcal and a maintenance level of about 2,389 kcal, rounded to <b>2,390 kcal</b>. With protein at 1.6 g per kg and fat at 30%:</p>
<ul>
<li>Protein: 77.1 × 1.6 = <b>123 g</b> (492 kcal)</li>
<li>Fat: 2,390 × 30% = 717 kcal ÷ 9 = <b>80 g</b> (720 kcal)</li>
<li>Carbohydrate: (2,390 − 492 − 720) ÷ 4 = <b>295 g</b> (rounded from 294.5)</li>
</ul>
<p>Over three meals that is about 41 g of protein, 98 g of carbs and 27 g of fat per meal. If he picks "Lose about 1 lb a week", the target drops to 1,890 kcal: protein stays at 123 g, fat becomes 63 g and carbs 208 g.</p>

<h2>How much protein, fat and carbohydrate?</h2>
<ul>
<li><b>Protein:</b> the US Recommended Dietary Allowance is 0.8 g per kg of body weight for adults, a minimum to avoid deficiency. The International Society of Sports Nutrition suggests 1.4 to 2.0 g per kg for people who exercise, and higher intakes help keep muscle while losing weight.</li>
<li><b>Fat:</b> the US National Academies' Acceptable Macronutrient Distribution Range for adults is 20 to 35% of calories.</li>
<li><b>Carbohydrate:</b> the same range is 45 to 65% of calories. A high protein setting on a low calorie target can push carbs below that, which is a choice many people make on purpose, but it isn't the general guideline.</li>
</ul>

<h2>Tips</h2>
<ul>
<li>Hit the protein number first, keep fat within the range you chose, and let carbs vary from day to day. Small daily differences even out over a week.</li>
<li>Weigh your weight for two to three weeks. If it moves faster or slower than planned, change the calorie target by 100 to 200 kcal and recalculate.</li>
<li>Food labels list grams of each macro per serving, so tracking apps can add them up for you. One gram of alcohol has about 7 kcal and isn't counted in any of the three macros here.</li>
<li>Check where your weight sits with the <a href="/bmi-calculator/">BMI calculator</a>, and use the <a href="/unit-converter/">unit converter</a> to switch between grams, ounces and pounds.</li>
</ul>

<h2>Limitations</h2>
<p>Calorie equations are estimates and are usually within about 10% for most people. The tool isn't designed for pregnancy, breastfeeding, children and teens, or medical diets such as those for kidney disease or diabetes. Very low calorie targets should only be followed with medical supervision. If you have a health condition, or eating and weight are a source of stress for you, talk to a doctor or registered dietitian rather than following numbers from a calculator. The calculation runs in your browser and nothing you enter is saved.</p>
""",
faq=[
("How do I calculate my macros?", "Estimate your daily calories, set protein in grams per kilogram of body weight, give fat a share of calories (divide by 9 for grams) and fill the rest with carbs (divide by 4). For 2,390 kcal, 77 kg, 1.6 g/kg protein and 30% fat, that is 123 g protein, 80 g fat and 295 g carbs."),
("How much protein do I need a day?", "Adults need at least 0.8 g per kg of body weight. People who train regularly often aim for 1.4 to 2.0 g per kg. For someone weighing 77 kg, 1.6 g per kg is about 123 g a day."),
("What is a good macro ratio for weight loss?", "There's no single best ratio. Calories decide weight loss; keeping protein high (1.6 to 2.0 g per kg) and fat at 20 to 35% of calories helps you keep muscle and stay full while you lose."),
("How many calories are in a gram of protein, carbs and fat?", "Protein and carbohydrate have about 4 kcal per gram and fat about 9 kcal per gram. Alcohol has about 7 kcal per gram."),
]))
