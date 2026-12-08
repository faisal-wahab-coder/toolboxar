from helpers import field, select, fields, buttons, btn, RESULT

TOOLS = []

TOOLS.append(dict(
slug="bmi-calculator", cat="health", icon="⚖️", name="BMI Calculator",
short="Body Mass Index in metric or US units with healthy weight range.",
keywords=["body mass index", "healthy weight", "obesity"],
title="BMI Calculator — Body Mass Index (Metric & US Units) | Toolboxar",
meta="Calculate your Body Mass Index (BMI) in pounds and feet or kilograms and centimeters, see your WHO weight category and the healthy weight range for your height.",
h1="BMI Calculator",
sub="Calculate your Body Mass Index and see the healthy weight range for your height.",
related=["calorie-calculator", "unit-converter", "age-calculator", "percentage-calculator"],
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
related=["bmi-calculator", "unit-converter", "age-calculator", "percentage-calculator"],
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
