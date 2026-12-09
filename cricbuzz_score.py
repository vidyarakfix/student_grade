from playwright.sync_api import sync_playwright


# Take screenshot of the Cricbuzz score page
with sync_playwright() as p:
   browser = p.chromium.launch(headless=False)
   page = browser.new_page()
      
   
   #Navigation
   page.goto("https://www.cricbuzz.com/live-cricket-scores/")  # Cricbuzz live scores page
   
   #Clicking
   page.screenshot(path="cricbuzz_score.png")
   browser.close()
   