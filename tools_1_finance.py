from helpers import field, select, fields, buttons, btn, RESULT
import paycheck_states as _PS

TOOLS = []

# ---------------------------------------------------------------- Mortgage
TOOLS.append(dict(
slug="mortgage-calculator", cat="finance", icon="🏠", name="Mortgage Calculator",
short="Monthly payment with taxes, insurance, PMI and a full amortization schedule.",
keywords=["home loan", "house payment", "piti", "amortization"],
title="Mortgage Calculator with Taxes, PMI & Amortization Schedule | Toolboxar",
meta="Free mortgage calculator: estimate your monthly payment with property tax, home insurance, PMI and HOA, plus an amortization schedule you can download.",
h1="Mortgage Calculator",
sub="Estimate your full monthly house payment (PITI) and see how every payment splits between principal and interest.",
related=["loan-calculator", "refinance-break-even-calculator", "debt-to-income-calculator", "rent-vs-buy-calculator", "compound-interest-calculator"],
ui=fields(
    field("price", "Home price ($)", "400000"),
    field("down", "Down payment ($)", "80000"),
    field("rate", "Interest rate (%)", "6.5"),
    select("years", "Loan term", [("30", "30 years"), ("20", "20 years"), ("15", "15 years"), ("10", "10 years")], "30"),
    field("tax", "Property tax (% per year)", "1.1"),
    field("ins", "Home insurance ($ per year)", "1500"),
    field("pmi", "PMI (% per year)", "0.5", hint="Applied only while down payment is under 20%."),
    field("hoa", "HOA fees ($ per month)", "0"),
) + buttons(btn("go", "Calculate"), btn("csv", "Download schedule (CSV)", True)) + RESULT,
js="""
var last=null;
function calc(){
 var price=TBX.num('price'),down=TBX.num('down'),rate=TBX.num('rate'),yrs=+TBX.$('years').value;
 var P=Math.max(0,price-down),n=yrs*12;
 if(!P){TBX.$('out').innerHTML='<span class="err">Enter a home price larger than the down payment.</span>';return}
 var a=TBX.amort(P,rate,n);last=a;
 var tax=price*TBX.num('tax')/100/12,ins=TBX.num('ins')/12,hoa=TBX.num('hoa');
 var ltv=P/price,pmi=ltv>0.8?P*TBX.num('pmi')/100/12:0;
 var total=a.payment+tax+ins+pmi+hoa;
 var pmiMonths=0;if(pmi){for(var i=0;i<a.rows.length;i++){if(a.rows[i][4]/price<=0.78){pmiMonths=i+1;break}}}
 var yearly='';var y=0,pr=0,it=0;
 a.rows.forEach(function(r,i){pr+=r[2];it+=r[3];if((i+1)%12===0||i===a.rows.length-1){y++;yearly+='<tr><td>Year '+y+'</td><td>'+TBX.money(pr,0)+'</td><td>'+TBX.money(it,0)+'</td><td>'+TBX.money(r[4],0)+'</td></tr>';pr=0;it=0}});
 TBX.$('out').innerHTML='<div>Estimated monthly payment</div><div class="big">'+TBX.money(total)+'</div>'+
 '<div class="stats"><div class="stat"><b>'+TBX.money(a.payment)+'</b><span>Principal & interest</span></div><div class="stat"><b>'+TBX.money(tax)+'</b><span>Property tax</span></div><div class="stat"><b>'+TBX.money(ins)+'</b><span>Insurance</span></div><div class="stat"><b>'+TBX.money(pmi)+'</b><span>PMI'+(pmiMonths?' (≈'+Math.ceil(pmiMonths/12)+' yrs)':'')+'</span></div><div class="stat"><b>'+TBX.money(P,0)+'</b><span>Loan amount</span></div><div class="stat"><b>'+TBX.money(a.interest,0)+'</b><span>Total interest</span></div></div>'+
 '<div class="scroll"><table class="tbl"><thead><tr><th>Year</th><th>Principal</th><th>Interest</th><th>Balance</th></tr></thead><tbody>'+yearly+'</tbody></table></div>';
}
TBX.$('go').onclick=calc;
TBX.$('csv').onclick=function(){if(!last)calc();var rows=[['Month','Payment','Principal','Interest','Balance']].concat(last.rows.map(function(r){return [r[0],r[1].toFixed(2),r[2].toFixed(2),r[3].toFixed(2),r[4].toFixed(2)]}));TBX.download(new Blob([TBX.csv(rows)],{type:'text/csv'}),'amortization-schedule.csv')};
calc();
""",
content="""
<h2>How to use the mortgage calculator</h2>
<ol>
<li>Enter the <b>home price</b> and the <b>down payment</b> you plan to make. The difference is the amount you borrow.</li>
<li>Enter the <b>interest rate</b> from a lender quote and choose the <b>loan term</b>. 30-year and 15-year fixed loans are the most common in the US.</li>
<li>Add <b>property tax</b> (as a yearly percentage of the home's value), <b>homeowners insurance</b>, <b>PMI</b> and any <b>HOA dues</b> to see your true monthly housing cost — often called PITI (principal, interest, taxes and insurance).</li>
<li>Press <b>Calculate</b>. You'll see the monthly breakdown, total interest over the life of the loan and a year-by-year amortization table. Download the full month-by-month schedule as a CSV file to open in Excel or Google Sheets.</li>
</ol>
<h2>The mortgage payment formula</h2>
<p>The principal-and-interest part of a fixed-rate mortgage payment is calculated with the standard amortization formula:</p>
<span class="formula">M = P × r(1 + r)<sup>n</sup> / ((1 + r)<sup>n</sup> − 1)</span>
<p>where <b>P</b> is the loan amount, <b>r</b> is the monthly interest rate (annual rate ÷ 12 ÷ 100) and <b>n</b> is the number of monthly payments (years × 12). Property tax, insurance, PMI and HOA dues are then added on top because most lenders collect them through an escrow account each month.</p>
<h2>Worked example</h2>
<p>Suppose you buy a $400,000 home with $80,000 down (20%). You borrow $320,000 at 6.5% for 30 years. The monthly rate is 0.065 ÷ 12 = 0.0054167 and n = 360. Plugging these into the formula gives a principal-and-interest payment of about <b>$2,023</b>. Add property tax at 1.1% ($367/month) and insurance of $1,500/year ($125/month) and the estimated total is roughly <b>$2,515 per month</b>. Because the down payment is exactly 20%, no PMI is charged. Over 30 years you would pay about $408,000 in interest — more than the amount borrowed — which is why extra payments early in the loan save so much money.</p>
<h2>What is PMI and when does it go away?</h2>
<p>Private mortgage insurance protects the lender when you put less than 20% down on a conventional loan. It typically costs 0.3%–1.5% of the loan amount per year. Under the US Homeowners Protection Act, lenders must automatically cancel PMI once your balance is scheduled to reach 78% of the home's original value, and you can request removal at 80%. The calculator estimates how many years PMI will last based on the amortization schedule.</p>
<h2>Tips to lower your mortgage payment</h2>
<ul>
<li><b>Shop several lenders.</b> Even a 0.25% lower rate saves tens of thousands of dollars over 30 years.</li>
<li><b>Put 20% down</b> if you can, to avoid PMI entirely.</li>
<li><b>Consider a 15-year term.</b> Monthly payments are higher, but rates are usually lower and total interest is often less than half.</li>
<li><b>Check your property tax rate.</b> Rates vary widely by county — from under 0.5% to over 2% a year.</li>
<li><b>Make one extra payment a year.</b> On a typical 30-year loan this can cut 4–5 years off the term.</li>
</ul>
""",
faq=[
("How much house can I afford?", "Many lenders like your total housing payment to stay below about 28% of your gross monthly income and your total debt payments below 36%–43%. Use our <a href='/debt-to-income-calculator/'>debt-to-income calculator</a> to check where you stand."),
("Does this mortgage calculator include closing costs?", "No. Closing costs (usually 2%–5% of the loan) are paid upfront and are not part of the monthly payment. Budget for them separately."),
("Is the result exact?", "It is an estimate. Your lender's actual payment depends on your exact rate, escrow analysis, insurance premium and local tax assessments."),
("What's the difference between APR and interest rate?", "The interest rate determines your monthly payment. APR also includes lender fees and points, so it is a better way to compare the total cost of different loan offers."),
("Can I download the amortization schedule?", "Yes. Click “Download schedule (CSV)” to get every monthly payment with its principal, interest and remaining balance."),
]))

# ---------------------------------------------------------------- Loan
TOOLS.append(dict(
slug="loan-calculator", cat="finance", icon="💵", name="Loan Calculator",
short="Monthly payment, total interest and payoff schedule for any fixed-rate loan.",
keywords=["personal loan", "emi", "installment", "payment calculator"],
title="Loan Calculator — Monthly Payment & Total Interest | Toolboxar",
meta="Calculate the monthly payment, total interest and full amortization schedule for any personal, business or student loan. Free and instant.",
h1="Loan Calculator",
sub="Find your monthly payment and total cost for any fixed-rate personal, business or student loan.",
related=["auto-loan-calculator", "mortgage-calculator", "refinance-break-even-calculator", "car-lease-calculator", "credit-card-payoff-calculator", "debt-payoff-calculator", "currency-converter"],
ui=fields(
    field("amt", "Loan amount ($)", "20000"),
    field("rate", "Interest rate (APR %)", "9"),
    field("term", "Loan term", "5"),
    select("unit", "Term unit", [("12", "Years"), ("1", "Months")], "12"),
    field("extra", "Extra monthly payment ($)", "0"),
) + buttons(btn("go", "Calculate")) + RESULT,
js="""
function calc(){
 var P=TBX.num('amt'),rate=TBX.num('rate'),n=Math.round(TBX.num('term')*+TBX.$('unit').value),extra=TBX.num('extra');
 if(!P||!n){TBX.$('out').innerHTML='<span class="err">Enter a loan amount and term.</span>';return}
 var a=TBX.amort(P,rate,n),r=rate/100/12,bal=P,m=0,int=0;
 while(bal>0.005&&m<1200){var i=bal*r;var pay=Math.min(bal+i,a.payment+extra);int+=i;bal=bal+i-pay;m++}
 var saved=a.interest-int;
 TBX.$('out').innerHTML='<div>Monthly payment</div><div class="big">'+TBX.money(a.payment)+'</div><div class="stats">'+
 '<div class="stat"><b>'+TBX.money(a.total)+'</b><span>Total of '+n+' payments</span></div>'+
 '<div class="stat"><b>'+TBX.money(a.interest)+'</b><span>Total interest</span></div>'+
 (extra?'<div class="stat"><b>'+m+' months</b><span>Payoff with extra payments</span></div><div class="stat"><b>'+TBX.money(saved)+'</b><span>Interest saved</span></div>':'')+
 '</div><div class="bar" title="Principal vs interest"><i style="width:'+(P/a.total*100).toFixed(1)+'%"></i></div><div class="note">Bar shows principal ('+(P/a.total*100).toFixed(0)+'%) vs interest share of total paid.</div>';
}
TBX.$('go').onclick=calc;calc();
""",
content="""
<h2>How the loan calculator works</h2>
<p>Enter how much you want to borrow, the annual interest rate (APR) and how long you have to repay. The calculator uses the standard amortization formula to find a fixed monthly payment that pays the loan off exactly by the end of the term:</p>
<span class="formula">Payment = P × r / (1 − (1 + r)<sup>−n</sup>)</span>
<p>Here <b>P</b> is the principal, <b>r</b> is the monthly rate (APR ÷ 12) and <b>n</b> is the number of months. Each month, interest is charged on the remaining balance and the rest of your payment reduces the principal, so early payments are mostly interest and later payments are mostly principal.</p>
<h2>Example</h2>
<p>A $20,000 personal loan at 9% APR over 5 years (60 months) has a monthly payment of about <b>$415.17</b>. Over the full term you'd pay roughly $24,910, of which about <b>$4,910 is interest</b>. Adding just $100 a month extra pays the loan off about 13 months sooner and saves over $1,000 in interest.</p>
<h2>Using extra payments</h2>
<p>The optional <b>extra monthly payment</b> field shows how much faster you can become debt-free. Extra money goes straight to principal, which reduces the interest charged in every following month. Before paying extra, check that your lender does not charge a prepayment penalty and that the extra amount is applied to principal.</p>
<h2>Which loans does this work for?</h2>
<ul>
<li>Personal loans and debt consolidation loans</li>
<li>Student loans with a fixed rate</li>
<li>Small-business term loans</li>
<li>Any installment loan with equal monthly payments</li>
</ul>
<p>For car loans with trade-ins and sales tax, use the <a href="/auto-loan-calculator/">auto loan calculator</a>. For home loans with taxes and insurance, use the <a href="/mortgage-calculator/">mortgage calculator</a>.</p>
""",
faq=[
("What is a good interest rate on a personal loan?", "Rates depend on your credit score, income and the lender. Borrowers with excellent credit often see single-digit APRs, while fair or poor credit can mean rates above 20%. Always compare several offers."),
("Does APR include fees?", "APR is meant to include most lender fees, such as origination fees, expressed as a yearly rate. If your lender quotes an interest rate plus a separate fee, the APR will be slightly higher."),
("How can I lower my monthly payment?", "Choose a longer term, borrow less, or qualify for a lower rate. Keep in mind that a longer term usually increases the total interest you pay."),
("Is my loan information saved?", "No. Everything is calculated in your browser and nothing you type is sent to our servers."),
]))

