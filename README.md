<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img alt="Marion Peter, Actuarial Engineer in Nairobi, Kenya. Reserving, IFRS 17, pricing and reinsurance data, in SQL, Python and R." src="assets/hero-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://maidenpeter.github.io/"><img alt="Portfolio" src="https://img.shields.io/badge/portfolio-maidenpeter.github.io-f0a63a?style=flat-square&labelColor=0f1b2d"></a>
  <a href="https://linkedin.com/in/marion-peter"><img alt="LinkedIn" src="https://img.shields.io/badge/linkedin-marion--peter-25a3a4?style=flat-square&labelColor=0f1b2d"></a>
  <a href="mailto:marionpeter@nuruops.com"><img alt="Email" src="https://img.shields.io/badge/email-marionpeter%40nuruops.com-ede7d8?style=flat-square&labelColor=0f1b2d"></a>
  <br>
  <img alt="SOA Affiliate Member" src="https://img.shields.io/badge/SOA-affiliate_member-9c9b94?style=flat-square&labelColor=0f1b2d">
  <img alt="Kenya Re Hackathon, 3rd place 2026" src="https://img.shields.io/badge/Kenya_Re_hackathon-3rd_place_2026-f0a63a?style=flat-square&labelColor=0f1b2d">
</p>

I build actuarial tools. Here I rebuild insurance markets from public data, test reserving methods until they break, and ship the result as an app you can open. Each project says whether it runs on public figures or a synthetic book.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/numbers-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/numbers-light.svg">
  <img alt="42,246 checks on Kenya's insurance data, none of them unexplained. 3 of 5 failed Kenyan insurers sat in my scorecard's bottom fifth a year before. 50%: paid chain ladder under-reserve after a 3-month, 30% payment slowdown. KSh 52.6bn lost on Kenyan motor underwriting, 2018 to 2025. 332 tests behind KilimoShield. 31% to 48% added in a year to Kenyan general insurers' estimates of reported claims, 2023 to 2025." src="assets/numbers-light.svg" width="100%">
</picture>

## Ask my work a question

My portfolio answers questions about Kenya's insurance market, about reserving, and about me, with a link to the evidence for every claim. It runs in the browser, with no server and no language model. Here it is answering "Has she done IBNR reserving?"

<a href="https://maidenpeter.github.io/ask/"><img src="assets/reels/reel-ask.webp" width="100%" alt="The Ask the data page: the question 'Has she done IBNR reserving?' and an answer listing the reserving work on the site, each item linked to its app or page"></a>

<p align="center"><a href="https://maidenpeter.github.io/ask/"><b>Ask it yourself</b></a></p>

## Featured work

