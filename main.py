import json
import time
from concurrent.futures import ThreadPoolExecutor
from random import choice
from playwright.sync_api import sync_playwright

# Assuming these are defined correctly in your db module
from db import create_category_table, fetch_category_url, insert_product_category, update_url_status

USER_AGENTS = [
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:123.0) Gecko/20100101 Firefox/123.0"
]

def parser(product_url, data):
    """Parses Next.js JSON payload and pushes data to DB."""
    try:
        json_data = json.loads(data)
        
        # Safe extraction using nested .get() chaining
        online_heirs = (json_data.get("props", {})
                                 .get("pageProps", {})
                                 .get("product", {})
                                 .get("onlineHeirs", []))
        
        category_details = [{
            "aisle": i.get("aisle"),
            "category": i.get("category"),
            "subcategory": i.get("subCategory"),
        } for i in online_heirs]

        # Wrap your DB updates to ensure they don't break thread flows
        insert_product_category(product_url, category_details)
        update_url_status(product_url)
    except Exception as e:
        print(f"Parsing/DB Error for {product_url}: {e}")


def scrape_worker(url):
    """
    Worker function executed by each thread. 
    Spins up its own independent browser context.
    """
    st = time.time()
    print(f"Starting: {url}")
    
    # Each thread needs its own Playwright instance for thread safety
    with sync_playwright() as p:
        browser = None
        try:
            browser = p.chromium.launch(
                headless=True,
                args=[
                    "--disable-blink-features=AutomationControlled",
                    "--no-sandbox",
                    "--disable-dev-shm-usage",
                    "--disable-features=IsolateOrigins,site-per-process",
                    "--blink-settings=imagesEnabled=false"
                ]
            )
            
            context = browser.new_context(
                viewport={"width": 1280, "height": 720},
                user_agent=choice(USER_AGENTS)
            )
            page = context.new_page()
            
            # Navigate with a timeout limit (e.g., 30 seconds)
            page.goto(url, timeout=30000, wait_until="domcontentloaded")
            
            # REMOVED: hardcoded 5-second wait.
            # ADDED: Explicitly wait for the script tag to attach to the DOM.
            script_locator = page.locator("script#__NEXT_DATA__")
            script_locator.wait_for(state="attached", timeout=5000)
            
            json_text = script_locator.text_content()
            
            if json_text:
                parser(url, json_text)
                print(f"Successfully processed {url} in {time.time() - st:.2f}s")
            else:
                print(f"Empty payload found at {url}")

        except Exception as e:
            print(f"Failed worker execution for {url}: {e}")
        finally:
            if browser:
                browser.close()


def main():
    create_category_table()
    urls_data = fetch_category_url()
    
    # Flatten database result to extract just the string URL
    # e.g., converts [('http://example.com',), ...] into ['http://example.com', ...]
    urls = [row[0] for row in urls_data]
    
    if not urls:
        print("No URLs found to process.")
        return

    # Max workers dictates how many browser sessions will run concurrently.
    # Keep this reasonable (3-5) so your CPU/RAM doesn't redline.
    MAX_WORKERS = 4
    print(f"Starting ThreadPoolExecutor with {MAX_WORKERS} workers processing {len(urls)} URLs...")
    
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        executor.map(scrape_worker, urls)


if __name__ == "__main__":
    main()