# ---------------------------------------------------------------- Auto loan
TOOLS.append(dict(
slug="auto-loan-calculator", cat="finance", icon="🚗", name="Auto Loan Calculator",
short="Car payment with trade-in, down payment and sales tax.",
keywords=["car loan", "car payment", "vehicle finance"],
title="Auto Loan Calculator — Car Payment with Trade-In & Tax | Toolboxar",
meta="Estimate your monthly car payment including sales tax, fees, down payment and trade-in value. See total interest and the full cost of the vehicle.",
h1="Auto Loan Calculator",
sub="Work out your monthly car payment including sales tax, dealer fees, your trade-in and down payment.",
related=["car-lease-calculator", "loan-calculator", "sales-tax-calculator", "debt-to-income-calculator", "salary-to-hourly-calculator", "credit-card-payoff-calculator"],
ui=fields(
    field("price", "Vehicle price ($)", "35000"),
    field("down", "Down payment ($)", "5000"),
    field("trade", "Trade-in value ($)", "0"),
    field("owed", "Amount owed on trade-in ($)", "0"),
    field("taxr", "Sales tax (%)", "7"),
    field("fees", "Title, registration & fees ($)", "800"),
    field("rate", "Interest rate (APR %)", "7"),
    select("months", "Loan term", [("36", "36 months"), ("48", "48 months"), ("60", "60 months"), ("72", "72 months"), ("84", "84 months")], "60"),
) + buttons(btn("go", "Calculate")) + RESULT,
js="""
function calc(){
 var price=TBX.num('price'),down=TBX.num('down'),trade=TBX.num('trade'),owed=TBX.num('owed'),tax=TBX.num('taxr')/100,fees=TBX.num('fees'),rate=TBX.num('rate'),n=+TBX.$('months').value;
 var taxable=Math.max(0,price-trade),salesTax=taxable*tax;
 var P=price+salesTax+fees-down-trade+owed;
 if(P<=0){TBX.$('out').innerHTML='Your down payment and trade-in cover the full price — no loan needed.';return}
 var a=TBX.amort(P,rate,n);
 TBX.$('out').innerHTML='<div>Monthly payment</div><div class="big">'+TBX.money(a.payment)+'</div><div class="stats">'+
 '<div class="stat"><b>'+TBX.money(P)+'</b><span>Amount financed</span></div><div class="stat"><b>'+TBX.money(salesTax)+'</b><span>Sales tax</span></div>'+
 '<div class="stat"><b>'+TBX.money(a.interest)+'</b><span>Total interest</span></div><div class="stat"><b>'+TBX.money(a.total+down)+'</b><span>Total cost (loan + down)</span></div></div>'+
 '<div class="note">Most US states tax only the difference between the price and your trade-in, which this calculator assumes. A few states tax the full price.</div>';
}
TBX.$('go').onclick=calc;calc();
""",
content="""
<h2>How your car payment is calculated</h2>
<p>The amount you finance for a car is more than the sticker price. This calculator starts with the vehicle price, adds <b>sales tax</b> and <b>title, registration and dealer fees</b>, then subtracts your <b>down payment</b> and <b>trade-in value</b>. If you still owe money on your trade-in, that balance (negative equity) is rolled into the new loan. The result is the amount financed, which is then spread over the loan term using the standard amortization formula.</p>
<span class="formula">Amount financed = price + tax + fees − down payment − trade-in + amount owed on trade-in</span>
<h2>Example</h2>
<p>For a $35,000 car with $5,000 down, 7% sales tax, $800 in fees and a 60-month loan at 7% APR, the amount financed is about $33,250 and the monthly payment is roughly <b>$658</b>. You'd pay about $6,250 in interest over five years.</p>
<h2>How long should a car loan be?</h2>
<p>Longer terms (72 or 84 months) lower the monthly payment but cost more interest and increase the risk of owing more than the car is worth. A common rule of thumb is the 20/4/10 rule: put at least 20% down, finance for no more than 4 years, and keep total car costs under 10% of your gross income.</p>
<h2>Ways to save on an auto loan</h2>
<ul>
<li>Get pre-approved by a bank or credit union before visiting the dealer so you can compare offers.</li>
<li>Negotiate the vehicle price separately from the financing and the trade-in.</li>
<li>Watch for add-ons (extended warranties, GAP insurance) rolled into the loan — they add interest too.</li>
<li>Check manufacturer promotional APR deals versus cash rebates; sometimes the rebate saves more.</li>
</ul>
""",
faq=[
("Is sales tax included in my car loan?", "Usually yes — most buyers finance the sales tax along with the vehicle. You can also pay it upfront by increasing your down payment."),
("How does a trade-in reduce my taxes?", "In most US states, sales tax is charged only on the price minus your trade-in value, which can save hundreds of dollars."),
("What credit score do I need for a car loan?", "You can get approved with many scores, but the best rates usually go to borrowers with scores above about 720."),
("Should I choose a 72- or 84-month loan?", "Only if you need the lower payment. You'll pay more interest and may be 'upside down' on the loan for longer."),
]))

# ---------------------------------------------------------------- Compound interest
TOOLS.append(dict(
slug="compound-interest-calculator", cat="finance", icon="📈", name="Compound Interest Calculator",
short="Grow savings with regular contributions and see year-by-year results.",
keywords=["investment", "savings growth", "interest", "future value"],
title="Compound Interest Calculator with Monthly Contributions | Toolboxar",
meta="See how your money grows with compound interest. Add monthly contributions, choose compounding frequency and get a year-by-year growth table.",
h1="Compound Interest Calculator",
sub="See how savings and investments grow over time with compounding and regular contributions.",
related=["inflation-calculator", "retirement-calculator", "loan-calculator", "salary-to-hourly-calculator", "percentage-calculator", "currency-converter"],
ui=fields(
    field("p", "Initial deposit ($)", "10000"),
    field("c", "Monthly contribution ($)", "300"),
    field("r", "Annual interest rate (%)", "7"),
    field("y", "Years", "20"),
    select("f", "Compounding", [("1", "Annually"), ("4", "Quarterly"), ("12", "Monthly"), ("365", "Daily")], "12"),
) + buttons(btn("go", "Calculate")) + RESULT,
js="""
function calc(){
 var p=TBX.num('p'),c=TBX.num('c'),r=TBX.num('r')/100,y=Math.min(100,TBX.num('y')),f=+TBX.$('f').value;
 var bal=p,contrib=p,rows='',mr=Math.pow(1+r/f,f/12)-1;
 for(var yr=1;yr<=y;yr++){for(var m=0;m<12;m++){bal=bal*(1+mr)+c;contrib+=c}
  rows+='<tr><td>Year '+yr+'</td><td>'+TBX.money(contrib,0)+'</td><td>'+TBX.money(bal-contrib,0)+'</td><td>'+TBX.money(bal,0)+'</td></tr>'}
 TBX.$('out').innerHTML='<div>Future value after '+y+' years</div><div class="big">'+TBX.money(bal)+'</div><div class="stats">'+
 '<div class="stat"><b>'+TBX.money(contrib)+'</b><span>Total contributed</span></div><div class="stat"><b>'+TBX.money(bal-contrib)+'</b><span>Interest earned</span></div></div>'+
 '<div class="scroll"><table class="tbl"><thead><tr><th>Year</th><th>Contributed</th><th>Interest</th><th>Balance</th></tr></thead><tbody>'+rows+'</tbody></table></div>';
}
TBX.$('go').onclick=calc;calc();
""",
content="""
<h2>What is compound interest?</h2>
<p>Compound interest is interest earned on both your original money and on the interest it has already earned. Instead of growing in a straight line, your balance grows faster every year — which is why starting early matters so much.</p>
<h2>The compound interest formula</h2>
<span class="formula">A = P(1 + r/n)<sup>nt</sup></span>
<p><b>A</b> is the final amount, <b>P</b> the starting principal, <b>r</b> the annual rate as a decimal, <b>n</b> how many times per year interest compounds and <b>t</b> the number of years. When you add regular monthly contributions, each deposit compounds from the month it is made; the calculator simulates this month by month so the result is exact for your inputs.</p>
<h2>Example</h2>
<p>If you invest $10,000 and add $300 every month at a 7% annual return compounded monthly, after 20 years you'd have roughly <b>$197,000</b>. You contributed $82,000 — the remaining ~$115,000 is growth from compounding.</p>
<h2>The rule of 72</h2>
<p>A quick way to estimate how long money takes to double: divide 72 by the annual rate. At 6%, money doubles in about 12 years; at 9%, about 8 years.</p>
<h2>Things to keep in mind</h2>
<ul>
<li>Investment returns are not guaranteed. Stock market returns vary from year to year.</li>
<li>Inflation reduces what your future balance can buy. Subtracting ~2–3% from your expected return gives a rough “real” return.</li>
<li>Taxes and fees reduce growth. Tax-advantaged accounts such as a 401(k) or IRA can help.</li>
</ul>
""",
faq=[
("How often should interest compound?", "More frequent compounding earns slightly more, but the difference between monthly and daily is small. The rate and the time invested matter far more."),
("What return should I use for stocks?", "Historically, broad US stock indexes have averaged around 7%–10% per year before inflation over long periods, but past results don't guarantee future returns."),
("Does this include taxes?", "No. Results are before taxes and investment fees."),
("What's the difference between APR and APY?", "APR is the simple annual rate. APY includes the effect of compounding, so it's slightly higher whenever interest compounds more than once a year."),
]))

# ---------------------------------------------------------------- Credit card payoff
TOOLS.append(dict(
slug="credit-card-payoff-calculator", cat="finance", icon="💳", name="Credit Card Payoff Calculator",
short="How long to pay off a card and how much interest you'll pay.",
keywords=["credit card", "debt", "payoff", "minimum payment"],
title="Credit Card Payoff Calculator — Months to Debt-Free | Toolboxar",
meta="See how many months it takes to pay off your credit card and how much interest you\'ll pay, or the payment needed to be debt-free by a set date.",
h1="Credit Card Payoff Calculator",
sub="See how long it takes to clear a credit card balance — or what you need to pay to be debt-free by a goal date.",
related=["debt-payoff-calculator", "loan-calculator", "debt-to-income-calculator", "compound-interest-calculator"],
ui=fields(
    field("bal", "Card balance ($)", "5000"),
    field("apr", "Card APR (%)", "22.9"),
    select("mode", "I want to…", [("pay", "Pay a fixed amount each month"), ("goal", "Be debt-free in a set number of months")], "pay"),
    field("val", "Monthly payment ($) or months", "200"),
) + buttons(btn("go", "Calculate")) + RESULT,
js="""
function calc(){
 var b=TBX.num('bal'),r=TBX.num('apr')/100/12,mode=TBX.$('mode').value,v=TBX.num('val'),o=TBX.$('out');
 if(mode==='goal'){var n=Math.max(1,Math.round(v));var pay=r?b*r/(1-Math.pow(1+r,-n)):b/n;
  o.innerHTML='<div>Required monthly payment</div><div class="big">'+TBX.money(pay)+'</div><div class="stats"><div class="stat"><b>'+TBX.money(pay*n-b)+'</b><span>Total interest</span></div><div class="stat"><b>'+n+'</b><span>Months</span></div></div>';return}
 if(v<=b*r){o.innerHTML='<span class="err">A payment of '+TBX.money(v)+' doesn\\'t cover the monthly interest ('+TBX.money(b*r)+'). The balance would never be paid off.</span>';return}
 var m=0,int=0;while(b>0.005&&m<1200){var i=b*r;int+=i;b=b+i-Math.min(v,b+i);m++}
 o.innerHTML='<div>Time to pay off</div><div class="big">'+m+' months <span style="font-size:1rem;font-weight:600">('+(m/12).toFixed(1)+' years)</span></div><div class="stats"><div class="stat"><b>'+TBX.money(int)+'</b><span>Total interest</span></div><div class="stat"><b>'+TBX.money(int+TBX.num('bal'))+'</b><span>Total paid</span></div></div>';
}
TBX.$('mode').onchange=function(){TBX.$('val').value=this.value==='goal'?24:200;calc()};
TBX.$('go').onclick=calc;calc();
""",
content="""
<h2>How credit card interest works</h2>
<p>Credit cards charge interest on your balance using a daily or monthly periodic rate derived from the APR. If you carry a balance from month to month, interest is added to what you owe, and the next month's interest is charged on that larger amount. With typical card APRs above 20%, a balance can grow quickly if you only make minimum payments.</p>
<h2>Two ways to use this calculator</h2>
<ul>
<li><b>Fixed payment:</b> enter what you can pay each month to see how many months it will take and the total interest.</li>
<li><b>Payoff goal:</b> choose how many months you want to be debt-free in, and the calculator shows the payment required.</li>
</ul>
<h2>Example</h2>
<p>A $5,000 balance at 22.9% APR with $200 monthly payments takes about <b>35 months</b> to pay off and costs roughly <b>$1,860 in interest</b>. Raising the payment to $300 cuts payoff to about 21 months and saves around $780.</p>
<h2>Strategies to pay off credit cards faster</h2>
<ul>
<li><b>Pay more than the minimum.</b> Minimum payments are designed to stretch repayment over many years.</li>
<li><b>Balance transfer.</b> A 0% intro APR card can pause interest — watch the transfer fee (often 3%–5%) and the end date.</li>
<li><b>Debt avalanche or snowball.</b> With several cards, use our <a href="/debt-payoff-calculator/">debt payoff planner</a> to compare paying the highest rate first versus the smallest balance first.</li>
<li><b>Stop adding new charges</b> to the card you're paying down.</li>
</ul>
""",
faq=[
("Why does my balance barely go down?", "When most of your payment covers interest, little is left to reduce the principal. Paying even a bit more each month makes a big difference."),
("Does this assume I stop using the card?", "Yes. The calculation assumes no new purchases, fees or rate changes."),
("Is credit card interest compounded daily?", "Many issuers calculate interest daily on the average daily balance. This calculator uses monthly compounding, which gives a very close estimate."),
]))