Every moving picture below is a recording of the live app. Click one to open it.

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="https://maidenpeter.github.io/kenya-insurance/"><img src="assets/reels/reel-lossmap.webp" alt="Scrolling the Kenya Insurance Loss Map: combined ratio by class and year, 2018 to 2025"></a>
      <br><b>Kenya Insurance, Rebuilt</b>
      <br><sub>Every Kenyan general insurer, quarterly from Q4 2016, rebuilt from IRA returns. From 2018 to 2025, motor lost KSh 52.6bn on underwriting.</sub>
      <br><sub><a href="https://maidenpeter.github.io/kenya-insurance/">Live</a> &middot; <a href="https://github.com/maidenpeter/ira-kenya-insurance">Code</a> &middot; Python</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://maidenpeter.github.io/ira-kenya-reinsurance/page/kenya-cedant-scorecard.html"><img src="assets/reels/reel-scorecard.webp" alt="Scrolling the Kenya Cedant Scorecard and its back-test"></a>
      <br><b>Kenya Cedant Scorecard</b>
      <br><sub>Each insurer graded each year the way a reinsurer screens a cedant. Back-tested, it put 3 of the 5 insurers that failed since 2022 in its bottom fifth a year earlier.</sub>
      <br><sub><a href="https://maidenpeter.github.io/ira-kenya-reinsurance/page/kenya-cedant-scorecard.html">Live</a> &middot; <a href="https://github.com/maidenpeter/ira-kenya-reinsurance">Code</a> &middot; Python</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://maidenpeter.shinyapps.io/health-ibnr-lab/"><img src="assets/reels/reel-hil.webp" alt="Clicking through the Health IBNR Lab: the book, chain ladder against Bornhuetter-Ferguson, the bootstrap, and the backlog test"></a>
      <br><b>Health IBNR Lab</b>
      <br><sub>Chain ladder, Mack, Bornhuetter-Ferguson and a 5,000-run bootstrap on 64,646 synthetic medical claims, with the IFRS 17 liability for incurred claims.</sub>
      <br><sub><a href="https://maidenpeter.shinyapps.io/health-ibnr-lab/">Live</a> &middot; <a href="https://github.com/maidenpeter/health-ibnr-lab">Code</a> &middot; R, Shiny</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="https://kenya-reserve-check.streamlit.app/"><img src="assets/reels/reel-krc.webp" alt="Scrolling Kenya Reserve Check: each method's reserve against the booked reserve"></a>
      <br><b>Kenya Reserve Check</b>
      <br><sub>Chain ladder and Bornhuetter-Ferguson on the IFRS 17 claims tables Kenyan insurers publish, set against the reserves they booked.</sub>
      <br><sub><a href="https://kenya-reserve-check.streamlit.app/">Live</a> &middot; <a href="https://github.com/maidenpeter/kenya-reserve-check">Code</a> &middot; Python, Streamlit</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://instalment-persistency-lab.streamlit.app/"><img src="assets/reels/reel-ipl.webp" alt="Clicking through the Instalment Persistency Lab: who lapses, what it costs, and the early warning model"></a>
      <br><b>Instalment Persistency Lab</b>
      <br><sub>Lapses, claim-then-lapse anti-selection and premium leakage for health cover paid in installments, with an early warning model and a product levers simulator.</sub>
      <br><sub><a href="https://instalment-persistency-lab.streamlit.app/">Live</a> &middot; <a href="https://github.com/maidenpeter/instalment-persistency-lab">Code</a> &middot; DuckDB SQL, Python, R</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://maidenpeter.github.io/work/ifrs17-measurement/"><img src="assets/shots/ifrs17.webp" alt="IFRS 17 discounting: mean time to payment by line of business"></a>
      <br><b>IFRS 17 measurement</b>
      <br><sub>US$25.16bn of US industry claims reserves remeasured the way IFRS 17 requires, with discounting and a bootstrapped risk adjustment.</sub>
      <br><sub><a href="https://maidenpeter.github.io/work/ifrs17-measurement/">Live</a> &middot; <a href="https://github.com/maidenpeter/maidenpeter.github.io">Code</a> &middot; Python</sub>
    </td>
  </tr>
</table>

## Spotlight: KilimoShield

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/kilimo-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/kilimo-light.svg">
  <img alt="KilimoShield in three steps. The trigger: in an illustrative drought season the soil moisture index falls below 32 during flowering and the crop cover pays. The price: Njoro 8.6%, Kangundo 9.8%, Kimilili 10.0%, Imenti North 11.3%, and Bureti 17.9%, above the 12% ceiling, so not offered. The money: unallocated M-Pesa rows fall from about 39% to about 5%, and payouts go 70% to the farmer by M-Pesa and 30% to the member's SACCO loan." src="assets/kilimo-light.svg" width="100%">
</picture>

A parametric insurance product for Kenyan mixed farms, from the risk model to collecting the premium, built as a pitch-ready app in four chapters:

1. **The risk.** Ten years (2015 to 2024) of daily weather for five pilot wards, three payout layers (crop inputs, fodder gap, vet and health) under a seasonal cap, burn cost, and pricing per ward to a target loss ratio. A map of Kenya replays every measure as the record grew, year by year.
2. **A farmer's quote.** Ward, season, acres of maize, dairy cows and last season's practices give the price in one sentence. It updates live, says what moved it, and prints as a one-page quotation.
3. **Collecting the money.** It matches a messy M-Pesa paybill statement to SACCO members, sends every shilling down a waterfall (premium, overdue interest, loan, savings), and exports the underwriter bordereau.
4. **Trust and the numbers.** When a reading sits in the grey zone, lead farmers send geotagged photos, and their agreement unlocks the payout. A pilot calculator splits a season's premium between the platform, the insurer and the reinsurer.

<a href="https://kilimo-shield.streamlit.app/"><img src="assets/reels/reel-kilimo.webp" width="100%" alt="KilimoShield running: chapter 1 with the burn cost, premium rate and loss ratio for Njoro Ward, the map of the five pilot wards, then the quote, collection and trust chapters"></a>

<p align="center"><a href="https://kilimo-shield.streamlit.app/"><b>Open KilimoShield</b></a> &nbsp;&middot;&nbsp; <a href="https://github.com/maidenpeter/kilimo-shield">Code</a> &nbsp;&middot;&nbsp; Python, Streamlit &nbsp;&middot;&nbsp; <sub>Real weather, synthetic members, illustrative terms</sub></p>

