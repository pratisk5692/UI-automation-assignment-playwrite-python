import os

def take_screenshot(page, name):

    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")

    page.screenshot(path=f"screenshots/{name}.png")