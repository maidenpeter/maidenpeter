<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img alt="Marion Peter, Actuarial Engineer in Nairobi, Kenya. Reserving, IFRS 17, pricing and reinsurance data, in SQL, Python and R." src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://maidenpeter.github.io/"><img alt="Portfolio" src="https://img.shields.io/badge/portfolio-maidenpeter.github.io-f0a63a?style=flat-square&labelColor=0f1b2d"></a>
  <a href="https://linkedin.com/in/marion-peter"><img alt="LinkedIn" src="https://img.shields.io/badge/linkedin-marion--peter-25a3a4?style=flat-square&labelColor=0f1b2d"></a>
  <a href="mailto:wmarionpeter@gmail.com"><img alt="Email" src="https://img.shields.io/badge/email-wmarionpeter%40gmail.com-ede7d8?style=flat-square&labelColor=0f1b2d"></a>
  <img alt="SOA Affiliate Member" src="https://img.shields.io/badge/SOA-affiliate_member-9c9b94?style=flat-square&labelColor=0f1b2d">
</p>

I am an actuarial analyst who builds tools. I spent three years at MUA, joining in 2022 as a data analyst intern and leaving in 2025 as Reserving Analyst. There I worked on IBNR for health, motor and non-motor classes, the reinsurance data mart, and the data behind the group's IFRS 17 results. Now I am Actuarial Engineer at NuruOps, building broker placement and premium tracking tools.

On GitHub I rebuild insurance markets from public data and test reserving methods until they break. Each project says whether it runs on public figures or a synthetic book.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/numbers-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/numbers-light.svg">
  <img alt="42,246 checks on Kenya's insurance data, none of them unexplained. 3 of 5 failed Kenyan insurers sat in my scorecard's bottom fifth a year before. 50%: paid chain ladder under-reserve after a 3-month, 30% payment slowdown. Weeks to days: to build IFRS 17 inputs at MUA, after I automated the work." src="assets/numbers-light.svg" width="100%">
</picture>

## Featured work

Click a picture to open the live page or app.

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="https://maidenpeter.github.io/kenya-insurance/"><img src="assets/shots/lossmap.webp" alt="Combined ratio by class and year for Kenya's general insurers, 2018 to 2025"></a>
      <br><b>Kenya Insurance, Rebuilt</b>
      <br><sub>Every Kenyan general insurer, quarterly from Q4 2016, rebuilt from IRA returns. From 2018 to 2025, motor lost KSh 52.6bn on underwriting.</sub>
      <br><sub><a href="https://maidenpeter.github.io/kenya-insurance/">Live</a> &middot; <a href="https://github.com/maidenpeter/ira-kenya-insurance">Code</a> &middot; Python</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://maidenpeter.github.io/ira-kenya-reinsurance/page/kenya-cedant-scorecard.html"><img src="assets/shots/scorecard.webp" alt="The Kenya Cedant Scorecard back-test: grades by year for insurers the regulator stepped into"></a>
      <br><b>Kenya Cedant Scorecard</b>
      <br><sub>Each insurer graded each year the way a reinsurer screens a cedant. Back-tested, it put 3 of the 5 insurers that failed since 2022 in its bottom fifth a year earlier.</sub>
      <br><sub><a href="https://maidenpeter.github.io/ira-kenya-reinsurance/page/kenya-cedant-scorecard.html">Live</a> &middot; <a href="https://github.com/maidenpeter/ira-kenya-reinsurance">Code</a> &middot; Python</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://maidenpeter.shinyapps.io/health-ibnr-lab/"><img src="assets/shots/hil.webp" alt="Health IBNR Lab backlog page: a 3-month, 30% payment slowdown makes chain ladder under-reserve by 50%"></a>
      <br><b>Health IBNR Lab</b>
      <br><sub>Chain ladder, Mack, Bornhuetter-Ferguson and a 5,000-run bootstrap on 64,646 synthetic medical claims, with the IFRS 17 liability for incurred claims.</sub>
      <br><sub><a href="https://maidenpeter.shinyapps.io/health-ibnr-lab/">Live</a> &middot; <a href="https://github.com/maidenpeter/health-ibnr-lab">Code</a> &middot; R, Shiny</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="https://kenya-reserve-check.streamlit.app/"><img src="assets/shots/reserve-check.webp" alt="A published claims development table with its development factors"></a>
      <br><b>Kenya Reserve Check</b>
      <br><sub>Chain ladder and Bornhuetter-Ferguson on the IFRS 17 claims tables Kenyan insurers publish, set against the reserves they booked.</sub>
      <br><sub><a href="https://kenya-reserve-check.streamlit.app/">Live</a> &middot; <a href="https://github.com/maidenpeter/kenya-reserve-check">Code</a> &middot; Python, Streamlit</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://instalment-persistency-lab.streamlit.app/"><img src="assets/shots/ipl.webp" alt="Instalment Persistency Lab home page: claims paid per shilling collected, stayers against lapsers"></a>
      <br><b>Instalment Persistency Lab</b>
      <br><sub>Lapses, claim-then-lapse anti-selection and premium leakage for health cover paid in installments, with a product levers simulator.</sub>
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