## More 2026 builds

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/builds-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/builds-light.svg">
  <img alt="Four more builds from 2026. Lumira, claims documents read without guessing: upload, three OCR passes, every word scored, a person checks critical fields, signed Trust Certificate. CargoShield, a trust and risk layer for a cargo airline: air waybill or QR scan, genuine or suspicious, risk score 0 to 100 with reasons, HIGH goes to a person, cover quote from the score. Mapema, drought early warning for northern Kenya: forecast 1 to 3 months ahead, household decision in shillings, SMS in Kiswahili, works on a basic phone. Mizani, a complaints case system for the Advocates Complaints Commission built at the KISP x GDSAI 2026 hackathon: scan a QR code, speak the complaint in Kiswahili or English, case file ranked by harm and urgency, staff review and approve, SMS update at every step." src="assets/builds-light.svg" width="100%">
</picture>

<sub>The code for these four is private. Mapema and CargoShield are on my <a href="https://maidenpeter.github.io/">portfolio</a>, and I am glad to walk through any of them.</sub>

## More work

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="https://maidenpeter.github.io/ira-kenya-data/explorer/kenya-insurer-explorer.html"><img src="assets/shots/explorer.webp" alt="The Kenya Insurer Explorer: all general insurers in 2025, with premium, loss and combined ratios, underwriting against investments, and quarter by quarter"></a>
      <br><b>Kenya Insurance Data</b>
      <br><sub>The data under the Kenya series, checked 42,246 times, with an Insurer Explorer for any insurer and any year.</sub>
      <br><sub><a href="https://maidenpeter.github.io/ira-kenya-data/explorer/kenya-insurer-explorer.html">Explorer</a> &middot; <a href="https://github.com/maidenpeter/ira-kenya-data">Code</a> &middot; Python</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://maidenpeter.github.io/ira-kenya-insurance/page/kenya-insurance-reinsurance-flows.html"><img src="assets/shots/flows.webp" alt="Kenya Reinsurance Flows: the share of each class's premium ceded in 2025, and where the ceded premium comes from"></a>
      <br><b>Kenya Reinsurance Flows</b>
      <br><sub>Kenyan general insurers ceded KSh 66.6bn in 2025, 29.3% of what they wrote, by class, insurer and size.</sub>
      <br><sub><a href="https://maidenpeter.github.io/ira-kenya-insurance/page/kenya-insurance-reinsurance-flows.html">Live</a> &middot; <a href="https://github.com/maidenpeter/ira-kenya-insurance">Code</a> &middot; Python</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://maidenpeter.github.io/work/reserve-adequacy/"><img src="assets/shots/adequacy.webp" alt="Reserve adequacy test: estimates of reported claims raised by 31% to 48% a year, 2023 to 2025"></a>
      <br><b>Reserve adequacy test</b>
      <br><sub>Kenyan general insurers raised their estimates of claims already reported by 31% to 48% a year, 2023 to 2025. 18 of 30 did it every year.</sub>
      <br><sub><a href="https://maidenpeter.github.io/work/reserve-adequacy/">Live</a> &middot; <a href="https://github.com/maidenpeter/maidenpeter.github.io">Code</a> &middot; Python</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="https://maidenpeter.github.io/ira-kenya-insurance/page/kenya-claims-settlement.html"><img src="assets/shots/claims.webp" alt="Kenya Claims Settlement: liability claims outstanding at the end of each quarter, 2017 to 2026"></a>
      <br><b>Kenya Claims Settlement</b>
      <br><sub>In an average quarter of 2025, general insurers paid 11.7% of the liability claims open to them; life insurers paid 78.7%.</sub>
      <br><sub><a href="https://maidenpeter.github.io/ira-kenya-insurance/page/kenya-claims-settlement.html">Live</a> &middot; <a href="https://github.com/maidenpeter/ira-kenya-insurance">Code</a> &middot; Python</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://cargo-ops-lab.streamlit.app/"><img src="assets/shots/cargo-ops.webp" alt="Cargo Ops Lab: four rostering policies compared on the same disrupted arrivals"></a>
      <br><b>Cargo Ops Lab</b>
      <br><sub>A simulated import cargo terminal, from late freight to staffing each shift. Synthetic data.</sub>
      <br><sub><a href="https://cargo-ops-lab.streamlit.app/">Live</a> &middot; <a href="https://github.com/maidenpeter/cargo-ops-lab">Code</a> &middot; Python, Streamlit</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://maidenpeter.github.io/mpesa-statement-to-excel/"><img src="assets/shots/mpesa.webp" alt="M-Pesa Statement to Excel: a test statement read in the browser, with totals and a download button"></a>
      <br><b>M-Pesa Statement to Excel</b>
      <br><sub>M-Pesa PDF statements into a checked Excel workbook, in the browser, with nothing uploaded.</sub>
      <br><sub><a href="https://maidenpeter.github.io/mpesa-statement-to-excel/">Live</a> &middot; <a href="https://github.com/maidenpeter/mpesa-statement-to-excel">Code</a> &middot; JavaScript</sub>
    </td>
  </tr>
