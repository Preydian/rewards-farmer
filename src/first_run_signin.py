"""One-time setup helper: open Edge with the automation profile so you can sign
in to your Microsoft account on Bing and rewards.bing.com. It runs NO reward
tasks, so there is no rush and no CTRL-C race like there is with main.py.

Run from the repository root:
    python -m poetry run python src/first_run_signin.py

After you have signed in on both tabs, press Enter here to close cleanly. The
session is saved into ./data-dir, so main.py will already be signed in.
"""

from selenium import webdriver
from constants import USER_DATA_DIR, PROFILE_NAME

options = webdriver.EdgeOptions()
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument(f"--user-data-dir={USER_DATA_DIR}")
options.add_argument(f"--profile-directory={PROFILE_NAME}")

driver = webdriver.Edge(options=options)

driver.get("https://rewards.bing.com/")
driver.switch_to.new_window("tab")
driver.get("https://www.bing.com/")

input(
	"A browser is open using the automation profile.\n"
	"  1. Sign in to your Microsoft account on the Bing tab.\n"
	"  2. Sign in on the rewards.bing.com tab too.\n"
	"  3. (EU only) accept any consent banner on both pages.\n"
	"When finished, return here and press Enter to close.\n> "
)

driver.quit()
