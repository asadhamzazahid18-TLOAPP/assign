# Amazon Chocolate Scraper — Selenium Version (CSV Output)
import time
import random
import re
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


# ── Config ────────────────────────────────────────────────────────────────────
SEARCH_URL = "https://www.amazon.com/s?k=chocolates"
MAX_PAGES = 3
OUTPUT_CSV = "amazon_chocolates.csv"
INCLUDE_URL = False   # Set to True if you want a Product URL column
# ─────────────────────────────────────────────────────────────────────────────


def build_driver() -> webdriver.Chrome:
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()), options=options
    )
    driver.execute_cdp_cmd(
        "Page.addScriptToEvaluateOnNewDocument",
        {"source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"},
    )
    return driver


# ── Extraction helpers ────────────────────────────────────────────────────────

def get_title(card) -> str:
    try:
        el = card.find_element(
            By.CSS_SELECTOR, "[data-cy='title-recipe'] h2 span")
        return el.text.strip()
    except Exception:
        pass
    try:
        el = card.find_element(By.CSS_SELECTOR, "h2 span")
        return el.text.strip()
    except Exception:
        return "N/A"


def get_price(card, driver) -> str:
    """
    price-recipe is empty for PK locale (items not shipped to Pakistan).
    The only price available is inside secondary-offer-recipe, e.g.:
      "No featured offers availablePKR 6,908.04(24 new offers)"
    We extract the PKR amount from there.
    """
    # Strategy 1: standard price-recipe (works for US locale)
    try:
        block = card.find_element(By.CSS_SELECTOR, "[data-cy='price-recipe']")
        # Try .a-offscreen first (hidden span, need JS)
        try:
            offscreen = block.find_element(By.CSS_SELECTOR, ".a-offscreen")
            price = driver.execute_script(
                "return arguments[0].textContent;", offscreen).strip()
            if price:
                return price
        except Exception:
            pass
        # Try whole + fraction
        try:
            whole = block.find_element(
                By.CSS_SELECTOR, ".a-price-whole").text.strip().rstrip(".")
            fraction = block.find_element(
                By.CSS_SELECTOR, ".a-price-fraction").text.strip()
            if whole:
                return f"${whole}.{fraction}"
        except Exception:
            pass
    except Exception:
        pass

    # Strategy 2: secondary-offer-recipe — e.g. "PKR 6,908.04"
    try:
        sec = card.find_element(
            By.CSS_SELECTOR, "[data-cy='secondary-offer-recipe']")
        text = sec.text.strip()
        # Match PKR / USD / £ / € amounts
        m = re.search(r'(PKR|USD|£|€|\$)\s?([\d,]+(?:\.\d{1,2})?)', text)
        if m:
            return f"{m.group(1)} {m.group(2)}"
    except Exception:
        pass

    return "N/A"


def get_rating(card) -> str:
    """
    Inside reviews-block the first aria-hidden span contains the float, e.g. "4.7"
    """
    try:
        block = card.find_element(By.CSS_SELECTOR, "[data-cy='reviews-block']")
        spans = block.find_elements(By.TAG_NAME, "span")
        for span in spans:
            txt = span.get_attribute("aria-hidden")
            if txt == "true":
                t = span.text.strip()
                if re.match(r'^\d\.\d$', t):
                    return t
    except Exception:
        pass
    return "N/A"


def get_reviews(card) -> str:
    """
    The review count lives in an <a> tag with aria-label="1,940 ratings"
    inside data-cy='reviews-block'.
    The visible span shows "(1.9K)" which is lossy — we use the aria-label.
    """
    try:
        block = card.find_element(By.CSS_SELECTOR, "[data-cy='reviews-block']")
        anchors = block.find_elements(By.TAG_NAME, "a")
        for a in anchors:
            label = a.get_attribute("aria-label") or ""
            m = re.search(r'([\d,]+)\s+rating', label)
            if m:
                return m.group(1)
    except Exception:
        pass

    # Fallback: parse the abbreviated text "(1.9K)" → "1900"
    try:
        block = card.find_element(By.CSS_SELECTOR, "[data-cy='reviews-block']")
        text = block.text
        m = re.search(r'\(([\d,.]+K?)\)', text)
        if m:
            return m.group(1)
    except Exception:
        pass

    return "N/A"


def get_url(card) -> str:
    try:
        a = card.find_element(By.CSS_SELECTOR, "h2 a")
        href = a.get_attribute("href") or ""
        # Strip tracking params — keep up to /dp/ASIN/
        m = re.match(r'(https://www\.amazon\.com/[^?]+)', href)
        return m.group(1) if m else href
    except Exception:
        return "N/A"


# ── Page scraper ──────────────────────────────────────────────────────────────

def scrape_page(driver) -> list[dict]:
    WebDriverWait(driver, 15).until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "div[data-component-type='s-search-result']")
        )
    )
    time.sleep(random.uniform(1.5, 3.0))

    cards = driver.find_elements(
        By.CSS_SELECTOR, "div[data-component-type='s-search-result']"
    )
    print(f"  Found {len(cards)} product cards")

    results = []
    for card in cards:
        title = get_title(card)
        price = get_price(card, driver)
        rating = get_rating(card)
        url = get_url(card)

        row = {"Title": title, "Price": price, "Rating": rating}
        if INCLUDE_URL:
            row["Product URL"] = url
        results.append(row)

    return results


def get_next_page_url(driver) -> str | None:
    try:
        nxt = driver.find_element(By.CSS_SELECTOR, "a.s-pagination-next")
        return nxt.get_attribute("href")
    except Exception:
        return None


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    driver = build_driver()
    all_results = []

    try:
        url = SEARCH_URL
        for page_num in range(1, MAX_PAGES + 1):
            print(f"\n[Page {page_num}] {url}")
            driver.get(url)
            time.sleep(random.uniform(2, 4))

            page_data = scrape_page(driver)
            all_results.extend(page_data)
            print(
                f"  Scraped {len(page_data)} items  |  Total so far: {len(all_results)}")

            next_url = get_next_page_url(driver)
            if not next_url:
                print("  No next page found — stopping.")
                break
            url = next_url
            time.sleep(random.uniform(2, 5))

    finally:
        driver.quit()

    df = pd.DataFrame(all_results)
    dedup_cols = ["Title", "Product URL"] if INCLUDE_URL else ["Title"]
    df.drop_duplicates(subset=dedup_cols, inplace=True)
    df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8-sig")
    print(f"\n✅ Saved {len(df)} products to '{OUTPUT_CSV}'")
    preview_cols = ["Title", "Price", "Rating"]
    if INCLUDE_URL:
        preview_cols.append("Product URL")
    print(df[preview_cols].head(10).to_string(index=False))


if __name__ == "__main__":
    main()

# this dataset shows chocolate name price and ratings of them based on how much people liked them