# ---------------------------------------------------------------- Debt snowball/avalanche
TOOLS.append(dict(
slug="debt-payoff-calculator", cat="finance", icon="❄️", name="Debt Snowball & Avalanche Calculator",
short="Compare snowball vs avalanche and get a debt-free date.",
keywords=["debt snowball", "debt avalanche", "payoff plan"],
title="Debt Snowball vs Avalanche Calculator — Payoff Planner | Toolboxar",
meta="Enter all your debts and compare the debt snowball and debt avalanche methods side by side. See your debt-free date, total interest and payoff order.",
h1="Debt Snowball vs Avalanche Calculator",
sub="List your debts, set a monthly budget and compare the two most popular payoff strategies.",
related=["credit-card-payoff-calculator", "loan-calculator", "debt-to-income-calculator", "compound-interest-calculator"],
ui="""<div id="debts"></div>
<div class="btns"><button class="btn ghost" id="add" type="button">+ Add debt</button></div>
<div class="fields" style="margin-top:14px"><div class="field"><label for="budget">Total monthly payment budget ($)</label><input id="budget" type="number" value="900"></div></div>
<div class="btns"><button class="btn" id="go" type="button">Compare strategies</button></div>
<div class="result" id="out" aria-live="polite"></div>""",
js="""
var D=[['Credit card',4500,24,135],['Car loan',3500,6,250],['Store card',1200,27,40],['Student loan',15000,5.5,170]];
function row(d){var w=document.createElement('div');w.className='fields drow';w.style.marginBottom='10px';
 w.innerHTML='<div class="field"><label>Name</label><input type="text" value="'+d[0]+'"></div><div class="field"><label>Balance ($)</label><input type="number" value="'+d[1]+'"></div><div class="field"><label>APR (%)</label><input type="number" value="'+d[2]+'"></div><div class="field"><label>Minimum ($)</label><input type="number" value="'+d[3]+'"></div>';
 TBX.$('debts').appendChild(w)}
D.forEach(row);TBX.$('add').onclick=function(){row(['Debt',1000,10,25])};
function sim(debts,budget,order){
 debts=debts.map(function(d){return {n:d.n,b:d.b,r:d.r/1200,m:d.m}});var month=0,int=0,orderPaid=[];
 while(debts.some(function(d){return d.b>0.005})&&month<1200){month++;
  debts.forEach(function(d){if(d.b>0){var i=d.b*d.r;d.b+=i;int+=i}});
  var left=budget;debts.forEach(function(d){if(d.b>0){var p=Math.min(d.m,d.b);d.b-=p;left-=p}});
  var act=debts.filter(function(d){return d.b>0.005}).sort(order);
  for(var k=0;k<act.length&&left>0;k++){var p=Math.min(left,act[k].b);act[k].b-=p;left-=p}
  debts.forEach(function(d){if(d.b<=0.005&&orderPaid.indexOf(d.n)<0){d.b=0;orderPaid.push(d.n)}});
 }return {months:month,interest:int,order:orderPaid}}
TBX.$('go').onclick=function(){
 var debts=[].slice.call(document.querySelectorAll('.drow')).map(function(r){var i=r.querySelectorAll('input');return {n:i[0].value,b:+i[1].value||0,r:+i[2].value||0,m:+i[3].value||0}}).filter(function(d){return d.b>0});
 var budget=TBX.num('budget'),mins=debts.reduce(function(s,d){return s+d.m},0);
 if(budget<mins){TBX.$('out').innerHTML='<span class="err">Your budget must be at least the sum of minimum payments ('+TBX.money(mins)+').</span>';return}
 var s=sim(debts,budget,function(a,b){return a.b-b.b}),a=sim(debts,budget,function(a,b){return b.r-a.r});
 function card(t,x){var d=new Date();d.setMonth(d.getMonth()+x.months);return '<div class="stat"><b>'+t+'</b><span>Debt-free in '+x.months+' months ('+d.toLocaleDateString('en-US',{month:'short',year:'numeric'})+')</span><br><span>Interest: '+TBX.money(x.interest)+'</span><br><span>Order: '+x.order.map(TBX.esc).join(' → ')+'</span></div>'}
 var best=a.interest<=s.interest?'Avalanche saves '+TBX.money(s.interest-a.interest)+' in interest.':'Snowball saves '+TBX.money(a.interest-s.interest)+' in interest.';
 TBX.$('out').innerHTML='<div class="big" style="font-size:1.4rem">'+best+'</div><div class="stats">'+card('❄️ Snowball (smallest balance first)',s)+card('🏔️ Avalanche (highest APR first)',a)+'</div>';
};
TBX.$('go').click();
""",
content="""
<h2>Debt snowball vs debt avalanche</h2>
<p>Both strategies have you pay the minimum on every debt and put all remaining money toward one “focus” debt. When that debt is gone, its payment rolls into the next one — so your payoff power grows like a snowball.</p>
<ul>
<li><b>Debt snowball</b> targets the <b>smallest balance first</b>. You clear individual debts quickly, which many people find motivating.</li>
<li><b>Debt avalanche</b> targets the <b>highest interest rate first</b>. Mathematically it almost always costs less interest and finishes as fast or faster.</li>
</ul>
<h2>How to use the planner</h2>
<ol>
<li>Enter each debt's name, current balance, APR and minimum monthly payment. Add as many rows as you need.</li>
<li>Enter the total amount you can put toward debt each month. It must be at least the sum of your minimums.</li>
<li>Click <b>Compare strategies</b> to see the debt-free date, total interest and the order debts are paid off under each method.</li>
</ol>
<h2>Which method should you choose?</h2>
<p>If the interest savings from the avalanche are small, the snowball's quick wins may help you stay on track. If the difference is large — common when you have a high-APR credit card with a big balance — the avalanche is usually worth it. The best plan is the one you'll actually stick with.</p>
<h2>How the simulation works</h2>
<p>Each month the calculator adds interest to every balance (APR ÷ 12), pays each minimum, then applies any leftover budget to the focus debt according to the chosen ordering. It repeats until every balance is zero.</p>
""",
faq=[
("Is the snowball method a bad idea?", "No. It often costs a little more interest, but research and experience suggest the early wins help many people stay motivated."),
("What if my budget only covers the minimums?", "Then both methods give the same result. Even a small amount above the minimums speeds things up noticeably."),
("Should I include my mortgage?", "Usually not. Most people focus on consumer debts like credit cards, personal loans and car loans first."),
]))

# ---------------------------------------------------------------- DTI
TOOLS.append(dict(
slug="debt-to-income-calculator", cat="finance", icon="⚖️", name="Debt-to-Income (DTI) Calculator",
short="Calculate your front-end and back-end DTI ratio for loan approval.",
keywords=["dti", "mortgage qualify", "debt ratio"],
title="Debt-to-Income Ratio Calculator (DTI) for Mortgages | Toolboxar",
meta="Calculate your debt-to-income ratio, see front-end and back-end DTI, and understand what lenders look for when approving a mortgage or loan.",
h1="Debt-to-Income Ratio Calculator",
sub="Lenders use DTI to decide how much you can borrow. Find yours in seconds.",
related=["paycheck-calculator", "tax-refund-calculator", "mortgage-calculator", "refinance-break-even-calculator", "rent-vs-buy-calculator", "loan-calculator", "salary-to-hourly-calculator", "car-lease-calculator"],
ui=fields(
    field("inc", "Gross monthly income ($)", "7000", hint="Before taxes."),
    field("house", "Rent or mortgage payment ($)", "1800"),
    field("car", "Car loan payments ($)", "400"),
    field("student", "Student loan payments ($)", "250"),
    field("cards", "Credit card minimums ($)", "120"),
    field("other", "Other debt payments ($)", "0"),
) + buttons(btn("go", "Calculate DTI")) + RESULT,
js="""
function calc(){
 var inc=TBX.num('inc');if(!inc){TBX.$('out').innerHTML='<span class="err">Enter your gross monthly income.</span>';return}
 var h=TBX.num('house'),debt=h+TBX.num('car')+TBX.num('student')+TBX.num('cards')+TBX.num('other');
 var back=debt/inc*100,front=h/inc*100;
 var verdict=back<=36?['Healthy','var(--ok)']:back<=43?['Manageable — most lenders still approve','var(--warn)']:back<=50?['High — limited loan options','var(--warn)']:['Very high — likely to be declined','var(--err)'];
 TBX.$('out').innerHTML='<div>Back-end DTI (all debts)</div><div class="big">'+back.toFixed(1)+'%</div><div style="color:'+verdict[1]+';font-weight:700">'+verdict[0]+'</div><div class="stats"><div class="stat"><b>'+front.toFixed(1)+'%</b><span>Front-end DTI (housing only)</span></div><div class="stat"><b>'+TBX.money(debt)+'</b><span>Monthly debt payments</span></div><div class="stat"><b>'+TBX.money(Math.max(0,inc*0.36-debt))+'</b><span>Room before 36%</span></div></div>';
}
TBX.$('go').onclick=calc;calc();
""",
content="""
<h2>What is debt-to-income ratio?</h2>
<p>Your debt-to-income ratio (DTI) is the share of your gross monthly income that goes to debt payments. Mortgage lenders, car lenders and personal-loan companies use it to judge whether you can comfortably take on a new payment.</p>
<span class="formula">DTI = total monthly debt payments ÷ gross monthly income × 100</span>
<h2>Front-end vs back-end DTI</h2>
<ul>
<li><b>Front-end DTI</b> includes only housing costs (rent or mortgage, including taxes and insurance). Many lenders prefer it at or below 28%.</li>
<li><b>Back-end DTI</b> includes housing plus all other debt payments — car loans, student loans, credit card minimums, personal loans and child support. A common target is 36% or less; many conventional mortgage programs allow up to about 43%–50% with strong credit or reserves.</li>
</ul>
<h2>Example</h2>
<p>With $7,000 gross monthly income, an $1,800 rent payment, a $400 car payment, $250 in student loans and $120 in card minimums, total debts are $2,570. Back-end DTI is 2,570 ÷ 7,000 = <b>36.7%</b> and front-end DTI is 25.7%.</p>
<h2>What isn't included</h2>
<p>Utilities, groceries, phone bills, insurance (other than homeowners insurance in escrow) and other living expenses are not counted as debts for DTI purposes.</p>
<h2>How to lower your DTI</h2>
<ul><li>Pay down revolving balances to reduce credit card minimums.</li><li>Avoid taking on new loans before applying for a mortgage.</li><li>Increase documented income, for example by including a co-borrower.</li></ul>
""",
faq=[
("What DTI do I need to buy a house?", "Many lenders look for a back-end DTI of 43% or lower, though some loan programs allow higher ratios with strong credit or cash reserves."),
("Is DTI based on gross or net income?", "Gross income — what you earn before taxes and deductions."),
("Does DTI affect my credit score?", "No. Your income isn't part of your credit report, but the debts that make up DTI do influence your score through utilization and payment history."),
]))

# ---------------------------------------------------------------- Rent vs buy
TOOLS.append(dict(
slug="rent-vs-buy-calculator", cat="finance", icon="🔑", name="Rent vs Buy Calculator",
short="Compare the long-term cost of renting versus buying a home.",
keywords=["rent or buy", "housing decision", "home buying"],
title="Rent vs Buy Calculator — Is It Better to Rent or Buy? | Toolboxar",
meta="Compare the true cost of renting versus buying a home over time, including appreciation, mortgage interest, taxes, maintenance and investment returns.",
h1="Rent vs Buy Calculator",
sub="Compare your net worth after renting versus buying over the number of years you plan to stay.",
related=["mortgage-calculator", "refinance-break-even-calculator", "debt-to-income-calculator", "compound-interest-calculator", "retirement-calculator"],
ui=fields(
    field("price", "Home price ($)", "400000"), field("down", "Down payment (%)", "20"), field("rate", "Mortgage rate (%)", "6.5"),
    field("years", "Years you'll stay", "7"), field("app", "Home appreciation (%/yr)", "3"), field("tax", "Property tax (%/yr)", "1.1"),
    field("maint", "Maintenance & insurance (%/yr)", "1.5"), field("buyc", "Buying costs (% of price)", "3"), field("sellc", "Selling costs (% of price)", "6"),
    field("rent", "Monthly rent ($)", "2200"), field("rentinc", "Rent increase (%/yr)", "3"), field("inv", "Investment return (%/yr)", "6"),
) + buttons(btn("go", "Compare")) + RESULT,
js="""
function calc(){
 var price=TBX.num('price'),dp=TBX.num('down')/100*price,rate=TBX.num('rate'),Y=Math.max(1,Math.round(TBX.num('years'))),app=TBX.num('app')/100,tax=TBX.num('tax')/100,mt=TBX.num('maint')/100,buyc=TBX.num('buyc')/100*price,sellc=TBX.num('sellc')/100,rent=TBX.num('rent'),ri=TBX.num('rentinc')/100,inv=TBX.num('inv')/100/12;
 var P=price-dp,a=TBX.amort(P,rate,360),bal=P,val=price,renterInv=dp+buyc,buyerInv=0,rentPaid=0,ownCost=0,r=rate/1200;
 for(var m=1;m<=Y*12;m++){
  var i=bal*r;bal-=(a.payment-i);
  var own=a.payment+val*(tax+mt)/12;ownCost+=own;
  var curRent=rent*Math.pow(1+ri,Math.floor((m-1)/12));rentPaid+=curRent;
  renterInv=renterInv*(1+inv)+Math.max(0,own-curRent);
  buyerInv=buyerInv*(1+inv)+Math.max(0,curRent-own);
  if(m%12===0)val*=1+app;
 }
 var buyerNW=val*(1-sellc)-bal+buyerInv,renterNW=renterInv,diff=buyerNW-renterNW;
 TBX.$('out').innerHTML='<div>After '+Y+' years, '+(diff>=0?'<b>buying</b>':'<b>renting</b>')+' leaves you ahead by</div><div class="big">'+TBX.money(Math.abs(diff),0)+'</div><div class="stats"><div class="stat"><b>'+TBX.money(buyerNW,0)+'</b><span>Net worth if you buy</span></div><div class="stat"><b>'+TBX.money(renterNW,0)+'</b><span>Net worth if you rent & invest</span></div><div class="stat"><b>'+TBX.money(ownCost,0)+'</b><span>Total owner payments</span></div><div class="stat"><b>'+TBX.money(rentPaid,0)+'</b><span>Total rent paid</span></div></div>';
}
TBX.$('go').onclick=calc;calc();
""",
content="""
<h2>How this rent vs buy comparison works</h2>
<p>Comparing rent to a mortgage payment alone is misleading. Buyers build equity and may benefit from appreciation, but they also pay property tax, maintenance, insurance and large transaction costs. Renters avoid those costs and can invest the money they would have used for a down payment. This calculator compares your <b>net worth</b> under both choices after the number of years you expect to stay.</p>
<h2>What's included</h2>
<ul>
<li><b>Buying:</b> down payment, closing costs, mortgage payments, property tax, maintenance and insurance, home appreciation and selling costs when you move.</li>
<li><b>Renting:</b> rent with yearly increases, and investing the down payment, closing costs and any monthly savings at your chosen return.</li>
<li>Whichever option has lower monthly costs invests the difference each month, so the comparison is fair.</li>
</ul>
<h2>Why the time horizon matters most</h2>
<p>Buying and selling a home costs roughly 8%–10% of the price in fees and commissions. If you move within a few years, those costs usually outweigh equity growth, so renting often wins. The longer you stay, the more buying tends to come out ahead — especially in areas with steady appreciation.</p>
<h2>Limitations</h2>
<p>This is a simplified model. It does not include mortgage interest tax deductions, capital gains taxes, PMI, HOA fees or the non-financial benefits of owning or renting. Use it as a starting point for your decision.</p>
""",
faq=[
("What is the break-even point for buying?", "It's the number of years after which buying produces a higher net worth than renting. Try changing the “Years you'll stay” value to find it."),
("What investment return should I use?", "Use a conservative long-term figure you'd realistically earn, such as 5%–7% for a diversified portfolio."),
("Does home appreciation always happen?", "No. Prices can fall, especially in the short term. Try a lower appreciation rate to stress-test your decision."),
]))

