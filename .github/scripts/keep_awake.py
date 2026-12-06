"""Visit each live demo and press Streamlit's wake button if the app has gone to sleep,
so a recruiter who clicks "Live" on the profile never lands on a sleeping app."""
from playwright.sync_api import sync_playwright

APPS = [
    "https://kilimo-shield.streamlit.app/",
    "https://instalment-persistency-lab.streamlit.app/",
    "https://kenya-reserve-check.streamlit.app/",
    "https://cargo-ops-lab.streamlit.app/",
    "https://maidenpeter.shinyapps.io/health-ibnr-lab/",
]

failed = []
with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome")
    for url in APPS:
        page = browser.new_page()
        try:
            page.goto(url, timeout=90_000, wait_until="domcontentloaded")
            page.wait_for_timeout(8_000)
            wake = page.get_by_role("button", name="Yes, get this app back up!")
            if wake.count():
                wake.first.click()
                page.wait_for_timeout(60_000)
                print("woke  ", url)
            else:
                print("awake ", url)
        except Exception as exc:  # report every app, then fail the run
            failed.append(url)
            print("failed", url, exc)
        page.close()
    browser.close()

raise SystemExit(1 if failed else 0)
