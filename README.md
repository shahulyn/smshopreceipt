# SM Shop Loyverse Telegram Receipt Bot

## Theme switching

Edit `.env`:

```env
RECEIPT_THEME=eid_lantern
```

Available themes:

```text
eid_lantern
ramadan_dark
festive_glass
```

Restart after changing theme:

```bash
sudo systemctl restart sm-shop-receipt
```

Check active theme:

```bash
curl https://yourdomain.com/themes
```

## Add a new theme

1. Create a new file in `themes/`, for example:

```text
themes/royal_purple.py
```

2. Add a `THEME` dictionary with:

```python
THEME = {
    "name": "Royal Purple",
    "class_name": "theme-royal-purple",
    "tagline": "Fresh Goods • Daily Essentials • Fast Service",
    "badge_html": '<div class="premium-badge">Premium Receipt</div>',
    "footer_note": "Thank you for choosing SM Shop.",
    "decor_html": """<div class="some-decor"></div>""",
    "css": r'''
.theme-royal-purple { ... }
'''
}
```

3. Register it in `themes/__init__.py`.

4. Set it in `.env`:

```env







cd /root/sm-shop-receipt-themed
source venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium
python -m playwright install-deps chromium
python -m py_compile app.py themes/*.py
RECEIPT_THEME=royal_purple
```

5. Restart service.


sudo systemctl restart sm-shop-receipt
sudo systemctl status sm-shop-receipt



check themes:

curl https://yourdomain.com/themes