# ---------------------------------------------------------------- Salary <-> hourly
TOOLS.append(dict(
slug="salary-to-hourly-calculator", cat="finance", icon="⏱️", name="Salary to Hourly Calculator",
short="Convert annual salary to hourly, weekly and monthly pay — and back.",
keywords=["hourly wage", "annual salary", "pay converter", "wage"],
title="Salary to Hourly Calculator — Hourly to Salary Converter | Toolboxar",
meta="Convert an annual salary to an hourly wage, or an hourly rate to yearly, monthly, biweekly and weekly pay. Adjust hours per week and paid weeks per year.",
h1="Salary to Hourly Calculator",
sub="Convert between hourly, daily, weekly, biweekly, monthly and annual pay.",
related=["paycheck-calculator", "tax-refund-calculator", "time-card-calculator", "debt-to-income-calculator", "sales-tax-calculator", "percentage-calculator", "compound-interest-calculator", "currency-converter"],
ui=fields(
    field("amt", "Pay amount ($)", "60000"),
    select("per", "Per", [("hour", "Hour"), ("day", "Day"), ("week", "Week"), ("biweek", "2 weeks"), ("month", "Month"), ("year", "Year")], "year"),
    field("hpw", "Hours per week", "40"),
    field("wpy", "Weeks worked per year", "52"),
) + buttons(btn("go", "Convert")) + RESULT,
js="""
function calc(){
 var a=TBX.num('amt'),per=TBX.$('per').value,h=TBX.num('hpw')||40,w=TBX.num('wpy')||52;
 var mult={hour:h*w,day:5*w,week:w,biweek:w/2,month:12,year:1};var yr=a*mult[per];
 var rows=[['Hourly',yr/(h*w)],['Daily (5-day week)',yr/(5*w)],['Weekly',yr/w],['Biweekly',yr/w*2],['Semi-monthly',yr/24],['Monthly',yr/12],['Annual',yr]];
 TBX.$('out').innerHTML='<div class="stats">'+rows.map(function(r){return '<div class="stat"><b>'+TBX.money(r[1])+'</b><span>'+r[0]+'</span></div>'}).join('')+'</div>';
}
['amt','per','hpw','wpy'].forEach(function(id){TBX.$(id).addEventListener('input',calc)});TBX.$('go').onclick=calc;calc();
""",
content="""
<h2>How to convert salary to hourly pay</h2>
<p>To turn an annual salary into an hourly rate, divide it by the number of hours you work in a year. With a standard 40-hour week and 52 paid weeks, that's 2,080 hours.</p>
<span class="formula">Hourly rate = annual salary ÷ (hours per week × weeks per year)</span>
<p>To go the other way, multiply: an hourly wage × 40 × 52 gives the annual equivalent. A quick shortcut is that $1 per hour ≈ $2,000 per year for full-time work.</p>
<h2>Examples</h2>
<ul>
<li>$60,000 per year ÷ 2,080 hours = <b>$28.85 per hour</b>.</li>
<li>$25 per hour × 2,080 = <b>$52,000 per year</b>, or about $4,333 per month.</li>
<li>$100,000 per year = about <b>$48.08 per hour</b>.</li>
</ul>
<h2>Biweekly vs semi-monthly pay</h2>
<p>Biweekly pay means every two weeks — 26 paychecks a year. Semi-monthly means twice a month — 24 paychecks. On the same salary, a biweekly check is slightly smaller, but you get two “extra” paychecks a year.</p>
<h2>Gross vs take-home pay</h2>
<p>These figures are <b>gross</b> pay, before federal and state income taxes, Social Security, Medicare, retirement contributions and insurance premiums. Take-home pay is typically 20%–35% lower depending on where you live and your deductions.</p>
<h2>Comparing job offers</h2>
<p>When comparing an hourly job to a salaried one, adjust the weeks-per-year field for unpaid time off, and remember to value benefits like health insurance, retirement matching and paid leave, which can be worth 20%–30% of salary.</p>
""",
faq=[
("How many work hours are in a year?", "A full-time schedule of 40 hours a week for 52 weeks is 2,080 hours. Subtract unpaid holidays or vacation if they apply to you."),
("Is $20 an hour good?", "$20 an hour is about $41,600 a year full-time. Whether it's good depends on your location's cost of living."),
("Does this include overtime?", "No. For overtime, add the extra hours at 1.5× your hourly rate separately."),
]))

# ---------------------------------------------------------------- Retirement
TOOLS.append(dict(
slug="retirement-calculator", cat="finance", icon="🏖️", name="Retirement / 401(k) Calculator",
short="Project your retirement savings and see if you're on track.",
keywords=["401k", "ira", "retirement savings", "nest egg"],
title="Retirement Calculator & 401(k) Growth Projection | Toolboxar",
meta="Project your 401(k) or retirement savings at retirement age, including employer match, salary growth and returns, and estimate sustainable yearly income.",
h1="Retirement & 401(k) Calculator",
sub="Project your savings at retirement and the yearly income they could support.",
related=["inflation-calculator", "tax-refund-calculator", "paycheck-calculator", "compound-interest-calculator", "salary-to-hourly-calculator", "rent-vs-buy-calculator", "loan-calculator"],
ui=fields(
    field("age", "Current age", "30"), field("ret", "Retirement age", "65"), field("bal", "Current savings ($)", "25000"),
    field("sal", "Annual salary ($)", "70000"), field("pct", "Your contribution (% of salary)", "10"), field("match", "Employer match (% of salary)", "4"),
    field("raise", "Salary growth (%/yr)", "2.5"), field("ret_r", "Return before retirement (%/yr)", "7"), field("wd", "Withdrawal rate in retirement (%)", "4"),
) + buttons(btn("go", "Project")) + RESULT,
js="""
function calc(){
 var age=TBX.num('age'),ra=TBX.num('ret'),bal=TBX.num('bal'),sal=TBX.num('sal'),pct=(TBX.num('pct')+TBX.num('match'))/100,g=TBX.num('raise')/100,r=TBX.num('ret_r')/100,wd=TBX.num('wd')/100;
 var yrs=Math.max(0,Math.round(ra-age)),contrib=0;
 for(var y=0;y<yrs;y++){var c=sal*pct;contrib+=c;bal=bal*(1+r)+c;sal*=1+g}
 var infl=Math.pow(1.025,yrs);
 TBX.$('out').innerHTML='<div>Projected savings at age '+ra+'</div><div class="big">'+TBX.money(bal,0)+'</div><div class="stats"><div class="stat"><b>'+TBX.money(bal*wd,0)+'/yr</b><span>Income at '+(wd*100).toFixed(1)+'% withdrawal</span></div><div class="stat"><b>'+TBX.money(bal/infl,0)+'</b><span>In today\\'s dollars (2.5% inflation)</span></div><div class="stat"><b>'+TBX.money(contrib,0)+'</b><span>Total contributions</span></div></div>';
}
TBX.$('go').onclick=calc;calc();
""",
content="""
<h2>How this retirement calculator works</h2>
<p>Each year until retirement, the calculator adds your contribution and your employer's match (as a percentage of salary), grows the balance by your expected return, and raises your salary by the growth rate you choose. The result is your projected nest egg at retirement, shown both in future dollars and in today's dollars after inflation.</p>
<h2>The 4% rule</h2>
<p>The “4% rule” comes from research on historical US market returns. It suggests that withdrawing about 4% of your savings in the first year of retirement, then adjusting for inflation, has historically lasted around 30 years in most periods. A $1,000,000 portfolio would support about $40,000 a year. Many planners now suggest 3.5%–4% for longer or more cautious retirements.</p>
<h2>Example</h2>
<p>A 30-year-old with $25,000 saved, earning $70,000, contributing 10% with a 4% employer match, 2.5% raises and a 7% return would have roughly <b>$2.1 million</b> at 65 — about $875,000 in today's dollars.</p>
<h2>2026 contribution basics</h2>
<p>401(k) and IRA contribution limits are set by the IRS and change most years, with extra “catch-up” amounts allowed from age 50. Check the current limits on IRS.gov before setting your contribution rate. Always contribute at least enough to get your full employer match — it's an immediate return on your money.</p>
<h2>Limitations</h2>
<p>Returns are assumed to be steady each year, which real markets are not. Taxes, fees and Social Security are not included. Treat the result as a planning estimate and consider speaking with a fiduciary financial advisor.</p>
""",
faq=[
("How much do I need to retire?", "A common rule of thumb is 25 times your expected annual spending in retirement (the inverse of the 4% rule)."),
("What return should I assume?", "Many planners use 5%–7% for a diversified stock-heavy portfolio before inflation, and lower figures closer to retirement."),
("Does this include Social Security?", "No. Social Security benefits would add to the income shown. You can estimate yours at ssa.gov."),
]))

# ---------------------------------------------------------------- Refinance break-even
TOOLS.append(dict(
slug="refinance-break-even-calculator", cat="finance", icon="🔁", name="Refinance Break-Even Calculator",
short="How many months until a lower mortgage rate pays back the closing costs.",
keywords=["refinance", "refi", "mortgage refinance", "closing costs", "break even"],
title="Refinance Break-Even Calculator: Is It Worth It? | Toolboxar",
meta="Find out how many months it takes for a mortgage refinance to pay back its closing costs, your new monthly payment, and the lifetime savings or extra cost.",
h1="Refinance Break-Even Calculator",
sub="Compare your current mortgage with a new loan and see when the monthly savings cover the cost of refinancing.",
related=["mortgage-calculator", "loan-calculator", "rent-vs-buy-calculator", "debt-to-income-calculator", "compound-interest-calculator"],
ui=fields(
    field("bal", "Current loan balance ($)", "300000"),
    field("cur", "Current interest rate (%)", "7.25"),
    field("left", "Years left on current loan", "27"),
    field("new", "New interest rate (%)", "6"),
    select("term", "New loan term", [("30", "30 years"), ("25", "25 years"), ("20", "20 years"), ("15", "15 years"), ("10", "10 years")], "30"),
    field("cc", "Closing costs and points ($)", "6000"),
    select("roll", "How you pay closing costs", [("0", "Pay upfront in cash"), ("1", "Add them to the new loan")], "0"),
) + buttons(btn("go", "Calculate")) + RESULT,
js="""
function calc(){
 var B=TBX.num('bal'),cur=TBX.num('cur'),left=Math.round(TBX.num('left')*12),nw=TBX.num('new'),n=+TBX.$('term').value*12,cc=TBX.num('cc'),roll=TBX.$('roll').value==='1';
 if(!B||!left){TBX.$('out').innerHTML='<span class="err">Enter your loan balance and the years left on it.</span>';return}
 var a=TBX.amort(B,cur,left),b=TBX.amort(B+(roll?cc:0),nw,n);
 var save=a.payment-b.payment,curTotal=a.payment*left,newTotal=b.payment*n+(roll?0:cc),net=curTotal-newTotal;
 var big,label;
 if(save<=0){label='Break-even point';big='Never';}
 else{var m=cc/save;label='Break-even point';big=cc?(m<1?'Under 1 month':TBX.fmt(m,1)+' months'):'Immediate';}
 var yrs=save>0&&cc?Math.floor(Math.ceil(cc/save)/12):0,mo=save>0&&cc?Math.ceil(cc/save)%12:0;
 var ext=(n-left)/12;
 TBX.$('out').innerHTML='<div>'+label+'</div><div class="big">'+big+'</div>'+
 (save>0&&cc?'<div class="note" style="margin-top:6px">You recover the closing costs in month '+Math.ceil(cc/save)+(yrs?' (about '+yrs+' yr '+mo+' mo)':'')+'. Stay in the home longer than that and the refinance pays off monthly.</div>':'')+
 (save<=0?'<div class="note" style="margin-top:6px">The new payment is not lower than your current one, so the closing costs are never paid back through monthly savings.</div>':'')+
 '<div class="stats"><div class="stat"><b>'+TBX.money(a.payment)+'</b><span>Current monthly payment</span></div>'+
 '<div class="stat"><b>'+TBX.money(b.payment)+'</b><span>New monthly payment</span></div>'+
 '<div class="stat"><b>'+TBX.money(save)+'</b><span>Monthly '+(save>=0?'savings':'increase')+'</span></div>'+
 '<div class="stat"><b>'+TBX.money(curTotal-B,0)+'</b><span>Interest left on current loan</span></div>'+
 '<div class="stat"><b>'+TBX.money(b.interest+(roll?cc:0),0)+'</b><span>Interest on new loan'+(roll?' (incl. financed costs)':'')+'</span></div>'+
 '<div class="stat"><b>'+TBX.money(Math.abs(net),0)+'</b><span>Lifetime '+(net>=0?'savings':'extra cost')+' if kept to payoff</span></div></div>'+
 (ext>0?'<div class="note">The new loan runs '+TBX.fmt(ext,1)+' years longer than your current one. Part of the lower payment comes from stretching the term, not only from the lower rate.</div>':'');
}
TBX.$('go').onclick=calc;calc();
""",
content="""
<h2>How to use the refinance break-even calculator</h2>
<ol>
<li>Enter your <b>current loan balance</b>, your <b>current interest rate</b> and the <b>years left</b> on the mortgage. You'll find all three on your latest mortgage statement.</li>
<li>Enter the <b>new rate</b> and <b>term</b> from a lender's quote (the Loan Estimate form lists both).</li>
<li>Add the <b>closing costs</b>: lender fees, appraisal, title insurance, recording fees and any discount points. Leave out prepaid items such as escrow deposits, which you would pay with either loan.</li>
<li>Choose whether you will <b>pay the costs in cash</b> or <b>add them to the new loan</b>, then press <b>Calculate</b>.</li>
</ol>
<p>The big number is the break-even point: how many months of lower payments it takes to earn back what the refinance cost. Below it you'll see both monthly payments, the interest still to come on each loan and the lifetime difference if you kept the new loan until it was paid off.</p>

<h2>The break-even formula</h2>
<span class="formula">Break-even (months) = closing costs ÷ (current payment − new payment)</span>
<p>Both payments are principal and interest only, worked out with the standard amortization formula, Payment = P × r / (1 − (1 + r)<sup>−n</sup>), where P is the balance, r the monthly rate and n the number of months left. Your current payment is calculated from the balance and years left, which gives the same figure as your statement if your rate has not changed. Property tax and insurance are left out because they stay the same after a refinance.</p>
<p>If you add the closing costs to the new loan, the new payment is calculated on the larger balance, so the monthly savings shrink a little. The calculator still divides the closing costs by those smaller savings, because you are paying the costs either way, just spread out with interest.</p>

<h2>Worked example</h2>
<p>You owe <b>$300,000</b> at <b>7.25%</b> with <b>27 years</b> left. Your principal-and-interest payment is <b>$2,112.58</b>. A lender offers <b>6%</b> on a new 30-year loan with <b>$6,000</b> in closing costs, paid in cash.</p>
<ul>
<li>New payment: <b>$1,798.65</b> a month.</li>
<li>Monthly savings: $2,112.58 − $1,798.65 = <b>$313.93</b>.</li>
<li>Break-even: $6,000 ÷ $313.93 = <b>19.1 months</b>, so the refinance has paid for itself in month 20.</li>
<li>Kept to payoff, you'd pay $684,477 in total on the current loan against $647,515 plus $6,000 of costs on the new one: about <b>$30,962</b> less overall.</li>
</ul>
<p>Notice the new loan runs three years longer than the old one. If you choose a 25-year term instead, the payment is higher but the lifetime savings are larger, because you are not paying interest for those extra years. Try both terms in the calculator to see the trade-off.</p>
<p>If you add the $6,000 to the loan instead, the new payment is $1,834.62, the savings fall to $277.96 a month and the break-even moves out to about 21.6 months.</p>

<h2>When refinancing usually makes sense</h2>
<ul>
<li><b>You'll stay past the break-even point.</b> If you might sell or move in two years and the break-even is three, the refinance loses money even at a lower rate.</li>
<li><b>The rate drop is meaningful.</b> A cut of 0.5 to 1 percentage point or more is often needed before fixed closing costs are worth paying, but a large balance can justify a smaller drop. Let the break-even number decide, not a rule of thumb.</li>
<li><b>You don't reset the clock more than you need to.</b> Taking a fresh 30-year loan when you have 22 years left lowers the payment but can raise total interest. Matching the new term to your remaining years, or paying a little extra each month, keeps you on track.</li>
<li><b>Your credit and equity are strong.</b> The best quotes go to borrowers with good scores and at least 20% equity. Below 20% equity, a new loan may carry mortgage insurance, which you should add to the new payment yourself.</li>
</ul>

<h2>Tips before you refinance</h2>
<ul>
<li><b>Get at least three Loan Estimates</b> on the same day. Fees vary a lot between lenders even when the rate is the same.</li>
<li><b>Check what points buy.</b> One point costs 1% of the loan. Enter the points in closing costs and see whether the lower rate pays back faster than a no-points offer.</li>
<li><b>Be careful with "no-closing-cost" offers.</b> The costs are usually paid through a higher rate. Compare them by entering $0 costs and the higher rate.</li>
<li><b>Ask about prepayment penalties</b> on your current loan. They are rare on US home loans today, but a penalty would add to your costs.</li>
</ul>

<h2>Limitations</h2>
<p>This is a fixed-rate comparison. It does not model cash-out refinances, adjustable rates, mortgage insurance, tax effects or what you could earn by investing the closing costs instead. Use the results to compare offers, then confirm the figures with your lender's Loan Estimate and Closing Disclosure.</p>
""",
faq=[
("What is a good break-even point for a refinance?", "There is no fixed number. What matters is that the break-even point comes well before you expect to sell, move or refinance again. Many homeowners look for two to three years or less, because plans can change."),
("Should I include discount points in closing costs?", "Yes. Points are an upfront cost you pay to get the lower rate, so they belong in the closing costs. Leave out escrow deposits and prepaid interest, which you would pay with either loan."),
("Does a longer new term make the break-even look better than it is?", "It can. Stretching the term lowers the monthly payment, which shortens the break-even, but you may pay more interest overall. Check the lifetime figure and the note about the longer term before deciding."),
("Is it better to pay closing costs upfront or add them to the loan?", "Paying in cash keeps the balance and monthly payment lower. Adding the costs to the loan saves cash today but you pay interest on them for the life of the loan. The calculator shows both."),
("Can I use this for a cash-out refinance?", "Not directly. A cash-out refinance raises the balance, so the payment comparison mixes the new cash with the rate change. Use the mortgage calculator for the new loan instead."),
]))