</table>

Also: **[Mafuriko](https://github.com/maidenpeter/mafuriko-cat-model)**, an explainable flood model for an underwriter, built for the Kenya Re risk modelling hackathon.

## How I work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/how-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/how-light.svg">
  <img alt="Rebuild before analysing: A regulator's table is a secondary source. Every IRA table is rebuilt from its parts and matched to the printed total first. Read across quarters: A return can add up and still be wrong. Twelve IRA returns fail against the same insurer's other quarters, so they are kept out of totals. Flag, never delete: Excluded rows stay in the data with a flag, so anyone can reverse or audit an exclusion. Say what it cannot tell you: Each page names its data and method before its first finding, and ends with its limits. Make it rerun: One command rebuilds each repository from the raw files, and GitHub Actions runs the tests on every push. Show my own errors: When a check catches a mistake of mine, the fix and what it changed are written up, not quietly patched." src="assets/how-light.svg" width="100%">
</picture>

<sub>The same rules, with the checks behind them, are on my <a href="https://maidenpeter.github.io/#method">portfolio</a>.</sub>

## Toolkit

- **Actuarial**: IBNR reserving (chain ladder, Mack, Bornhuetter-Ferguson, bootstrap), IFRS 17 data and measurement, pricing, parametric product design, persistency and claims experience analysis.
- **Reinsurance**: bordereaux, cession and recovery allocation, cedant screening, placement.
- **Code and data**:<br>![SQL](https://img.shields.io/badge/SQL-0f1b2d?style=flat-square) ![Python](https://img.shields.io/badge/Python-0f1b2d?style=flat-square&logo=python&logoColor=f0a63a) ![R](https://img.shields.io/badge/R-0f1b2d?style=flat-square&logo=r&logoColor=f0a63a) ![DuckDB](https://img.shields.io/badge/DuckDB-0f1b2d?style=flat-square&logo=duckdb&logoColor=f0a63a) ![Streamlit](https://img.shields.io/badge/Streamlit-0f1b2d?style=flat-square&logo=streamlit&logoColor=f0a63a) ![Shiny](https://img.shields.io/badge/Shiny-0f1b2d?style=flat-square) ![TypeScript](https://img.shields.io/badge/TypeScript-0f1b2d?style=flat-square&logo=typescript&logoColor=f0a63a) ![Excel VBA and Power Query](https://img.shields.io/badge/Excel_VBA,_Power_Query-0f1b2d?style=flat-square) ![Power BI](https://img.shields.io/badge/Power_BI-0f1b2d?style=flat-square) ![Git](https://img.shields.io/badge/Git-0f1b2d?style=flat-square&logo=git&logoColor=f0a63a)

## Education and recognition

- **BSc Actuarial Science**, Strathmore University, 2023. Second Class Honors (Upper Division).
- **MSc Data Science and Analytics** (Business Analytics), Strathmore University, in progress.
- **Society of Actuaries**: Affiliate Member since November 2026, sitting Exam P in March 2027.
- **Software Engineering Certificate**, Moringa School, 2025.
- **Kenya Re Hackathon**: 3rd place in the risk modelling challenge, 2026. 4th place, 2025.

<p>
<a href="mailto:marionpeter@nuruops.com"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contact-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/contact-light.svg">
  <img alt="Questions about any of this? Write to marionpeter@nuruops.com, or open the portfolio at maidenpeter.github.io." src="assets/contact-light.svg" width="100%">
</picture></a>
</p>

<p align="center"><sub><a href="mailto:marionpeter@nuruops.com">Email</a> &middot; <a href="https://maidenpeter.github.io/">Portfolio</a> &middot; <a href="https://linkedin.com/in/marion-peter">LinkedIn</a></sub></p>
