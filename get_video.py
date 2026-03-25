from playwright.sync_api import sync_playwright

def record():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(record_video_dir="/home/jules/artefakt_video")
        page = context.new_page()
        page.goto("https://artefakt.mov/")
        page.wait_for_timeout(2000)

        # Hover over text elements
        elements = page.query_selector_all("h1, h2, a, p")
        for i in range(min(5, len(elements))):
            try:
                elements[i].hover()
                page.wait_for_timeout(1000)
            except:
                pass

        page.wait_for_timeout(2000)
        context.close()
        browser.close()

if __name__ == "__main__":
    record()
