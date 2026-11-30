"""Batch 03 pin specs (built Mon 30 Nov 2026 in the Etsy chat, because the Monday run was switched off): 39 pins for 1-13 Dec 2026, 3 a day.
Allocation: established products networth, planner, portfolio, endoflife, bookkeeping 4 each, smallbiz 3; the 7 invoice-template
trades 2 each (shared 'Invoice Templates UK' board); OwnDesk Trader 2 (its launch pins run to 6 Dec, so per its registry notes
these 2 are dated 7 Dec or later via "not_before").
Bookkeeping is 'style: bold': 3 of its 4 pins use the bold template.
Planner: never the phrase "12 Week Year" (US trademark filing).
Every number on a pin is read from tools/screens/ (example data), earlier specs or the registry notes.
Dict order sets the round-robin, which spreads the shared invoice board to at most twice a day."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, "screens") + "/"
REG = json.load(open(os.path.join(HERE, "products.json")))["products"]
GS = " Instant download for Google Sheets and Excel."
END = {
    "networth": " Planning tool, not financial advice.",
    "portfolio": " Tracking tool, not financial advice.",
    "smallbiz": " Tracking tool, not financial advice.",
    "endoflife": " An organiser, not legal advice.",
    "bookkeeping": " Record-keeping tool, not tax advice.",
    "planner": "",
    "owndesk": " A record-keeping and statistics tool, not investment advice.",
}
INV_END = " Invoice template, not tax advice."
EOL_BADGE = "Fillable PDF · Printable · Tracker"
BK_CTA = "UK Bookkeeping & Self Assessment Tracker"
INV_FOOT = "Quote · Invoice · Payments · Instant download"


def P(key, pins):
    r = REG[key]
    assert r["live"] and r["link"], key
    end = END.get(key, INV_END)
    for p in pins:
        p["desc"] = p["desc"] + end
    return dict(board=r["board"], link=r["link"], kw=r["kw"], pins=pins)


PRODUCTS = {
 "networth": P("networth", [
    dict(template="closeup", screen=S + "networth/drivers.png", crop=(0, 0, 0.55, 1),
         callout_label="THE 10-YEAR FORECAST, EXPLAINED", callout_value="What drives it",
         title_overlay="See what's driving it", accent="driving", sub="Compounding, saving, property and debt paid off",
         note="Example figures from the included sample data",
         title="Net Worth Forecast Spreadsheet: See What's Driving Your 10-Year Number",
         desc="The forecast doesn't just give one number: it shows what drives the change in your net worth, from compounding and saving "
              "to property and debt paid off, 1, 5 and 10 years ahead. Example and blank files, £ and $ versions." + GS),
    dict(template="statement", statement="Plan the year before it happens.", sub="Net worth tracker with Future Plans",
         product="Net Worth Tracker & Financial Planner", screen=S + "networth/plans.png",
         title="Net Worth Tracker with Future Plans: Map 2027's Life Changes First",
         desc="Add dated changes in Future Plans, such as a pay drop for maternity leave, nursery fees or a bigger pension contribution, "
              "and see each month's effect and the 10-year difference before the year starts." + GS),
    dict(template="closeup", screen=S + "networth/tax.png", crop=(0, 0, 0.5, 1),
         callout_label="UK VERSION", callout_value="£100,000 check",
         title_overlay="Your take-home pay, worked out", accent="take-home", sub="Beside your net worth and forecast",
         note="Example figures from the included sample data",
         title="Net Worth Tracker UK: Take-Home Pay and the £100,000 Check Built In",
         desc="The UK version works out take-home pay and checks the £100,000 income level, beside your net worth, cash flow "
              "and 10-year forecast. GBP and USD files included; the take-home sheet is in the UK version." + GS),
    dict(template="seasonal", big="2027", title_overlay="Start 2027 with one number", accent="one number",
         sub="Your net worth, tracked monthly", product="Net Worth Tracker 2027", screen=S + "networth/dash.png",
         title="Net Worth Tracker 2027: Start the New Year Knowing Your Number",
         desc="Type your month-end balances each month and see your net worth, liquid net worth and a 10-year forecast update. "
              "A simple way to start 2027 with every account in one place." + GS),
 ]),
 "invoices-plumber": P("invoices-plumber", [
    dict(template="hero", tag="PLUMBING · HEATING", title_overlay="Boiler quotes in minutes", accent="Boiler",
         sub="Gas Safe and WaterSafe numbers on every quote", screen=S + "invoices-plumber/quote-page.png", footer=INV_FOOT,
         title="Plumber Invoice Template UK: Boiler and Heating Quotes in Minutes",
         desc="Pick boiler services, combi swaps, landlord gas safety records and radiator jobs from your own price list to build a quote, "
              "print it as an A4 PDF and turn it into an invoice when the job's agreed. No macros." + GS),
    dict(template="statement", statement="Know which jobs are still unpaid.", sub="Plumbing invoice template UK",
         product="Plumbing Invoice Template", screen=S + "invoices-plumber/dashboard.png",
         title="Plumbing Invoice Template UK: Track Unpaid and Overdue Jobs",
         desc="The dashboard shows what you've quoted, invoiced and been paid, what's still outstanding and what's overdue, "
              "so chasing payment takes a glance. Labour lines can carry the CIS deduction for site work. No macros." + GS),
 ]),
 "invoices-electrician": P("invoices-electrician", [
    dict(template="features", kicker="Electrician invoice template", title_overlay="EICRs to EV chargers", accent="EV chargers",
         screen=S + "invoices-electrician/price-list.png", bullets=["EICRs by size of home", "Consumer unit swaps",
         "EV charger installs", "NICEIC and Part P on quotes"],
         title="Electrician Invoice Template UK: EICR, Consumer Unit and EV Charger Prices",
         desc="An electrician's quote and invoice template with a ready price list for EICRs, consumer units, EV chargers, sockets "
              "and rewires. Your NICEIC number and Part P registration print on every quote. No macros." + GS),
    dict(template="hero", tag="ELECTRICIANS", title_overlay="Set up in a few steps", accent="few steps",
         sub="Your details, prices and clients, once", screen=S + "invoices-electrician/start-steps.png", footer=INV_FOOT,
         title="Electrician Quote and Invoice Template: Set Up Once, Quote Every Job",
         desc="Enter your business details, registrations and price list once, add your clients, then every quote and invoice "
              "fills in from them. Agreed quotes become invoices in one step. No macros." + GS),
 ]),
 "endoflife": P("endoflife", [
    dict(template="features", kicker="End of life planner UK", title_overlay="Pensions and policies, listed", accent="listed",
         screen=S + "endoflife/pensions.png", bullets=["Workplace and private pensions", "Life cover and policies",
         "Who to contact for each", "Reviewed once a year"], badge=EOL_BADGE,
         title="End of Life Planner UK: List Your Pensions and Policies in One Place",
         desc="Write down every pension and policy your family would need to find: the provider, the reference and who to contact. "
              "The linked tracker reminds you when your yearly review is due."),
    dict(template="statement", statement="Written for every UK nation.", sub="If I die binder UK",
         product="UK End of Life Planner", screen=S + "endoflife/nations.png", badge=EOL_BADGE,
         title="If I Die Binder UK: Written for England, Wales, Scotland and Northern Ireland",
         desc="Probate and confirmation work differently across the UK, so the planner explains the steps for England and Wales, "
              "Scotland and Northern Ireland. Fillable A4 PDF, a printable copy and a linked tracker."),
    dict(template="hero", tag="UK WILL TEMPLATES INCLUDED", title_overlay="Your wishes, written down", accent="wishes",
         sub="With signing guidance for each nation", screen=S + "endoflife/will.png", badge=EOL_BADGE,
         footer="Instant download · A4",
         title="End of Life Planner UK with Will Templates and Signing Guidance",
         desc="Includes UK will templates with signing guidance for each nation, alongside the planner for your contacts, accounts, "
              "pensions and wishes. Calm, practical and kept in one place."),
    dict(template="seasonal", big="2027", title_overlay="A calm job before January", accent="calm",
         sub="Get your affairs in order", product="UK End of Life Planner", screen=S + "endoflife/checklist.png",
         badge="Fillable PDF · Printable · Instant download",
         title="End of Life Planner UK: A Calm Job for the Weeks Before 2027",
         desc="The quiet days at the end of the year are a good time to write down what your family would need: who to call, "
              "where things are and what you'd want. Work through it at your own pace."),
 ]),
 "invoices-builder": P("invoices-builder", [
    dict(template="hero", tag="BUILDERS · SUBCONTRACTORS", title_overlay="Site quotes, priced per m²", accent="per m²",
         sub="Your UTR printed on every invoice", screen=S + "invoices-builder/quote-page.png", footer=INV_FOOT,
         title="Builder Quote Template UK: Price Site Work Per m² and by Day Rate",
         desc="Build quotes from trade day rates, brickwork and blockwork per m², foundations per metre and skip or scaffold hire, "
              "then turn them into invoices with your UTR printed underneath. No macros." + GS),
    dict(template="features", kicker="CIS invoice template UK", title_overlay="CIS and reverse charge, done", accent="reverse charge",
         screen=S + "invoices-builder/invoice-totals.png", bullets=["20% CIS on labour lines", "Materials left out of CIS",
         "Reverse charge VAT wording", "Amount due worked out"],
         title="Construction Invoice Template UK: CIS Deduction and Reverse Charge VAT",
         desc="For subcontractors: mark each line as labour or materials and the invoice takes the CIS deduction from labour only, "
              "adds the domestic reverse charge wording and shows the amount due. No macros." + GS),
 ]),
 "bookkeeping": P("bookkeeping", [
    dict(template="bold", bg="teal", hook="Driving for work? Your miles add up.", accent="miles add up.",
         answer="55p a mile for the first 10,000", screen=S + "bookkeeping/mileage.png", cta=BK_CTA,
         badge="2026/27 rates · Google Sheets + Excel",
         title="Bookkeeping Spreadsheet UK with a Mileage Log for Business Driving",
         desc="Log each business journey and the mileage sheet works out the claim at 55p a mile for the first 10,000 miles, "
              "then feeds it into your Year-End Summary. For sole traders and landlords." + GS),
    dict(template="bold", tag="IF YOUR INCOME IS OVER £30,000", hook="Making Tax Digital in April 2027: are your records ready?",
         accent="records ready?", answer="Quarterly totals laid out for you", screen=S + "bookkeeping/quarterly.png", cta=BK_CTA,
         title="Self Assessment Spreadsheet UK: Quarterly Totals Before Making Tax Digital",
         desc="If your self-employment or property income is over £30,000, Making Tax Digital starts in April 2027. "
              "The tracker lays out your income and costs in quarterly totals so you can see where you stand." + GS),
    dict(template="bold", hook="VAT registered? Let the spreadsheet split it out.", accent="split it out.",
         answer="VAT kept apart for you", screen=S + "bookkeeping/vat.png", cta=BK_CTA,
         title="Small Business Bookkeeping Spreadsheet UK with VAT Split Out",
         desc="If you're VAT registered, the tracker keeps VAT separate from your income and costs, so your profit figures "
              "and your Year-End Summary use the right amounts." + GS),
    dict(template="seasonal", big="31 Jan", title_overlay="Two months to Self Assessment", accent="Self Assessment",
         sub="Your totals, laid out by box", product="Bookkeeping & Self Assessment Tracker",
         screen=S + "bookkeeping/yearend.png",
         title="Self Assessment Spreadsheet UK: Your Totals by Box Before 31 January",
         desc="With the 31 January deadline ahead, log the year's income, costs, mileage and use of home and the Year-End Summary "
              "lays out your totals by Self Assessment box." + GS),
 ]),
 "invoices-cleaning": P("invoices-cleaning", [
    dict(template="hero", tag="CLEANERS", title_overlay="Quotes from the room count", accent="room count",
         sub="Regular, deep and end of tenancy", screen=S + "invoices-cleaning/quote-page.png", footer=INV_FOOT,
         title="Cleaning Quote Template UK: Price Any Home From Its Room Count",
         desc="Enter the bedrooms, bathrooms and other rooms, choose regular, deep or end of tenancy and how often, add extras, "
              "and the calculator prices the clean with your weekly and fortnightly discounts. No macros." + GS),
    dict(template="statement", statement="Holiday let changeovers, priced and invoiced.", sub="Cleaning invoice template UK",
         product="Cleaning Invoice Template", screen=S + "invoices-cleaning/price-list.png",
         title="Cleaning Invoice Template UK for Holiday Let Changeovers and Extras",
         desc="The price list covers regular and deep cleans, end of tenancy, holiday let changeovers and extras like ovens and carpets. "
              "Your insurance and DBS details print on every quote. No macros." + GS),
 ]),
 "portfolio": P("portfolio", [
    dict(template="hero", tag="ISA · PENSION · CRYPTO · PROPERTY", title_overlay="Every account, one view", accent="one view",
         sub="Value, gain and real return a year", screen=S + "portfolio/kpi.png",
         title="Investment Tracker Spreadsheet UK: ISA, Pension and Crypto in One View",
         desc="Put your ISA, pension, crypto exchange, savings and property in one workbook and see total value, gain, income, "
              "fees and a money-weighted return a year." + GS),
    dict(template="statement", statement="Paste your broker's export. Done.", sub="Portfolio tracker with CSV import",
         product="Investment Portfolio Tracker", screen=S + "portfolio/import.png",
         title="Portfolio Tracker Spreadsheet: Paste Your Broker's CSV and Map It Once",
         desc="Paste your broker's export, map the columns once and the trades land in your tracker. Unknown tickers are flagged, "
              "not guessed." + GS),
    dict(template="closeup", screen=S + "portfolio/kpi.png", callout_label="EXAMPLE: RETURN A YEAR, WHOLE PORTFOLIO",
         callout_value="+7.1%", title_overlay="Deposits don't flatter it", accent="flatter",
         sub="A money-weighted return a year", note="Example data shown (included sample portfolio)",
         title="Investment Return Tracker Spreadsheet: A Return That Deposits Don't Flatter",
         desc="Adding money makes a portfolio look bigger, not better. The tracker's money-weighted return a year allows for deposits "
              "and withdrawals, for the whole portfolio and each account." + GS),
    dict(template="seasonal", big="2027", title_overlay="Review your year of investing", accent="year",
         sub="Value, gain, fees and income", product="Investment Portfolio Tracker", screen=S + "portfolio/table.png",
         title="Year-End Investment Review Spreadsheet: Gain, Fees and Income by Account",
         desc="Close the year with every account in one table: value, amount invested, gain, income and fees paid, "
              "plus your return a year by asset class." + GS),
 ]),
 "invoices-gardener": P("invoices-gardener", [
    dict(template="statement", statement="Hedges by the metre, turf by the m².", sub="Landscaping invoice template UK",
         product="Landscaping Invoice Template", screen=S + "invoices-gardener/price-list.png",
         title="Gardener Invoice Template UK: Hedges by the Metre, Turf by the m²",
         desc="A gardener's price list ready to edit: mowing, hedge cutting per metre, turfing per m², clearance day rates, "
              "patios and fencing. Your waste carrier licence prints on every quote. No macros." + GS),
    dict(template="closeup", screen=S + "invoices-gardener/dashboard.png", crop=(0, 0, 0.64, 0.42),
         callout_label="SEE AT A GLANCE", callout_value="Paid · Overdue",
         title_overlay="Know who still owes you", accent="owes", sub="Quoted, invoiced, paid and outstanding",
         note="Example data shown",
         title="Landscaping Invoice Tracker UK: See Which Garden Jobs Are Still Unpaid",
         desc="The dashboard shows what you've quoted, invoiced and been paid, what's outstanding and what's overdue, "
              "so you know which customers to chase. No macros." + GS),
 ]),
 "smallbiz": P("smallbiz", [
    dict(template="features", kicker="Small business profit tracker", title_overlay="Goal against your pace", accent="pace",
         screen=S + "smallbiz/pace.png", bullets=["Sales and gross profit", "Net profit and take-home",
         "This year at your current pace", "Checked every month"],
         title="Small Business Profit Tracker: Your Goal Against This Year's Pace",
         desc="See this year's sales, gross profit, net profit and take-home at your current pace beside the goal you set, "
              "line by line, updated as you log." + GS),
    dict(template="hero", tag="SMALL BUSINESS", title_overlay="Profit, not just sales", accent="Profit",
         sub="Monthly profit and loss, worked out", screen=S + "smallbiz/chart.png",
         title="Monthly Profit and Loss Spreadsheet: See Profit, Not Just Sales",
         desc="Log sales and costs and see a monthly profit and loss, your estimated take-home and a pace check against your goal, "
              "all in one workbook." + GS),
    dict(template="seasonal", big="2027", title_overlay="Plan next year's sales now", accent="sales",
         sub="From the take-home you want", product="Small Business Profit Tracker", screen=S + "smallbiz/dashtop.png",
         title="Small Business Planner 2027: Work Out Next Year's Sales From Your Take-Home",
         desc="Start from the take-home you want for 2027 and the tracker sets the sales you need a year, a month and a week, "
              "then checks your pace every month." + GS),
 ]),
 "invoices-handyman": P("invoices-handyman", [
    dict(template="hero", tag="HANDYMEN · ODD JOBS", title_overlay="Small jobs, properly priced", accent="properly priced",
         sub="Minimum call charge built in", screen=S + "invoices-handyman/quote-lines.png", footer=INV_FOOT,
         title="Handyman Quote Template UK: Small Jobs with a Minimum Call Charge",
         desc="Quote small jobs without losing money on them: half and full day rates, a minimum call charge and fixed prices "
              "for flat-pack, TV mounting, shelves and doors. Edit the example prices to your own. No macros." + GS),
    dict(template="closeup", screen=S + "invoices-handyman/dashboard.png", crop=(0, 0, 0.64, 0.42),
         callout_label="SEE AT A GLANCE", callout_value="Paid · Overdue",
         title_overlay="Every job, paid or not", accent="paid", sub="Quoted, invoiced and outstanding",
         note="Example data shown",
         title="Handyman Invoice Tracker UK: See Which Jobs Are Paid and Overdue",
         desc="The dashboard shows what you've quoted, invoiced and been paid, plus anything outstanding or overdue. "
              "Your insurance and DBS details print on every quote. No macros." + GS),
 ]),
 "planner": P("planner", [
    dict(template="hero", tag="2027 GOAL PLANNING", title_overlay="Four 12-week blocks", accent="12-week",
         sub="A weekly pace check for every goal", screen=S + "planner/dash.png", footer="UK + US dates · Instant download",
         title="12 Week Planner 2027: Plan the Year as Four 12-Week Blocks",
         desc="Split 2027 into four 12-week blocks with a review week after each. Break goals into tasks with hour estimates "
              "and see each week whether you're on pace." + GS),
    dict(template="features", kicker="12 week goal planner spreadsheet", title_overlay="A 2-minute Sunday check-in", accent="Sunday",
         screen=S + "planner/weekly.png", bullets=["Book next week's hours", "Tick up to 8 habits",
         "Weekly score from hours done", "Review week every block"],
         title="12 Week Goal Planner: A 2-Minute Sunday Check-In for 2027",
         desc="Each Sunday, book next week's hours, tick your habits and get a score from hours done against hours planned. "
              "Small, steady weeks toward your 2027 goals." + GS),
    dict(template="statement", statement="Time gone against work done.", sub="12 week goal planner",
         product="12 Week Goal Planner 2027", screen=S + "planner/checks.png",
         title="Goal Planner Spreadsheet 2027: Time Gone Against Work Done Each Week",
         desc="See how much of the block has gone against how much of the work is done, how many hours are left and how many "
              "to book this week." + GS),
    dict(template="seasonal", big="4 Jan", title_overlay="Ready for the first Monday", accent="first Monday",
         sub="Starts Monday 4 January 2027", product="12 Week Goal Planner 2027", screen=S + "planner/dash.png",
         title="New Year Goal Planner 2027: Ready to Start Monday 4 January",
         desc="Set up your goals over the holidays and start on Monday 4 January 2027, or pick your own start date. "
              "Up to 6 goals, each broken into tasks with a weekly pace." + GS),
 ]),
 "invoices-sole-trader": P("invoices-sole-trader", [
    dict(template="features", kicker="Invoice template UK", title_overlay="Any service, one workbook", accent="one workbook",
         screen=S + "invoices-sole-trader/price-list.png", bullets=["Your own price list", "Quotes saved as PDF",
         "Payments logged as they land", "VAT threshold check"],
         title="Sole Trader Invoice Template UK: Quotes, Invoices and Payments for Any Service",
         desc="Add your own services to the price list, quote clients, save quotes as PDFs, turn them into invoices and log payments. "
              "A VAT threshold check sits on the dashboard. No macros." + GS),
    dict(template="statement", statement="Quote it, invoice it, get paid.", sub="Sole trader invoice template",
         product="Sole Trader Invoice Template", screen=S + "invoices-sole-trader/quote-page.png",
         title="Invoice and Quote Template UK for Freelancers and Sole Traders",
         desc="One workbook takes a job from quote to paid: pick lines from your price list, print an A4 quote, convert it to an "
              "invoice and record the payment. No macros." + GS),
 ]),
 "owndesk": P("owndesk", [
    dict(template="features", kicker="Offline trading journal", title_overlay="Check your rules first", accent="rules",
         screen=S + "owndesk/checklist.png", not_before="2026-12-07", badge="Offline app · Excel / Sheets version",
         bullets=["Score each setup on your rules", "R, pips and £ side by side", "Strategy health verdicts",
                  "One-time download, works offline"],
         title="Trading Journal App: Score Every Setup Against Your Own Rules",
         desc="A pre-trade checklist scores each setup against the rules you write, then the journal records every result in R, "
              "pips and £ side by side, with n on every stat. One-time download that works offline; no subscription."),
    dict(template="closeup", screen=S + "owndesk/dashboard-kpis.png", crop=(0, 0, 0.5, 1), not_before="2026-12-07",
         callout_label="EXAMPLE: NET R OVER 30 TRADES", callout_value="+5.89R",
         title_overlay="Every result in R, pips and £", accent="R", sub="With n on every stat",
         note="Fictional demo data shown",
         title="Forex Trading Journal: Results in R, Pips and £ with n on Every Stat",
         desc="See net R, pips and £ together, with the number of trades behind every figure and a 'small sample' label under 20. "
              "The example shows fictional demo data. Also sold as an Excel and Google Sheets journal."),
 ]),
}
