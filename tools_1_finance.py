from helpers import field, select, fields, buttons, btn, RESULT

TOOLS = []

# ---------------------------------------------------------------- Mortgage
TOOLS.append(dict(
slug="mortgage-calculator", cat="finance", icon="🏠", name="Mortgage Calculator",
short="Monthly payment with taxes, insurance, PMI and a full amortization schedule.",
keywords=["home loan", "house payment", "piti", "amortization"],
title="Mortgage Calculator with Taxes, PMI & Amortization Schedule | Toolboxar",
meta="Free mortgage calculator: estimate your monthly payment including property tax, home insurance, PMI and HOA, plus a full amortization schedule you can download as CSV.",
h1="Mortgage Calculator",
sub="Estimate your full monthly house payment (PITI) and see how every payment splits between principal and interest.",
related=["loan-calculator", "debt-to-income-calculator", "rent-vs-buy-calculator", "compound-interest-calculator"],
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
related=["auto-loan-calculator", "mortgage-calculator", "credit-card-payoff-calculator", "debt-payoff-calculator", "currency-converter"],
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
related=["loan-calculator", "debt-to-income-calculator", "salary-to-hourly-calculator", "credit-card-payoff-calculator"],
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
related=["retirement-calculator", "loan-calculator", "salary-to-hourly-calculator", "percentage-calculator", "currency-converter"],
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
meta="Find out how many months it takes to pay off your credit card and how much interest you'll pay, or the payment needed to be debt-free by a target date.",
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
related=["mortgage-calculator", "rent-vs-buy-calculator", "loan-calculator", "salary-to-hourly-calculator"],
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
related=["mortgage-calculator", "debt-to-income-calculator", "compound-interest-calculator", "retirement-calculator"],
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
related=["time-card-calculator", "debt-to-income-calculator", "percentage-calculator", "compound-interest-calculator", "currency-converter"],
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
related=["compound-interest-calculator", "salary-to-hourly-calculator", "rent-vs-buy-calculator", "loan-calculator"],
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