# ---------------------------------------------------------------- Car lease
TOOLS.append(dict(
slug="car-lease-calculator", cat="finance", icon="🚙", name="Car Lease Calculator",
short="Monthly lease payment from price, residual value and money factor.",
keywords=["lease payment", "money factor", "residual value", "auto lease", "lease vs buy"],
title="Car Lease Calculator: Monthly Payment & Money Factor",
meta="Work out a car lease payment from the price, residual value, money factor and sales tax, with the depreciation, rent charge and total lease cost.",
h1="Car Lease Calculator",
sub="Calculate a monthly lease payment the way dealers do: depreciation plus rent charge plus tax.",
related=["auto-loan-calculator", "loan-calculator", "sales-tax-calculator", "debt-to-income-calculator", "salary-to-hourly-calculator"],
ui=fields(
    field("msrp", "MSRP / sticker price ($)", "40000", hint="The residual is a percentage of MSRP."),
    field("price", "Negotiated price ($)", "38000"),
    field("fees", "Acquisition and dealer fees ($)", "995", hint="Fees added to the lease, not paid at signing."),
    field("down", "Down payment / cap cost reduction ($)", "2000"),
    field("trade", "Trade-in equity ($)", "0"),
    field("res", "Residual value (% of MSRP)", "58"),
    field("mf", "Money factor", "0.0025", hint="Or enter an APR below and leave this at 0."),
    field("apr", "APR (%) if you don't know the money factor", "0"),
    select("n", "Lease term", [("24", "24 months"), ("36", "36 months"), ("39", "39 months"), ("42", "42 months"), ("48", "48 months")], "36"),
    field("tax", "Sales tax on payment (%)", "7"),
) + buttons(btn("go", "Calculate")) + RESULT,
js="""
function calc(){
 var msrp=TBX.num('msrp'),price=TBX.num('price'),fees=TBX.num('fees'),down=TBX.num('down'),trade=TBX.num('trade'),res=TBX.num('res')/100,mf=TBX.num('mf'),apr=TBX.num('apr'),n=+TBX.$('n').value,tax=TBX.num('tax')/100;
 if(!mf&&apr)mf=apr/2400;
 if(!msrp||!price){TBX.$('out').innerHTML='<span class="err">Enter the MSRP and the negotiated price.</span>';return}
 var cap=price+fees-down-trade,rv=msrp*res;
 if(cap<=rv){TBX.$('out').innerHTML='<span class="err">The adjusted cap cost ('+TBX.money(cap)+') is not above the residual value ('+TBX.money(rv)+'). Check the price, down payment and residual.</span>';return}
 var dep=(cap-rv)/n,rent=(cap+rv)*mf,base=dep+rent,t=base*tax,pay=base+t;
 TBX.$('out').innerHTML='<div>Monthly lease payment</div><div class="big">'+TBX.money(pay)+'</div><div class="stats">'+
 '<div class="stat"><b>'+TBX.money(dep)+'</b><span>Depreciation per month</span></div>'+
 '<div class="stat"><b>'+TBX.money(rent)+'</b><span>Rent charge (interest) per month</span></div>'+
 '<div class="stat"><b>'+TBX.money(t)+'</b><span>Sales tax per month</span></div>'+
 '<div class="stat"><b>'+TBX.money(cap)+'</b><span>Adjusted cap cost</span></div>'+
 '<div class="stat"><b>'+TBX.money(rv)+'</b><span>Residual (buyout) value</span></div>'+
 '<div class="stat"><b>'+TBX.fmt(mf*2400,2)+'%</b><span>Equivalent APR (money factor × 2,400)</span></div>'+
 '<div class="stat"><b>'+TBX.money(pay*n+down+trade)+'</b><span>Total lease cost ('+n+' payments + down + trade)</span></div></div>'+
 '<div class="note">Excludes the first-month payment timing, registration, and the disposition fee or excess-mileage charges at the end of the lease.</div>';
}
TBX.$('go').onclick=calc;calc();
""",
content="""
<h2>How to use the car lease calculator</h2>
<ol>
<li>Enter the car's <b>MSRP</b> (sticker price) and the <b>price you negotiated</b>. Leases are priced from the negotiated price, so haggling works just as it does when buying.</li>
<li>Add any <b>acquisition or dealer fees</b> that will be rolled into the lease.</li>
<li>Enter your <b>down payment</b> (dealers call it a cap cost reduction) and any <b>trade-in equity</b>.</li>
<li>Enter the <b>residual value</b> as a percentage of MSRP and the <b>money factor</b>. Ask the dealer for both; they come from the leasing company. If you only have an APR, put it in the APR box and leave the money factor at 0.</li>
<li>Choose the <b>term</b> and your <b>sales tax rate</b>, then press <b>Calculate</b>.</li>
</ol>

<h2>How a lease payment is calculated</h2>
<p>A lease payment has two parts. You pay for the value the car loses while you drive it (depreciation), and you pay a finance charge on the money tied up in the car (the rent charge).</p>
<span class="formula">Adjusted cap cost = negotiated price + fees − down payment − trade-in</span>
<span class="formula">Depreciation = (adjusted cap cost − residual value) ÷ months</span>
<span class="formula">Rent charge = (adjusted cap cost + residual value) × money factor</span>
<span class="formula">Monthly payment = (depreciation + rent charge) × (1 + sales tax rate)</span>
<p>The rent charge adds the cap cost and the residual because, averaged over the lease, the amount you are financing sits halfway between them. Multiplying by the money factor is the same as multiplying the average balance by the monthly interest rate. That is why <b>money factor × 2,400 ≈ APR</b>: a money factor of 0.0025 is about 6% APR.</p>

<h2>Worked example</h2>
<p>A car has an MSRP of <b>$40,000</b> and you negotiate <b>$38,000</b>. There's a <b>$995</b> acquisition fee, you put <b>$2,000</b> down, and the 36-month lease has a <b>58%</b> residual and a money factor of <b>0.0025</b>. Sales tax is 7%.</p>
<ul>
<li>Adjusted cap cost: $38,000 + $995 − $2,000 = <b>$36,995</b></li>
<li>Residual value: 58% × $40,000 = <b>$23,200</b></li>
<li>Depreciation: ($36,995 − $23,200) ÷ 36 = <b>$383.19</b> a month</li>
<li>Rent charge: ($36,995 + $23,200) × 0.0025 = <b>$150.49</b> a month</li>
<li>Before tax: $533.68; tax at 7%: $37.36; <b>monthly payment $571.04</b></li>
</ul>
<p>Over 36 months you'd pay $20,557.43 in payments plus the $2,000 down, a total of about <b>$22,557</b> to drive the car for three years. At the end you can return it or buy it for the $23,200 residual (plus any purchase fee).</p>

<h2>What makes a lease cheaper</h2>
<ul>
<li><b>A lower negotiated price.</b> Every $1,000 off the price cuts the depreciation by about $28 a month on a 36-month lease, plus a little rent charge.</li>
<li><b>A higher residual.</b> Cars that hold their value have higher residuals, so you pay for less depreciation. This is why two cars with the same price can lease for very different payments.</li>
<li><b>A lower money factor.</b> Ask for the "buy rate" money factor. Dealers are sometimes allowed to mark it up, and a good credit score should get the base rate.</li>
<li><b>Promotional leases.</b> Manufacturers often subsidise the residual or money factor on certain models. Enter the advertised figures to check the deal.</li>
</ul>

<h2>Should you put money down on a lease?</h2>
<p>A down payment lowers the monthly payment, but it doesn't change the total much: it simply prepays depreciation. If the car is stolen or written off early, the insurer (and GAP coverage, which most leases include) pays the leasing company, and a large down payment is usually lost. Many people prefer to keep the amount due at signing small for that reason. Compare a $0 down and a $2,000 down result in the calculator to see the difference in the monthly figure.</p>

<h2>Sales tax on a lease</h2>
<p>In most US states, sales tax is charged on each monthly payment, which is how this calculator works. Some states instead tax the full price or the total of payments upfront, and some also tax the down payment. Check your state's rule, or ask the dealer how tax is applied, and adjust the rate or your down payment to match.</p>

<h2>Limitations</h2>
<p>This calculator gives the standard monthly payment. It doesn't include the amount due at signing (first payment, registration, title), the disposition fee when you return the car, or charges for going over your mileage limit or for excess wear. Check the lease contract for those, and compare the total cost with buying using the <a href="/auto-loan-calculator/">auto loan calculator</a>.</p>
""",
faq=[
("How do I convert a money factor to an interest rate?", "Multiply the money factor by 2,400 to get an approximate APR. A money factor of 0.0025 is about 6% APR, and 0.00125 is about 3%. To go the other way, divide the APR by 2,400."),
("What is a good residual value?", "It depends on the car and the term. A higher residual is better for a lease because you pay for less depreciation. Residuals are set by the leasing company, so compare them between models rather than negotiating them."),
("Can I negotiate a car lease?", "Yes. The price of the car (the capitalized cost) is negotiable, and so are some dealer fees and add-ons. You can also ask for the base money factor. The residual is usually fixed."),
("Is leasing cheaper than buying?", "Leasing usually has lower monthly payments, but you own nothing at the end. Buying costs more each month but you keep the car's value after the loan is paid. Over many years, buying and keeping a car is usually cheaper."),
("Why is my dealer's payment different from this result?", "Dealers may include a different tax method, a marked-up money factor, add-ons, or round the figures. Ask for the cap cost, residual, money factor and fees in writing, enter them here and compare."),
]))