### Also built

- **[Kenya Insurance Data](https://github.com/maidenpeter/ira-kenya-data)**: the data under the Kenya series, checked 42,246 times, with an [Insurer Explorer](https://maidenpeter.github.io/ira-kenya-data/explorer/kenya-insurer-explorer.html) for any insurer and any year.
- **[Kenya Reinsurance Flows](https://maidenpeter.github.io/ira-kenya-insurance/page/kenya-insurance-reinsurance-flows.html)**: Kenyan general insurers ceded KSh 66.6bn in 2025, 29.3% of what they wrote.
- **[Reserve adequacy test](https://maidenpeter.github.io/work/reserve-adequacy/)**: 98 insurer-years from 35 Kenyan general insurers, from the regulator's claims statistics.
- **[Ask the data](https://maidenpeter.github.io/ask/)**: questions about Kenya's insurance market, answered in the browser with no server and no language model.
- **[Mafuriko](https://github.com/maidenpeter/mafuriko-cat-model)**: an explainable flood model for an underwriter, built for the Kenya Re catastrophe modeling hackathon.
- **[Cargo Ops Lab](https://cargo-ops-lab.streamlit.app/)**: a simulated import cargo terminal, from late freight to staffing each shift. [Code](https://github.com/maidenpeter/cargo-ops-lab)
- **[M-Pesa Statement to Excel](https://maidenpeter.github.io/mpesa-statement-to-excel/)**: M-Pesa PDF statements into a checked Excel workbook, in the browser, with nothing uploaded. [Code](https://github.com/maidenpeter/mpesa-statement-to-excel)

## Experience

**Actuarial Engineer**, NuruOps Limited &nbsp;<sub>2025 to now</sub><br>Built Premium Pulse, a platform in pilot that supports broker placement and tracks insurance premiums daily, and wrote its rating engine for medical, motor and travel cover. Designed a parametric agricultural insurance product.

**Reserving Analyst**, MUA Group &nbsp;<sub>2024 to 2025</sub><br>Calculated IBNR for health, motor and non-motor classes with chain ladder and Bornhuetter-Ferguson, and ran reserve adequacy tests on the results. Automated all claims triangles in Excel VBA, from hours to a few minutes. Supported IFRS 17 reporting at group level.

**Actuarial Analyst**, MUA Kenya &nbsp;<sub>2023 to 2024</sub><br>Built the reinsurance data mart that matched system reinsurance shares to amounts already paid in bordereaux. Built the inputs fed into Moody's RiskIntegrity for IFRS 17, then automated them, from weeks to a few days.

**Data Analyst Intern**, MUA Kenya &nbsp;<sub>2022 to 2023</sub><br>Monthly claims reports, loss ratios by client and intermediary, and Power BI dashboards.

## Toolkit

- **Actuarial**: IBNR reserving (chain ladder, Mack, Bornhuetter-Ferguson, bootstrap), IFRS 17 data and measurement, pricing, persistency and claims experience analysis.
- **Reinsurance**: bordereaux, cession and recovery allocation, cedant screening.
- **Code and data**:<br>![SQL](https://img.shields.io/badge/SQL-0f1b2d?style=flat-square) ![Python](https://img.shields.io/badge/Python-0f1b2d?style=flat-square&logo=python&logoColor=f0a63a) ![R](https://img.shields.io/badge/R-0f1b2d?style=flat-square&logo=r&logoColor=f0a63a) ![DuckDB](https://img.shields.io/badge/DuckDB-0f1b2d?style=flat-square&logo=duckdb&logoColor=f0a63a) ![Streamlit](https://img.shields.io/badge/Streamlit-0f1b2d?style=flat-square&logo=streamlit&logoColor=f0a63a) ![Shiny](https://img.shields.io/badge/Shiny-0f1b2d?style=flat-square) ![Excel VBA and Power Query](https://img.shields.io/badge/Excel_VBA,_Power_Query-0f1b2d?style=flat-square) ![Power BI](https://img.shields.io/badge/Power_BI-0f1b2d?style=flat-square) ![Moody's RiskIntegrity](https://img.shields.io/badge/Moody%27s_RiskIntegrity-0f1b2d?style=flat-square) ![Git](https://img.shields.io/badge/Git-0f1b2d?style=flat-square&logo=git&logoColor=f0a63a)

## Education and recognition

- **Bachelor of Business Science, Actuarial Science**, Strathmore University, 2023. Second Class Honors (Upper Division).
- **MSc Data Science and Analytics** (Business Analytics), Strathmore University, in progress.
- **Society of Actuaries**: Affiliate Member since November 2026, sitting Exam P in March 2027.
- **Software Engineering Certificate**, Moringa School, 2025.
- **Kenya Re Hackathon**: 3rd place in the risk modeling challenge, 2026. 4th place, 2025.

<p align="center"><sub>Open to actuarial, reserving and reinsurance roles. The fastest way to reach me is <a href="mailto:wmarionpeter@gmail.com">email</a>.</sub></p>
