"""Renders tools/og-card.html to og.png (1200x630) with headless Chrome."""
import pathlib, subprocess
root = pathlib.Path(__file__).resolve().parent.parent
chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
    "--force-device-scale-factor=1", "--window-size=1200,630", "--virtual-time-budget=3000",
    f"--screenshot={root / 'og.png'}", (root / "tools" / "og-card.html").as_uri()], check=True)
print("wrote og.png")