# ---------------------------------------------------------------- Sales tax
TOOLS.append(dict(
slug="sales-tax-calculator", cat="finance", icon="🧾", name="Sales Tax Calculator",
short="Add sales tax to a price, remove it from a total, or find the tax rate.",
keywords=["sales tax", "tax on price", "reverse sales tax", "vat", "price before tax"],
title="Sales Tax Calculator: Add or Remove Tax from a Price",
meta="Add sales tax to a price, find the price before tax from a total (reverse sales tax), or work out the rate from a receipt. Combines state and local rates.",
h1="Sales Tax Calculator",
sub="Add tax to a price, take it back out of a total, or work out the rate from a receipt.",
related=["tip-calculator", "percentage-calculator", "auto-loan-calculator", "car-lease-calculator", "salary-to-hourly-calculator", "currency-converter"],
ui=fields(
    select("mode", "What do you want to do?", [("add", "Add tax to a price"), ("remove", "Remove tax from a total (reverse)"), ("rate", "Find the tax rate from a receipt")], "add"),
    field("amt", "Price before tax ($)", "250"),
    field("total", "Total paid, including tax ($)", "270.63"),
    field("st", "State tax rate (%)", "6.25"),
    field("loc", "Local tax rate (%)", "2", hint="County, city and district rates combined. Use 0 if none."),
) + buttons(btn("go", "Calculate")) + RESULT,
js="""
function show(){
 var m=TBX.$('mode').value;
 TBX.$('amt').closest('.field').classList.toggle('hidden',m==='remove');
 TBX.$('total').closest('.field').classList.toggle('hidden',m==='add');
 TBX.$('st').closest('.field').classList.toggle('hidden',m==='rate');
 TBX.$('loc').closest('.field').classList.toggle('hidden',m==='rate');
}
function calc(){
 var m=TBX.$('mode').value,amt=TBX.num('amt'),tot=TBX.num('total'),rate=TBX.num('st')+TBX.num('loc'),r=rate/100,o;
 if(m==='add'){
  if(!amt){TBX.$('out').innerHTML='<span class="err">Enter the price before tax.</span>';return}
  var tax=Math.round(amt*r*100)/100;
  o='<div>Total with tax</div><div class="big">'+TBX.money(amt+tax)+'</div><div class="stats"><div class="stat"><b>'+TBX.money(tax)+'</b><span>Sales tax</span></div><div class="stat"><b>'+TBX.money(amt)+'</b><span>Price before tax</span></div><div class="stat"><b>'+TBX.fmt(rate,3)+'%</b><span>Combined tax rate</span></div></div>';
 }else if(m==='remove'){
  if(!tot){TBX.$('out').innerHTML='<span class="err">Enter the total including tax.</span>';return}
  var pre=Math.round(tot/(1+r)*100)/100;
  o='<div>Price before tax</div><div class="big">'+TBX.money(pre)+'</div><div class="stats"><div class="stat"><b>'+TBX.money(tot-pre)+'</b><span>Sales tax included</span></div><div class="stat"><b>'+TBX.money(tot)+'</b><span>Total paid</span></div><div class="stat"><b>'+TBX.fmt(rate,3)+'%</b><span>Combined tax rate</span></div></div>';
 }else{
  if(!amt||!tot){TBX.$('out').innerHTML='<span class="err">Enter the price before tax and the total paid.</span>';return}
  var tx=tot-amt;
  o='<div>Sales tax rate</div><div class="big">'+TBX.fmt(tx/amt*100,2)+'%</div><div class="stats"><div class="stat"><b>'+TBX.money(tx)+'</b><span>Tax paid</span></div><div class="stat"><b>'+TBX.money(amt)+'</b><span>Price before tax</span></div><div class="stat"><b>'+TBX.money(tot)+'</b><span>Total paid</span></div></div><div class="note">Receipts round tax to the cent, so the rate can be off by a few thousandths of a percent.</div>';
 }
 TBX.$('out').innerHTML=o;
}
TBX.$('mode').onchange=function(){show();calc()};
TBX.$('go').onclick=calc;show();calc();
""",
content="""
<h2>How to use the sales tax calculator</h2>
<p>Pick what you want to do from the first menu:</p>
<ul>
<li><b>Add tax to a price</b>: enter the price before tax and your state and local rates. You get the tax and the total you'll pay at the register.</li>
<li><b>Remove tax from a total</b>: enter the total you paid (tax included) and the rates. You get the original price and how much of the total was tax. This is often called a reverse sales tax calculation.</li>
<li><b>Find the tax rate from a receipt</b>: enter the price before tax and the total paid, and the calculator works out the rate that was charged.</li>
</ul>
<p>In the US, the rate you pay is usually the state rate plus one or more local rates (county, city or special district). Enter the state rate in the first box and the local rates combined in the second. If you already know the combined rate, put it all in the state box and set local to 0.</p>

<h2>Sales tax formulas</h2>
<span class="formula">Sales tax = price × rate ÷ 100</span>
<span class="formula">Total = price × (1 + rate ÷ 100)</span>
<span class="formula">Price before tax = total ÷ (1 + rate ÷ 100)</span>
<span class="formula">Tax rate = (total − price) ÷ price × 100</span>
<p>Tax is rounded to the nearest cent, the way most cash registers do it.</p>

<h2>Worked examples</h2>
<p><b>Adding tax.</b> A $250 item where the state rate is 6.25% and local taxes add 2% has a combined rate of 8.25%. The tax is $250 × 8.25% = $20.625, which rounds to <b>$20.63</b>, so the total is <b>$270.63</b>.</p>
<p><b>Removing tax.</b> You paid $270.63 at the same 8.25% rate. The price before tax is $270.63 ÷ 1.0825 = <b>$250.00</b> and the tax included is $20.63.</p>
<p>A common mistake is to take 8.25% of the total and subtract it: $270.63 × 8.25% = $22.33, which gives $248.30. That is wrong because the tax was charged on the price, not on the total. Always divide by 1 plus the rate.</p>
<p><b>Finding the rate.</b> A receipt shows $80.00 before tax and $86.60 in total. The tax is $6.60, and $6.60 ÷ $80.00 = <b>8.25%</b>.</p>

<h2>How US sales tax works</h2>
<p>There is no national sales tax in the United States. Each state sets its own rate, and counties, cities and special districts can add their own on top. That's why two shops a few miles apart can charge different totals for the same item. Texas, for example, has a 6.25% state rate and lets local governments add up to 2% more, for a combined rate of up to 8.25%. California's statewide base rate is 7.25%, and many areas add district taxes.</p>
<p>Five states have no statewide sales tax: Alaska, Delaware, Montana, New Hampshire and Oregon. Alaska still allows local sales taxes, so some towns there do charge one.</p>
<p>Many states tax some goods at a lower rate or not at all, often groceries, prescription medicine and some clothing. If your receipt doesn't match the calculator, the item may be taxed at a reduced rate. Check your state revenue department's website for the exact rate at your address.</p>

<h2>Using it for VAT and GST</h2>
<p>The same maths works for value added tax (VAT) and goods and services tax (GST). Enter the VAT rate in the state box and 0 for local. For example, the standard VAT rate is 5% in the UAE and 15% in Saudi Arabia. Prices in those countries are usually shown with VAT included, so the <b>remove tax</b> mode tells you the price before VAT.</p>

<h2>Tips</h2>
<ul>
<li><b>Budgeting for a big purchase?</b> Add the tax before you compare your savings with the price. On a $1,500 laptop at 8.25%, tax adds $123.75.</li>
<li><b>Running a business?</b> Use the remove-tax mode to split tax-inclusive takings into sales and tax owed, then check the result against your point-of-sale report.</li>
<li><b>Buying a car?</b> Sales tax is usually charged on the price minus your trade-in. The <a href="/auto-loan-calculator/">auto loan calculator</a> and <a href="/car-lease-calculator/">car lease calculator</a> handle that for you.</li>
</ul>

<h2>Limitations</h2>
<p>The calculator doesn't look up rates for you, because local rates change and depend on your exact address. Enter the rates that apply where the sale happens. Results are for estimating and checking receipts, not for filing tax returns.</p>
""",
faq=[
("How do I calculate the price before tax?", "Divide the total by 1 plus the tax rate as a decimal. At 8.25%, divide by 1.0825. For example, $270.63 ÷ 1.0825 = $250.00. Don't subtract the rate from the total; that gives a slightly wrong answer."),
("How do I find my local sales tax rate?", "Your state's department of revenue publishes rates, and many have a lookup by address. Receipts from local shops also show the rate, or you can work it out with the find-the-rate mode."),
("Which states have no sales tax?", "Alaska, Delaware, Montana, New Hampshire and Oregon have no statewide sales tax. Alaska allows local sales taxes, so some Alaskan towns still charge one."),
("Is sales tax charged on shipping?", "It depends on the state. Some states tax shipping charges and others don't, especially when shipping is listed separately. Check your state's rules."),
("Does this work for VAT?", "Yes. Enter the VAT rate as the state rate and 0 for local. Use the remove-tax mode to find the price before VAT on a VAT-inclusive price."),
]))

# ---------------------------------------------------------------- Paycheck (take-home pay)
TOOLS.append(dict(
slug="paycheck-calculator", cat="finance", icon="💵", name="Paycheck Calculator",
short="Take-home pay per paycheck after 2027 federal tax, Social Security, Medicare and state tax.",
keywords=["take home pay", "net pay", "after tax salary", "paycheck", "salary after tax", "withholding"],
title="Paycheck Calculator 2027: Take-Home Pay After Taxes",
meta="Estimate your 2027 take-home pay per paycheck: federal income tax with the new IRS brackets, Social Security, Medicare, state tax and 401(k) deductions.",
h1="Paycheck Calculator (2027 Take-Home Pay)",
sub="See what's left of each paycheck after federal tax, FICA, state tax and pre-tax deductions.",
related=["salary-to-hourly-calculator", "tax-refund-calculator", "retirement-calculator", "debt-to-income-calculator", "inflation-calculator", "time-card-calculator", "sales-tax-calculator"],
ui=fields(
    field("pay", "Gross pay ($)", "65000"),
    select("per", "That amount is per", [("year", "Year (salary)"), ("period", "Paycheck"), ("hour", "Hour")], "year"),
    field("hpw", "Hours per week", "40"),
    select("freq", "How often you're paid", [("52", "Weekly (52 a year)"), ("26", "Every 2 weeks (26 a year)"), ("24", "Twice a month (24 a year)"), ("12", "Monthly (12 a year)")], "26"),
    select("st", "Filing status", [("single", "Single or married filing separately"), ("mfj", "Married filing jointly"), ("hoh", "Head of household")], "single"),
    field("k", "401(k) / 403(b) per paycheck ($)", "100", hint="Traditional (pre-tax) contributions. Roth contributions don't lower tax: use 0."),
    field("hs", "Pre-tax health, HSA or FSA per paycheck ($)", "40", hint="Payroll deductions taken before tax through your employer's plan."),
    field("cr", "Tax credits per year ($)", "0", hint="For example the child tax credit. Leave 0 if unsure."),
    select("state", "State you work in", [("", "Not listed / enter my own rate")] + _PS.options(), ""),
    field("sr", "State and local income tax rate (%)", "4", hint="Your approximate rate. Use 0 in states with no income tax."),
    field("lr", "Local income tax rate (%)", "0", hint="City or county income tax if you have one (for example New York City, Philadelphia, Maryland or Indiana counties, Ohio cities). Leave 0 if none."),
) + buttons(btn("go", "Calculate")) + RESULT,
js="""
var BR={single:[[12800,.10],[52025,.12],[109125,.22],[208325,.24],[264550,.32],[661375,.35],[Infinity,.37]],
mfj:[[25600,.10],[104050,.12],[218250,.22],[416650,.24],[529100,.32],[793650,.35],[Infinity,.37]],
hoh:[[18250,.10],[69650,.12],[109100,.22],[208300,.24],[264550,.32],[661350,.35],[Infinity,.37]]};
var SD={single:16600,mfj:33200,hoh:24925},SSW=192300;
var STX=__STATES__;
function brk(ti,b){var t=0;for(var i=0;i<b.length;i++){var lo=b[i][0],hi=i+1<b.length?b[i+1][0]:Infinity;if(ti>lo)t+=(Math.min(ti,hi)-lo)*b[i][1]/100}return t}
function stateTax(c,st,g,k,hs,fed){var d=STX[c];if(!d||d.none)return {t:0,sdi:0,d:d};var j=st==='mfj',i=j?1:0,agi=g-k-hs,base=d.pa?g-hs:agi;
 if(d.fedded)base-=fed;
 var sd=0;if(d.sd==='fed')sd=SD[st];else if(d.sd==='al'){sd=j?(agi<=25999?8500:Math.max(5000,8500-175*Math.ceil((agi-25999)/500))):(agi<=25499?3000:Math.max(2500,3000-25*Math.ceil((agi-25499)/500)))}else if(d.sd)sd=d.sd[i];
 if(d.wisd){var a0=j?29039:20119,a1=j?159690:136453;if(agi>a0)sd=Math.max(0,sd*(a1-agi)/(a1-a0))}
 var ex=d.ex?d.ex[i]:0;if(d.excap&&agi>d.excap[i])ex=0;if(d.ctex)ex=Math.max(0,ex-Math.max(0,agi-(j?48000:30000)));
 if(d.mdex){var m0=j?150000:100000,m1=j?200000:150000;if(agi>m0)ex=Math.max(0,ex*(m1-agi)/(m1-m0))}
 if(d.ohex){var pe=agi<=40000?2400:agi<=80000?2150:agi<500000?1900:0;ex=pe*(j?2:1)}
 var ti=Math.max(0,base-sd-ex),t=brk(ti,j&&d.m?d.m:d.b),cr=d.cr?d.cr[i]:0;if(d.crcap&&agi>d.crcap[i])cr=0;
 if(d.utcr)cr=Math.max(0,0.06*SD[st]-0.013*Math.max(0,agi-(j?36426:18213)));
 return {t:Math.max(0,t-cr),sdi:d.sdi?(g-hs)*d.sdi/100:0,d:d,base:base}}
function fedTax(ti,st){var t=0,lo=0,top=0;BR[st].forEach(function(b){if(ti>lo){t+=(Math.min(ti,b[0])-lo)*b[1];top=b[1]}lo=b[0]});return [t,top]}
function r2(x){return Math.round(x*100)/100}
function show(){TBX.$('hpw').closest('.field').classList.toggle('hidden',TBX.$('per').value!=='hour');var s=TBX.$('state').value;TBX.$('sr').closest('.field').classList.toggle('hidden',!!s);TBX.$('lr').closest('.field').classList.toggle('hidden',!s)}
function calc(){
 var p=TBX.num('pay'),per=TBX.$('per').value,n=+TBX.$('freq').value,st=TBX.$('st').value;
 var g=per==='year'?p:per==='period'?p*n:p*(TBX.num('hpw')||40)*52;
 if(!g||g<0){TBX.$('out').innerHTML='<span class="err">Enter your gross pay.</span>';return}
 var k=TBX.num('k')*n,hs=TBX.num('hs')*n,cr=TBX.num('cr'),sr=TBX.num('sr'),sc=TBX.$('state').value;
 if(k+hs>g){TBX.$('out').innerHTML='<span class="err">Pre-tax deductions are larger than your pay.</span>';return}
 var ti=Math.max(0,g-k-hs-SD[st]),ft=fedTax(ti,st),fed=Math.max(0,ft[0]-cr);
 var fw=g-hs,ss=Math.min(fw,SSW)*0.062,med=fw*0.0145+Math.max(0,fw-200000)*0.009;
 var S1=sc?stateTax(sc,st,g,k,hs,fed):null,sta=sc?S1.t:(g-k-hs)*sr/100,sdi=sc?S1.sdi:0,loc=sc?(S1.d&&S1.d.pa?g-hs:g-k-hs)*TBX.num('lr')/100:0,net=g-k-hs-fed-ss-med-sta-sdi-loc;
 var rows=[['Gross pay',g],['401(k) / 403(b)',-k],['Health, HSA, FSA',-hs],['Federal income tax',-fed],['Social Security (6.2%)',-ss],['Medicare (1.45%)',-med],[sc?(S1.d.n+' income tax'):'State and local tax',-sta]].concat(sdi?[['California SDI (1.3%)',-sdi]]:[]).concat(sc&&loc?[['Local income tax',-loc]]:[]).concat([['Take-home pay',net]]);
 var tb=rows.map(function(r,i){return '<tr'+(i===rows.length-1?' style="font-weight:700"':'')+'><td>'+r[0]+'</td><td>'+TBX.money(r2(r[1]/n))+'</td><td>'+TBX.money(r2(r[1]))+'</td></tr>'}).join('');
 TBX.$('out').innerHTML='<div>Take-home pay per paycheck</div><div class="big">'+TBX.money(r2(net/n))+'</div>'+
 '<div class="stats"><div class="stat"><b>'+TBX.money(r2(net))+'</b><span>Take-home pay per year</span></div><div class="stat"><b>'+TBX.money(r2(g/n))+'</b><span>Gross pay per paycheck</span></div><div class="stat"><b>'+TBX.fmt(fed/g*100,1)+'%</b><span>Effective federal tax rate</span></div><div class="stat"><b>'+Math.round(ft[1]*100)+'%</b><span>Federal tax bracket</span></div></div>'+
 '<div class="scroll"><table class="tbl"><thead><tr><th></th><th>Per paycheck</th><th>Per year</th></tr></thead><tbody>'+tb+'</tbody></table></div>'+
 '<div class="note">Federal taxable income: '+TBX.money(r2(ti))+' after the '+TBX.money(SD[st],0)+' standard deduction. 2027 IRS brackets; actual withholding also depends on your W-4.'+(sc?'<br>'+(S1.d.none?S1.d.n+' has no state income tax on wages.':S1.d.n+': '+S1.d.y+' state tax rules (brackets, standard deduction and personal exemptions'+(st==='hoh'?'; head of household uses the single figures':'')+'). Effective state rate: '+TBX.fmt(sta/g*100,2)+'%.')+(S1.d.note?' '+S1.d.note:'')+(S1.d.approx?' Some of this state’s income-based credits or phase-outs aren’t modelled, so treat the state line as an estimate.':''):'')+'</div>';
}
['pay','hpw','k','hs','cr','sr','lr'].forEach(function(id){TBX.$(id).addEventListener('input',calc)});
['per','freq','st','state'].forEach(function(id){TBX.$(id).addEventListener('change',function(){show();calc()})});
TBX.$('go').onclick=calc;show();calc();
""".replace("__STATES__", _PS.to_js()),
content="""
<h2>How to use the paycheck calculator</h2>
<p>Enter your gross pay, which is your pay before anything is taken out. You can type it as a yearly salary, as the gross amount of one paycheck, or as an hourly wage (then add your usual hours per week). Choose how often you're paid and your filing status, then add any pre-tax deductions from your pay stub.</p>
<ul>
<li><b>401(k) / 403(b) per paycheck</b>: traditional retirement contributions come out before federal and most state income tax, but Social Security and Medicare are still charged on them.</li>
<li><b>Pre-tax health, HSA or FSA</b>: premiums and accounts run through an employer's cafeteria plan are taken out before income tax and before Social Security and Medicare.</li>
<li><b>Tax credits per year</b>: credits such as the child tax credit lower your federal tax dollar for dollar. If you claimed dependents on your W-4, your employer withholds less to match.</li>
<li><b>State you work in</b>: pick your state to use its real income tax brackets, deductions and exemptions, then add any city or county income tax rate. If you'd rather use your own figure, leave it on "Not listed" and enter an approximate state and local rate.</li>
</ul>
<p>The result shows what lands in your bank account each payday, plus a line-by-line table for one paycheck and for the whole year.</p>

<h2>How take-home pay is calculated</h2>
<span class="formula">Take-home pay = gross pay − pre-tax deductions − federal income tax − Social Security − Medicare − state tax</span>
<p><b>Federal income tax.</b> Your taxable income is your yearly gross pay minus pre-tax deductions and the standard deduction. For 2027 the IRS standard deduction is $16,600 for single filers, $33,200 for married couples filing jointly and $24,925 for heads of household. The tax is then worked out bracket by bracket. For a single filer in 2027, the first $12,800 of taxable income is taxed at 10%, income up to $52,025 at 12%, up to $109,125 at 22%, up to $208,325 at 24%, up to $264,550 at 32%, up to $661,375 at 35%, and anything above at 37%. The calculator uses the matching tables for joint filers and heads of household.</p>
<p><b>Social Security</b> is 6.2% of your wages up to the 2027 wage base of $192,300. Pay above that is not taxed for Social Security.</p>
<p><b>Medicare</b> is 1.45% of all wages. Your employer also withholds an extra 0.9% on wages above $200,000 in a year.</p>
<p>Your employer pays its own matching 6.2% and 1.45%, but that doesn't come out of your paycheck, so it isn't shown here.</p>

<h2>Worked example</h2>
<p>Take a single filer earning a $65,000 salary, paid every two weeks (26 paychecks), putting $100 per paycheck into a 401(k) and paying $40 per paycheck for health insurance before tax, with a 4% state income tax.</p>
<ul>
<li>Gross pay per paycheck: $65,000 ÷ 26 = <b>$2,500.00</b>.</li>
<li>Pre-tax deductions per year: $2,600 to the 401(k) and $1,040 for health insurance.</li>
<li>Federal taxable income: $65,000 − $2,600 − $1,040 − $16,600 = $44,760. Tax: 10% of $12,800 ($1,280) plus 12% of $31,960 ($3,835.20) = $5,115.20 a year, or <b>$196.74</b> per paycheck.</li>
<li>Social Security: 6.2% of $63,960 (pay minus health insurance) = $3,965.52 a year, or <b>$152.52</b> per paycheck.</li>
<li>Medicare: 1.45% of $63,960 = $927.42 a year, or <b>$35.67</b> per paycheck.</li>
<li>State tax: 4% of $61,360 = $2,454.40 a year, or <b>$94.40</b> per paycheck.</li>
</ul>
<p>Take-home pay is <b>$1,880.67</b> per paycheck, or about $48,897 a year. That person's effective federal income tax rate is 7.9%, even though their top bracket is 12%, because only the slice of income above $12,800 of taxable income is taxed at 12%.</p>

<h2>Tips to keep more of each paycheck</h2>
<ul>
<li><b>Check your W-4 in January.</b> If you got a big refund or owed money last spring, your withholding is off. Update the form with your employer so each paycheck is closer to your real tax.</li>
<li><b>Use pre-tax accounts.</b> Every $100 you put into a traditional 401(k) costs less than $100 of take-home pay. In the 12% bracket with a 4% state tax, it lowers your paycheck by about $84.</li>
<li><b>Count the employer match.</b> If your employer matches 401(k) contributions, contributing at least enough to get the full match is usually the best return available.</li>
<li><b>Budget on take-home pay, not salary.</b> Use the net figure here with the <a href="/debt-to-income-calculator/">debt-to-income calculator</a> or the <a href="/rent-vs-buy-calculator/">rent vs buy calculator</a>.</li>
</ul>

<h2>Limitations</h2>
<p>This is an estimate of the tax you'll owe on your pay over the year, spread evenly across paychecks. Your employer's payroll system uses the IRS withholding tables and your W-4, so actual withholding can differ by a few dollars, more if your W-4 has extra amounts or you have a second job. When you pick a state, its brackets, standard deduction and personal exemptions are applied; some income-based state credits and phase-outs are left out, and city or county taxes are only included if you enter a local rate. The calculator doesn't include bonuses (often withheld at a flat 22% federal rate), overtime or tip deductions, after-tax deductions like union dues or garnishments, or itemized deductions. Tax figures are the 2027 amounts published by the IRS (Revenue Procedure 2026-35) and the Social Security Administration.</p>
""",
faq=[
("How much tax comes out of a $65,000 salary?", "For a single filer in 2027 with no pre-tax deductions, federal income tax is $5,552 a year, Social Security $4,030 and Medicare $942.50, before any state tax. Pre-tax 401(k) and health deductions lower the federal and state tax."),
("What is the 2027 standard deduction?", "The IRS set it at $16,600 for single filers and married people filing separately, $33,200 for married couples filing jointly and $24,925 for heads of household."),
("Why is my paycheck different from this result?", "Payroll uses the IRS withholding method with your W-4, which can differ slightly from the actual yearly tax. Extra withholding on the W-4, bonuses, a second job, local taxes or after-tax deductions also change the figure."),
("Do 401(k) contributions reduce Social Security tax?", "No. Traditional 401(k) contributions lower federal income tax and most state income taxes, but Social Security and Medicare are still charged on that money. Pre-tax health insurance through a cafeteria plan lowers all of them."),
("What is the Social Security wage base for 2027?", "$192,300. Social Security tax of 6.2% stops once your wages for the year pass that amount, so the most an employee pays in 2027 is $11,922.60."),
]))

