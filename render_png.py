from playwright.sync_api import sync_playwright
from pathlib import Path

html_dir = Path("html")
out_dir = Path("png")          # 輸出資料夾,可自行改名
out_dir.mkdir(exist_ok=True)

html_files = sorted(html_dir.glob("*.html"))

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(device_scale_factor=2)  # 2倍超採樣
    for html_file in html_files:
        png_file = out_dir / f"{html_file.stem}.png"
        page.set_viewport_size({"width": 2000, "height": 1200})
        page.goto(html_file.resolve().as_uri(), wait_until="networkidle")
        page.locator(".canvas").screenshot(path=str(png_file))
        print(f"已輸出: {png_file}")
    browser.close()