# ---------------------------------------------------------------- Inflation
_CPI = """1913 9.9|1914 10.0|1915 10.1|1916 10.9|1917 12.8|1918 15.0|1919 17.3|1920 20.0|1921 17.9|1922 16.8|1923 17.1|1924 17.1|1925 17.5|1926 17.7|1927 17.4|1928 17.2|1929 17.2|1930 16.7|1931 15.2|1932 13.6|1933 12.9|1934 13.4|1935 13.7|1936 13.9|1937 14.4|1938 14.1|1939 13.9|1940 14.0|1941 14.7|1942 16.3|1943 17.3|1944 17.6|1945 18.0|1946 19.5|1947 22.3|1948 24.0|1949 23.8|1950 24.1|1951 26.0|1952 26.6|1953 26.8|1954 26.9|1955 26.8|1956 27.2|1957 28.1|1958 28.9|1959 29.2|1960 29.6|1961 29.9|1962 30.3|1963 30.6|1964 31.0|1965 31.5|1966 32.5|1967 33.4|1968 34.8|1969 36.7|1970 38.8|1971 40.5|1972 41.8|1973 44.4|1974 49.3|1975 53.8|1976 56.9|1977 60.6|1978 65.2|1979 72.6|1980 82.4|1981 90.9|1982 96.5|1983 99.6|1984 103.9|1985 107.6|1986 109.6|1987 113.6|1988 118.3|1989 124.0|1990 130.7|1991 136.2|1992 140.3|1993 144.5|1994 148.2|1995 152.4|1996 156.9|1997 160.5|1998 163.0|1999 166.6|2000 172.2|2001 177.1|2002 179.9|2003 184.0|2004 188.9|2005 195.3|2006 201.6|2007 207.3|2008 215.3|2009 214.5|2010 218.1|2011 224.9|2012 229.6|2013 233.0|2014 236.7|2015 237.0|2016 240.0|2017 245.1|2018 251.1|2019 255.7|2020 258.8|2021 271.0|2022 292.7|2023 304.7|2024 313.7|2025 321.9|2026 333.2"""
_CPI_D = [(int(a), b) for a, b in (x.split() for x in _CPI.split("|"))]
_YEARS = [(str(y), f"{y} (estimate)" if y == 2026 else str(y)) for y, _ in reversed(_CPI_D)]
_CPI_JS = "{" + ",".join(f"{y}:{v}" for y, v in _CPI_D) + "}"

TOOLS.append(dict(
slug="inflation-calculator", cat="finance", icon="📉", name="Inflation Calculator",
short="What a US dollar amount from any year since 1913 is worth in another year, using CPI.",
keywords=["cpi calculator", "dollar value", "buying power", "value of money", "inflation rate", "worth today"],
title="Inflation Calculator: What Is Money From Any Year Worth?",
meta="See what a dollar amount from any year since 1913 is worth in another year. Uses official US CPI-U data and shows total and average yearly inflation.",
h1="Inflation Calculator (US CPI, 1913–2026)",
sub="Convert a dollar amount between any two years with the Consumer Price Index.",
related=["compound-interest-calculator", "tax-refund-calculator", "retirement-calculator", "salary-to-hourly-calculator", "paycheck-calculator", "percentage-calculator", "currency-converter"],
ui=fields(
    field("amt", "Amount ($)", "100"),
    select("y1", "In the year", _YEARS, "2000"),
    select("y2", "Is worth in the year", _YEARS, "2025"),
) + buttons(btn("go", "Calculate"), btn("sw", "Swap years", True)) + RESULT,
js="""
var CPI=""" + _CPI_JS + """;
function r2(x){return Math.round(x*100)/100}
function calc(){
 var a=TBX.num('amt'),y1=+TBX.$('y1').value,y2=+TBX.$('y2').value;
 if(!a){TBX.$('out').innerHTML='<span class="err">Enter an amount.</span>';return}
 var f=CPI[y2]/CPI[y1],v=a*f,ch=(f-1)*100,n=Math.abs(y2-y1);
 var avg=n?(Math.pow(y2>y1?f:1/f,1/n)-1)*100:0;
 var lbl=function(y){return y+(y===2026?' (estimate)':'')};
 var o='<div>'+TBX.money(a)+' in '+lbl(y1)+' is worth</div><div class="big">'+TBX.money(r2(v))+'</div><div>in '+lbl(y2)+' dollars</div>'+
 '<div class="stats"><div class="stat"><b>'+(ch>=0?'+':'')+TBX.fmt(ch,1)+'%</b><span>Price change '+Math.min(y1,y2)+'–'+Math.max(y1,y2)+(y2<y1?' (going back)':'')+'</span></div>'+
 '<div class="stat"><b>'+TBX.fmt(avg,2)+'%</b><span>Average inflation per year</span></div>'+
 '<div class="stat"><b>'+TBX.fmt(CPI[y1],1)+' → '+TBX.fmt(CPI[y2],1)+'</b><span>CPI-U, '+y1+' → '+y2+'</span></div></div>';
 if(y2>y1&&f>1)o+='<div class="note">A dollar in '+lbl(y2)+' buys about '+TBX.fmt((1-1/f)*100,1)+'% less than a dollar did in '+y1+'.</div>';
 if(y1===2026||y2===2026)o+='<div class="note">2026 uses the Minneapolis Fed estimate (third quarter 2025 to third quarter 2026). It will change slightly when the full-year figure is published.</div>';
 TBX.$('out').innerHTML=o;
}
TBX.$('amt').addEventListener('input',calc);['y1','y2'].forEach(function(id){TBX.$(id).addEventListener('change',calc)});
TBX.$('sw').onclick=function(){var a=TBX.$('y1').value;TBX.$('y1').value=TBX.$('y2').value;TBX.$('y2').value=a;calc()};
TBX.$('go').onclick=calc;calc();
""",
content="""
<h2>How to use the inflation calculator</h2>
<p>Enter a dollar amount, pick the year it comes from and the year you want to compare it with. The result is the amount with the same buying power in the second year. You can go forwards ("what is $100 from 1990 worth today?") or backwards ("what would $50,000 today have been in 1985?"). <b>Swap years</b> flips the two.</p>
<p>The calculator also shows the total change in prices between the two years and the average yearly inflation rate, which is handy for comparing salaries, rents or prices across decades.</p>

<h2>Where the numbers come from</h2>
<p>The calculator uses the <b>Consumer Price Index for All Urban Consumers (CPI-U)</b>, the main US inflation measure published by the Bureau of Labor Statistics. Each year's figure is the average of that year's monthly index values, with 1982–84 = 100. The yearly table from 1913 to 2026 is the one published by the Federal Reserve Bank of Minneapolis. The 2026 value (333.2) is the Minneapolis Fed's estimate, based on the change in CPI from the third quarter of 2025 to the third quarter of 2026, and is marked as an estimate in the year lists.</p>

<h2>The formula</h2>
<span class="formula">Value in later year = amount × CPI(later year) ÷ CPI(earlier year)</span>
<span class="formula">Total inflation = (CPI(later) ÷ CPI(earlier) − 1) × 100</span>
<span class="formula">Average yearly inflation = (CPI(later) ÷ CPI(earlier))<sup>1 ÷ years</sup> − 1</span>
<p>The average yearly rate is a compound rate: prices growing at that rate every year would end up exactly where the CPI did.</p>

<h2>Worked examples</h2>
<p><b>$100 from 2000.</b> The CPI was 172.2 in 2000 and 321.9 in 2025. $100 × 321.9 ÷ 172.2 = <b>$186.93</b>. Prices rose 86.9% over those 25 years, an average of 2.53% a year. Put another way, a 2025 dollar bought about 46.5% less than a dollar in 2000.</p>
<p><b>$1,000 from 2020.</b> With the CPI at 258.8 in 2020, $1,000 × 321.9 ÷ 258.8 = <b>$1,243.82</b> in 2025 dollars. That's 24.4% in five years, or 4.46% a year, much faster than the 2000–2025 average because of the inflation surge of 2021–2023.</p>
<p><b>$100 from 1970.</b> $100 × 321.9 ÷ 38.8 = <b>$829.64</b> in 2025. Average inflation over the 55 years was 3.92% a year.</p>

<h2>Big moments in US inflation</h2>
<ul>
<li><b>The Great Depression:</b> prices fell. The CPI dropped from 17.2 in 1929 to 12.9 in 1933, a fall of 25.0%, so a 1933 dollar bought more than a 1929 one.</li>
<li><b>The 1970s:</b> the CPI went from 38.8 in 1970 to 82.4 in 1980, more than doubling (+112.4%) in ten years.</li>
<li><b>2021 to 2023:</b> after years of low inflation, the CPI rose from 258.8 in 2020 to 304.7 in 2023, up 17.7% in three years.</li>
</ul>
<p>Choosing your start and end years across periods like these changes the result a lot, which is why the average yearly rate is shown next to the total.</p>

<h2>What you can use it for</h2>
<ul>
<li><b>Comparing pay.</b> A $40,000 salary in 2010 needs to be $40,000 × 321.9 ÷ 218.1 ≈ $59,037 in 2025 to buy the same things. If your raise didn't keep up, your real pay fell. The <a href="/salary-to-hourly-calculator/">salary to hourly calculator</a> shows what that means per hour.</li>
<li><b>Old prices and family history.</b> Turn the price of a 1960s house, a grandparent's wage or a movie budget into today's money.</li>
<li><b>Planning ahead.</b> Use the average rate as a guide for future prices in a <a href="/retirement-calculator/">retirement calculator</a>, and remember that savings earning less than inflation lose buying power. The <a href="/compound-interest-calculator/">compound interest calculator</a> helps compare.</li>
</ul>

<h2>Limitations</h2>
<p>The CPI tracks the average price of a basket of goods and services bought by urban households in the US. Your own costs may have risen faster or slower: housing, health care and college tuition have risen faster than the CPI over many periods, while electronics have become cheaper. Annual averages also hide changes within a year, so the result can differ from a calculator that uses a single month. The calculator is for US dollars only; other countries have their own price indexes, and converting between currencies is a separate question for the <a href="/currency-converter/">currency converter</a>.</p>
""",
faq=[
("How much is $100 in 2000 worth today?", "Using CPI-U annual averages, $100 in 2000 has the same buying power as $186.93 in 2025. Prices rose 86.9% over that time, about 2.53% a year on average."),
("What is the average US inflation rate?", "From 1913 to 2025 the CPI rose from 9.9 to 321.9, an average of about 3.16% a year. From 2000 to 2025 the average was 2.53% a year."),
("What is CPI-U?", "The Consumer Price Index for All Urban Consumers, published monthly by the US Bureau of Labor Statistics. It measures the average change in prices paid by urban households for a basket of goods and services, and it's the most widely quoted US inflation figure."),
("Why is the 2026 figure an estimate?", "The full-year 2026 average isn't known until the December CPI is published in January. Until then, the Minneapolis Fed estimates it from the change between the third quarters of 2025 and 2026."),
("Can prices go down?", "Yes. Deflation happened in the early 1920s, during the Great Depression and briefly in 2009, when the CPI fell from 215.3 to 214.5. Choose a later year with a lower CPI and the calculator shows a negative change."),
]))

# ---------------------------------------------------------------- Tax refund (2026 federal return)
TOOLS.append(dict(
slug="tax-refund-calculator", cat="finance", icon="🧾", name="Tax Refund Calculator",
short="Estimate your 2026 federal tax refund or balance due, with the new senior deduction and $2,200 child tax credit.",
keywords=["tax return estimator", "income tax calculator", "federal tax refund", "how much will i get back", "tax refund estimator", "1040"],
title="Tax Refund Calculator 2026: Estimate Your Federal Refund",
meta="Estimate your 2026 federal tax refund or what you owe: IRS 2026 brackets, standard deduction, $6,000 senior deduction and the $2,200 child tax credit.",
h1="Tax Refund Calculator (2026 Federal Return)",
sub="Will you get money back or owe the IRS when you file your 2026 return in 2027? Enter your W-2 figures to find out.",
related=["paycheck-calculator", "salary-to-hourly-calculator", "retirement-calculator", "debt-to-income-calculator", "inflation-calculator", "sales-tax-calculator"],
ui=fields(
    select("st", "Filing status", [("single", "Single"), ("mfj", "Married filing jointly"), ("hoh", "Head of household")], "mfj"),
    field("w", "Wages, salary and tips ($)", "85000", hint="W-2 box 1 (all jobs added together). Box 1 already leaves out pre-tax 401(k) and health deductions."),
    field("o", "Other taxable income ($)", "0", hint="Taxable interest, unemployment, other ordinary income. Not self-employment income."),
    field("adj", "Adjustments to income ($)", "0", hint="Deductible IRA, HSA you paid yourself, student loan interest."),
    select("sen", "Age 65 or older by the end of 2026", [("0", "No one"), ("1", "One person"), ("2", "Both spouses (joint return)")], "0"),
    field("kids", "Children under 17 with a Social Security number", "2", step="1"),
    field("itm", "Itemized deductions, if more than the standard ($)", "0", hint="Mortgage interest, state and local taxes, charity. Leave 0 to use the standard deduction."),
    field("wh", "Federal income tax withheld ($)", "4500", hint="W-2 box 2, plus any estimated tax payments you made for 2026."),
) + buttons(btn("go", "Estimate refund")) + RESULT,
js="""
var BR={single:[[12400,.10],[50400,.12],[105700,.22],[201775,.24],[256225,.32],[640600,.35],[Infinity,.37]],
mfj:[[24800,.10],[100800,.12],[211400,.22],[403550,.24],[512450,.32],[768700,.35],[Infinity,.37]],
hoh:[[17700,.10],[67450,.12],[105700,.22],[201750,.24],[256200,.32],[640600,.35],[Infinity,.37]]};
var SD={single:16100,mfj:32200,hoh:24150},ADD={single:2050,mfj:1650,hoh:2050},SEN={single:75000,mfj:150000,hoh:75000},CT={single:200000,mfj:400000,hoh:200000};
function fedTax(ti,st){var t=0,lo=0,top=0;BR[st].forEach(function(b){if(ti>lo){t+=(Math.min(ti,b[0])-lo)*b[1];top=b[1]}lo=b[0]});return [t,top]}
function r2(x){return Math.round(x*100)/100}
function calc(){
 var st=TBX.$('st').value,w=Math.max(0,TBX.num('w')),o=TBX.num('o'),adj=Math.max(0,TBX.num('adj')),sen=+TBX.$('sen').value,kids=Math.max(0,Math.floor(TBX.num('kids'))),itm=Math.max(0,TBX.num('itm')),wh=Math.max(0,TBX.num('wh'));
 if(st!=='mfj'&&sen>1){sen=1;TBX.$('sen').value='1'}
 var agi=Math.max(0,w+o-adj);
 if(!agi&&!wh){TBX.$('out').innerHTML='<span class="err">Enter your wages or other income.</span>';return}
 var std=SD[st]+sen*ADD[st],useItm=itm>std,ded=useItm?itm:std;
 var senEach=Math.max(0,6000-0.06*Math.max(0,agi-SEN[st])),senDed=sen*senEach;
 var ti=Math.max(0,agi-ded-senDed),ft=fedTax(ti,st),tax=ft[0];
 var over=Math.max(0,agi-CT[st]),ctc=Math.max(0,kids*2200-50*Math.ceil(over/1000));
 var nonref=Math.min(ctc,tax),actc=Math.min(ctc-nonref,kids*1700,Math.max(0,0.15*(w-2500)));
 var owed=tax-nonref,bal=wh+actc-owed;
 var rows=[['Adjusted gross income',agi],[useItm?'Itemized deductions':'Standard deduction'+(sen?' (with age 65+ amount)':''),-ded]];
 if(sen)rows.push(['Senior deduction (65+)',-senDed]);
 rows.push(['Taxable income',ti],['Income tax before credits',tax]);
 if(kids)rows.push(['Child tax credit used against tax',-nonref],['Refundable child tax credit (ACTC)',-actc]);
 rows.push(['Tax after credits',owed-actc],['Withheld and paid',wh]);
 var tb=rows.map(function(r){return '<tr><td>'+r[0]+'</td><td>'+TBX.money(r2(r[1]))+'</td></tr>'}).join('');
 var big=bal>=0?'Estimated refund':'Estimated amount you owe';
 TBX.$('out').innerHTML='<div>'+big+'</div><div class="big">'+TBX.money(r2(Math.abs(bal)))+'</div>'+
 '<div class="stats"><div class="stat"><b>'+TBX.money(r2(owed-actc))+'</b><span>Federal tax after credits</span></div><div class="stat"><b>'+(agi?TBX.fmt(Math.max(0,owed)/agi*100,1):0)+'%</b><span>Effective tax rate</span></div><div class="stat"><b>'+Math.round(ft[1]*100)+'%</b><span>Tax bracket</span></div><div class="stat"><b>'+TBX.money(r2(nonref+actc))+'</b><span>Child tax credit</span></div></div>'+
 '<div class="scroll"><table class="tbl"><tbody>'+tb+'</tbody></table></div>'+
 '<div class="note">2026 IRS brackets and deductions (tax return filed in 2027). '+(useItm?'Your itemized deductions are larger than the '+TBX.money(std,0)+' standard deduction, so they are used.':'Using the '+TBX.money(std,0)+' standard deduction.')+'</div>';
}
['w','o','adj','kids','itm','wh'].forEach(function(id){TBX.$(id).addEventListener('input',calc)});
['st','sen'].forEach(function(id){TBX.$(id).addEventListener('change',calc)});
TBX.$('go').onclick=calc;calc();
""",
content="""
<h2>How to use the tax refund calculator</h2>
<p>This calculator estimates the federal income tax on your <b>2026 return</b>, the one you file in early 2027, and compares it with the tax already taken from your pay. If more was withheld than you owe, the difference comes back as a refund. If less was withheld, you have a balance to pay by the April 15, 2027 deadline.</p>
<p>The figures you need are on your W-2 forms, which employers send by the end of January:</p>
<ul>
<li><b>Wages, salary and tips</b>: box 1 of each W-2, added together. Box 1 is already lower than your salary if you paid into a traditional 401(k) or pre-tax health insurance, so don't subtract those again.</li>
<li><b>Federal income tax withheld</b>: box 2 of each W-2. Add any estimated tax payments you sent the IRS for 2026.</li>
<li><b>Other taxable income</b>: bank interest from a 1099-INT, unemployment benefits and similar income taxed at normal rates.</li>
<li><b>Adjustments</b>: deductions you get whether or not you itemize, such as a deductible IRA contribution, HSA money you paid in yourself (not through payroll) and up to $2,500 of student loan interest.</li>
<li><b>Age 65 or older</b> and <b>children under 17</b>: these bring the larger standard deduction, the new senior deduction and the child tax credit into the estimate.</li>
</ul>

<h2>How the refund is worked out</h2>
<span class="formula">Taxable income = wages + other income − adjustments − standard (or itemized) deduction − senior deduction</span>
<span class="formula">Refund = tax withheld + refundable credits − (income tax − child tax credit)</span>
<p><b>Standard deduction.</b> For 2026 the IRS set it at $16,100 for single filers, $32,200 for married couples filing jointly and $24,150 for heads of household. People aged 65 or older add $2,050 if unmarried or $1,650 per spouse if married. If your itemized deductions (mortgage interest, state and local taxes, gifts to charity) add up to more, the calculator uses them instead.</p>
<p><b>Senior deduction.</b> From 2025 to 2028, each person aged 65 or older can also deduct up to $6,000, on top of the standard or itemized deduction. It shrinks by 6% of income above $75,000 for single filers and $150,000 for joint filers, so it's gone at $175,000 and $250,000.</p>
<p><b>Tax brackets.</b> Taxable income is taxed in slices. For a married couple filing jointly in 2026, the first $24,800 is taxed at 10%, income up to $100,800 at 12%, up to $211,400 at 22%, up to $403,550 at 24%, up to $512,450 at 32%, up to $768,700 at 35% and the rest at 37%. Single filers move up at $12,400, $50,400, $105,700, $201,775, $256,225 and $640,600; heads of household at $17,700, $67,450, $105,700, $201,750, $256,200 and $640,600.</p>
<p><b>Child tax credit.</b> Each child under 17 with a Social Security number is worth up to $2,200, taken straight off your tax. The credit drops by $50 for each $1,000 (or part of $1,000) of income above $200,000, or $400,000 on a joint return. If the credit is bigger than your tax, up to $1,700 per child can still be paid to you as the additional child tax credit, limited to 15% of your earned income above $2,500.</p>

<h2>Worked example</h2>
<p>Take a married couple filing jointly with $85,000 of combined W-2 wages, two children aged 6 and 9, no other income and $4,500 of federal tax withheld during 2026.</p>
<ul>
<li>Taxable income: $85,000 − $32,200 standard deduction = <b>$52,800</b>.</li>
<li>Tax: 10% of $24,800 ($2,480) plus 12% of the next $28,000 ($3,360) = <b>$5,840</b>.</li>
<li>Child tax credit: 2 × $2,200 = $4,400, all of it used against the tax, leaving <b>$1,440</b> of tax for the year.</li>
<li>Refund: $4,500 withheld − $1,440 = <b>$3,060</b>.</li>
</ul>
<p>Their effective tax rate is 1.7% of income, even though their top bracket is 12%. Change the example: if one spouse were 66, the deduction would rise by $1,650 plus the $6,000 senior deduction, cutting the tax after credits to $522 and lifting the refund to $3,978.</p>

<h2>Tips before you file</h2>
<ul>
<li><b>Wait for every form.</b> W-2s, 1099s and your 1095 or brokerage statements arrive through January and into February. Filing before you have them all is the most common reason for an amended return.</li>
<li><b>A big refund isn't free money.</b> It's your own pay, held by the IRS without interest. If you expect a large refund again, change your W-4 and use the <a href="/paycheck-calculator/">paycheck calculator</a> to see how much more each payday would bring.</li>
<li><b>Owing more than about $1,000</b> can mean an underpayment penalty unless your withholding covered at least 90% of this year's tax or 100% of last year's (110% at higher incomes). Raise your withholding for 2027 if this calculator shows a balance due.</li>
<li><b>Compare itemizing.</b> Add up your mortgage interest, state and local taxes (within the federal cap) and gifts to charity, and enter the total. The calculator uses whichever is larger, so you can see at once whether itemizing helps.</li>
<li><b>File electronically with direct deposit.</b> The IRS says most e-filed returns with direct deposit are refunded within 21 days.</li>
</ul>

<h2>What this calculator doesn't cover</h2>
<p>It's an estimate for common W-2 situations, not a tax return. It leaves out the earned income tax credit, the $500 credit for other dependents, education and child care credits, the new deductions for tips, overtime and car loan interest (each with its own rules and income limits), self-employment tax, lower rates on long-term capital gains and qualified dividends, the alternative minimum tax and state income tax. It assumes everyone qualifies for the senior deduction and child tax credit as entered, and treats adjusted gross income as modified adjusted gross income, which is true for most people. Married filing separately is not included. Tax figures come from IRS Revenue Procedure 2025-32 and the 2025 tax law changes.</p>
""",
faq=[
("How big will my tax refund be in 2027?", "It's the federal tax withheld from your 2026 pay minus the tax you actually owe after credits. A married couple earning $85,000 with two children and $4,500 withheld owes $1,440 after the child tax credit, so they get about $3,060 back."),
("What is the standard deduction for 2026 tax returns?", "$16,100 for single filers and married people filing separately, $32,200 for married couples filing jointly and $24,150 for heads of household. People aged 65 or older add $2,050 (unmarried) or $1,650 per spouse (married)."),
("How does the $6,000 senior deduction work?", "For tax years 2025 to 2028, each person aged 65 or older can deduct up to $6,000 more, whether or not they itemize. It falls by 6% of income above $75,000 (single) or $150,000 (joint) and reaches zero at $175,000 and $250,000."),
("How much is the child tax credit for 2026?", "Up to $2,200 per child under 17 with a Social Security number. Up to $1,700 per child is refundable, depending on your earned income, and the credit shrinks by $50 per $1,000 of income above $200,000, or $400,000 for joint filers."),
("Why do I owe money this year when I got a refund last year?", "Usually because less tax was withheld than you owed: a new job, a second job, a raise, freelance income or a W-4 change. Losing a credit, such as a child turning 17, also raises your tax."),
]))
