import os
import json
import base64
import html
import tempfile
import requests
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from flask import Flask, request, jsonify
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

from themes import get_theme, list_themes


load_dotenv()

app = Flask(__name__)

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "")
LOGO_PATH = os.getenv("LOGO_PATH", "logolatest.png")
LOYVERSE_API_TOKEN = os.getenv("LOYVERSE_API_TOKEN")

# Change this in .env to switch themes.
# Available: eid_lantern, ramadan_dark, festive_glass
RECEIPT_THEME = os.getenv("RECEIPT_THEME", "eid_lantern")

MALDIVES_TZ = ZoneInfo("Indian/Maldives")
MAX_ITEMS_PER_RECEIPT = int(os.getenv("MAX_ITEMS_PER_RECEIPT", "50"))
WEBHOOK_LOG_RETENTION_DAYS = int(os.getenv("WEBHOOK_LOG_RETENTION_DAYS", "7"))
WEBHOOK_LOG_DIR = os.getenv("WEBHOOK_LOG_DIR", "webhook_logs")

LAST_PAYLOAD = None


# -----------------------------
# Helpers
# -----------------------------

def image_to_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def money(value):
    try:
        return f"{float(value):,.2f}"
    except Exception:
        return "0.00"


def safe_text(value, fallback=""):
    if value is None:
        value = fallback
    return html.escape(str(value))


def clean_filename(value):
    value = str(value or "unknown")
    value = value.replace("/", "-").replace("\\", "-")
    value = value.replace(":", "-").replace(" ", "_")
    return value


def cleanup_old_webhook_logs():
    log_dir = Path(WEBHOOK_LOG_DIR)

    if not log_dir.exists():
        return

    now = datetime.now(MALDIVES_TZ)
    deleted_count = 0

    for log_file in log_dir.glob("*.json"):
        try:
            file_modified_time = datetime.fromtimestamp(
                log_file.stat().st_mtime,
                tz=MALDIVES_TZ
            )
            file_age_days = (now - file_modified_time).days

            if file_age_days >= WEBHOOK_LOG_RETENTION_DAYS:
                log_file.unlink()
                deleted_count += 1

        except Exception as e:
            print(f"Could not delete old webhook log {log_file}: {e}")

    if deleted_count > 0:
        print(f"Deleted {deleted_count} old webhook log file(s).")


def save_webhook_payload(payload):
    cleanup_old_webhook_logs()
    Path(WEBHOOK_LOG_DIR).mkdir(exist_ok=True)

    receipt_number = "unknown"
    receipts = payload.get("receipts", [])

    if receipts and isinstance(receipts, list):
        receipt_number = (
            receipts[0].get("receipt_number")
            or receipts[0].get("order")
            or "unknown"
        )

    receipt_number = clean_filename(receipt_number)
    timestamp = datetime.now(MALDIVES_TZ).strftime("%Y%m%d_%H%M%S")

    log_file = f"{WEBHOOK_LOG_DIR}/loyverse_{timestamp}_{receipt_number}.json"

    with open(log_file, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=4, ensure_ascii=False)

    print(f"Saved webhook payload: {log_file}")
    return log_file


def get_customer_name(customer_id):
    if not customer_id:
        return "Walk-in Customer"

    if not LOYVERSE_API_TOKEN:
        print("LOYVERSE_API_TOKEN missing. Cannot fetch customer name.")
        return "Customer"

    url = f"https://api.loyverse.com/v1.0/customers/{customer_id}"

    try:
        response = requests.get(
            url,
            headers={"Authorization": f"Bearer {LOYVERSE_API_TOKEN}"},
            timeout=30
        )

        if response.status_code != 200:
            print(f"Could not fetch customer {customer_id}: {response.text}")
            return "Customer"

        data = response.json()

        name = data.get("name")
        first_name = data.get("first_name")
        last_name = data.get("last_name")
        email = data.get("email")
        phone_number = data.get("phone_number")

        if name:
            return name

        name_parts = []
        if first_name:
            name_parts.append(first_name)
        if last_name:
            name_parts.append(last_name)
        if name_parts:
            return " ".join(name_parts)
        if phone_number:
            return phone_number
        if email:
            return email

        return "Customer"

    except Exception as e:
        print(f"Customer lookup error: {e}")
        return "Customer"


def parse_loyverse_receipt(receipt_payload):
    receipt_number = (
        receipt_payload.get("receipt_number")
        or receipt_payload.get("order")
        or "Unknown"
    )

    receipt_date_raw = (
        receipt_payload.get("receipt_date")
        or receipt_payload.get("created_at")
        or receipt_payload.get("updated_at")
    )

    try:
        receipt_date = datetime.fromisoformat(
            receipt_date_raw.replace("Z", "+00:00")
        ).astimezone(MALDIVES_TZ).strftime("%d %B %Y, %I:%M %p")
    except Exception:
        receipt_date = datetime.now(MALDIVES_TZ).strftime("%d %B %Y, %I:%M %p")

    customer_id = receipt_payload.get("customer_id")
    customer_name = get_customer_name(customer_id)

    all_line_items = receipt_payload.get("line_items", [])
    original_item_count = len(all_line_items)
    items_were_limited = original_item_count > MAX_ITEMS_PER_RECEIPT

    full_subtotal = 0
    for item in all_line_items:
        quantity = float(item.get("quantity", 0) or 0)
        price = float(item.get("price", 0) or 0)
        line_total = float(
            item.get("total_money")
            or item.get("gross_total_money")
            or quantity * price
            or 0
        )
        full_subtotal += line_total

    line_items = []
    for item in all_line_items[:MAX_ITEMS_PER_RECEIPT]:
        quantity = float(item.get("quantity", 0) or 0)
        price = float(item.get("price", 0) or 0)

        line_total = float(
            item.get("total_money")
            or item.get("gross_total_money")
            or quantity * price
            or 0
        )

        item_name = item.get("item_name") or "Item"
        variant_name = item.get("variant_name")
        sku = item.get("sku")
        line_note = item.get("line_note")

        if variant_name:
            item_name = f"{item_name} - {variant_name}"

        line_taxes = item.get("line_taxes", [])
        item_tax_total = sum(
            float(tax.get("money_amount", 0) or 0)
            for tax in line_taxes
        )

        line_items.append({
            "item_name": item_name,
            "quantity": quantity,
            "price": price,
            "line_total": line_total,
            "sku": sku,
            "tax": item_tax_total,
            "line_note": line_note
        })

    payments = receipt_payload.get("payments", [])
    if payments:
        payment_method = " / ".join(
            [p.get("name") or p.get("type") or "Payment" for p in payments]
        )
    else:
        payment_method = "Not specified"

    total_discount = float(receipt_payload.get("total_discount", 0) or 0)
    total_tax = float(receipt_payload.get("total_tax", 0) or 0)
    surcharge = float(receipt_payload.get("surcharge", 0) or 0)
    tip = float(receipt_payload.get("tip", 0) or 0)

    total_money = float(receipt_payload.get("total_money", full_subtotal) or 0)

    total_taxes = receipt_payload.get("total_taxes", [])
    tax_lines = []

    for tax in total_taxes:
        tax_lines.append({
            "name": tax.get("name", "Tax"),
            "rate": tax.get("rate", 0),
            "type": tax.get("type", ""),
            "money_amount": float(tax.get("money_amount", 0) or 0)
        })

    if not tax_lines and total_tax > 0:
        tax_lines.append({
            "name": "GST",
            "rate": 8,
            "type": "INCLUDED",
            "money_amount": total_tax
        })

    return {
        "receipt_number": receipt_number,
        "tin_number": "1128459GST501",
        "date": receipt_date,
        "customer_id": customer_id,
        "customer_name": customer_name,
        "payment_method": payment_method,
        "contact_number": "7620064",
        "bml_account": "7730000439913",
        "bml_name": "SM SHOP",
        "line_items": line_items,
        "original_item_count": original_item_count,
        "items_shown_count": len(line_items),
        "items_were_limited": items_were_limited,
        "subtotal": full_subtotal,
        "discount": total_discount,
        "tax": total_tax,
        "tax_lines": tax_lines,
        "surcharge": surcharge,
        "tip": tip,
        "delivery_fee": 0,
        "total": total_money,
        "receipt_type": receipt_payload.get("receipt_type", "SALE"),
        "cancelled_at": receipt_payload.get("cancelled_at"),
        "source": receipt_payload.get("source"),
        "store_id": receipt_payload.get("store_id"),
        "employee_id": receipt_payload.get("employee_id"),
        "pos_device_id": receipt_payload.get("pos_device_id")
    }


# -----------------------------
# Telegram
# -----------------------------

def send_receipt_photo_to_telegram(image_path, caption):
    if not TELEGRAM_BOT_TOKEN:
        raise ValueError("Missing TELEGRAM_BOT_TOKEN")
    if not TELEGRAM_CHAT_ID:
        raise ValueError("Missing TELEGRAM_CHAT_ID")

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendPhoto"

    with open(image_path, "rb") as photo:
        response = requests.post(
            url,
            data={
                "chat_id": TELEGRAM_CHAT_ID,
                "caption": caption,
                "parse_mode": "HTML"
            },
            files={"photo": photo},
            timeout=60
        )

    if response.status_code != 200:
        raise Exception(f"Telegram photo send failed: {response.text}")

    return response.json()


def send_receipt_document_to_telegram(image_path, caption):
    if not TELEGRAM_BOT_TOKEN:
        raise ValueError("Missing TELEGRAM_BOT_TOKEN")
    if not TELEGRAM_CHAT_ID:
        raise ValueError("Missing TELEGRAM_CHAT_ID")

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendDocument"
    filename = os.path.basename(image_path)

    with open(image_path, "rb") as document:
        response = requests.post(
            url,
            data={
                "chat_id": TELEGRAM_CHAT_ID,
                "caption": caption,
                "parse_mode": "HTML"
            },
            files={"document": (filename, document, "image/png")},
            timeout=60
        )

    if response.status_code != 200:
        raise Exception(f"Telegram document send failed: {response.text}")

    return response.json()


# -----------------------------
# Receipt HTML / PNG
# -----------------------------

def build_items_html(receipt):
    items_html = ""

    for item in receipt["line_items"]:
        item_name = safe_text(item["item_name"])
        quantity = item["quantity"]
        price = item["price"]
        line_total = item["line_total"]

        line_note = item.get("line_note")
        line_note_html = ""

        if line_note:
            line_note_html = f'<div class="item-note">({safe_text(line_note)})</div>'

        items_html += f"""
        <div class="product-row">
            <div class="item-left">
                <div class="item-name">{item_name}</div>
                <div class="item-meta">Qty {quantity:g} × MVR {money(price)}</div>
                {line_note_html}
            </div>
            <div class="item-price">MVR {money(line_total)}</div>
        </div>
        """

    if receipt.get("items_were_limited"):
        items_html += f"""
        <div class="limited-note">
            Showing first {receipt["items_shown_count"]} of {receipt["original_item_count"]} items.
        </div>
        """

    return items_html


def get_tax_label(receipt):
    tax_label = "GST included"

    if receipt.get("tax_lines"):
        first_tax = receipt["tax_lines"][0]
        tax_name = first_tax.get("name", "GST")
        tax_rate = first_tax.get("rate", "")
        tax_type = first_tax.get("type", "")

        if tax_rate:
            tax_label = f"{safe_text(tax_name)} {tax_rate:g}%"
            if str(tax_type).upper() == "INCLUDED":
                tax_label += " included"
        else:
            tax_label = safe_text(tax_name)

    return tax_label


def generate_receipt_png(receipt):
    theme = get_theme(RECEIPT_THEME)
    base64_logo = image_to_base64(LOGO_PATH)

    item_count = len(receipt["line_items"])

    if item_count <= 12:
        receipt_width = 464
    elif item_count <= 25:
        receipt_width = 540
    else:
        receipt_width = 620

    viewport_height = max(1500, 940 + item_count * 64)

    items_html = build_items_html(receipt)
    tax_label = get_tax_label(receipt)

    receipt_number = safe_text(receipt["receipt_number"])
    tin_number = safe_text(receipt["tin_number"])
    receipt_date = safe_text(receipt["date"])
    customer_name = safe_text(receipt["customer_name"])
    payment_method = safe_text(receipt["payment_method"])
    bml_account = safe_text(receipt.get("bml_account", "7730000439913"))
    bml_name = safe_text(receipt.get("bml_name", "SM SHOP"))
    contact_number = safe_text(receipt.get("contact_number", "7620064"))

    html_content = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
* {{ box-sizing: border-box; }}

html, body {{
    margin: 0;
    padding: 0;
    width: {receipt_width}px;
    background: transparent;
    font-family:
        "Noto Sans",
        "Noto Sans Arabic",
        "Liberation Sans",
        Arial,
        Helvetica,
        sans-serif;
}}

.receipt {{
    position: relative;
    width: {receipt_width}px;
    padding: 28px;
    overflow: hidden;
    border-radius: 30px;
}}

.receipt::before {{
    content: "";
    position: absolute;
    inset: 12px;
    border-radius: 24px;
    pointer-events: none;
}}

.header {{
    position: relative;
    z-index: 1;
    text-align: center;
    margin-bottom: 18px;
}}

.logo-box {{
    width: 108px;
    height: 108px;
    margin: 0 auto 8px;
    display: flex;
    align-items: center;
    justify-content: center;
}}

.logo-box img {{
    width: 108px;
    height: auto;
    display: block;
}}

.shop-name {{
    margin: 0;
    font-size: 28px;
    font-weight: 900;
    letter-spacing: 0.8px;
}}

.shop-tagline {{
    margin: 5px 0 0;
    font-size: 13px;
}}

.info-card,
.summary {{
    position: relative;
    z-index: 1;
    padding: 14px 16px;
    border-radius: 20px;
    margin-bottom: 16px;
}}

.info-row,
.summary-row {{
    display: flex;
    justify-content: space-between;
    gap: 14px;
    font-size: 13px;
    padding: 4px 0;
}}

.info-row strong {{
    font-weight: 800;
    text-align: right;
}}

.total-card {{
    position: relative;
    z-index: 1;
    text-align: center;
    padding: 18px 14px;
    margin: 18px 0;
    border-radius: 24px;
}}

.total-label {{
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 2px;
    margin-bottom: 6px;
}}

.total-amount {{
    font-size: 38px;
    font-weight: 900;
    letter-spacing: -1.4px;
}}

.section-title {{
    position: relative;
    z-index: 1;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1.6px;
    margin: 18px 0 10px;
    font-weight: 800;
}}

.items {{ position: relative; z-index: 1; }}

.product-row {{
    display: grid;
    grid-template-columns: minmax(0, 1fr) auto;
    gap: 16px;
    align-items: start;
    padding: 9px 0;
}}

.product-row:last-child {{ border-bottom: none; }}

.item-left {{ min-width: 0; }}

.item-name {{
    font-size: 14.5px;
    font-weight: 800;
    line-height: 1.3;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    display: block;
}}

.item-meta {{
    margin-top: 3px;
    font-size: 12px;
}}

.item-note {{
    margin-top: 3px;
    font-size: 11.5px;
    line-height: 1.35;
    font-style: italic;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}}

.item-price {{
    font-size: 14.5px;
    font-weight: 900;
    white-space: nowrap;
    text-align: right;
}}

.limited-note {{
    position: relative;
    z-index: 1;
    margin-top: 12px;
    padding: 10px 12px;
    border-radius: 14px;
    font-size: 12px;
    font-weight: 800;
    text-align: center;
}}

.summary {{ margin-top: 18px; }}

.summary-row {{
    font-size: 14px;
    padding: 6px 0;
}}

.summary-row span:last-child {{
    white-space: nowrap;
    font-weight: 800;
}}

.summary-row.final {{
    margin-top: 8px;
    padding-top: 12px;
    font-size: 19px;
    font-weight: 900;
}}

.footer {{
    position: relative;
    z-index: 1;
    text-align: center;
    margin-top: 16px;
    padding-top: 14px;
}}

.footer-title {{
    font-size: 13.5px;
    font-weight: 900;
    margin-bottom: 6px;
}}

.footer-text {{
    font-size: 11.8px;
    line-height: 1.55;
}}

.footer-text strong {{ font-weight: 900; }}

.theme-note {{
    margin-top: 8px;
    font-size: 10.8px;
    font-weight: 700;
}}

{theme["css"]}
</style>
</head>

<body>
<div class="receipt {theme['class_name']}">

    {theme["decor_html"]}

    <div class="header">
        <div class="logo-box">
            <img src="data:image/png;base64,{base64_logo}" alt="SM Shop Logo">
        </div>
        <h1 class="shop-name">SM SHOP</h1>
        <p class="shop-tagline">{theme['tagline']}</p>
        {theme['badge_html']}
    </div>

    <div class="info-card">
        <div class="info-row"><span>Receipt No.</span><strong>{receipt_number}</strong></div>
        <div class="info-row"><span>TIN</span><strong>{tin_number}</strong></div>
        <div class="info-row"><span>Date & Time</span><strong>{receipt_date}</strong></div>
        <div class="info-row"><span>Customer</span><strong>{customer_name}</strong></div>
        <div class="info-row"><span>Payment Method</span><strong>{payment_method}</strong></div>
    </div>

    <div class="total-card">
        <div class="total-label">Total Paid</div>
        <div class="total-amount">MVR {money(receipt['total'])}</div>
    </div>

    <div class="section-title">Purchased Items</div>

    <div class="items">
        {items_html}
    </div>

    <div class="summary">
        <div class="summary-row"><span>Subtotal incl. GST</span><span>MVR {money(receipt['subtotal'])}</span></div>
        <div class="summary-row discount"><span>Discount</span><span>- MVR {money(receipt['discount'])}</span></div>
        <div class="summary-row"><span>{tax_label}</span><span>MVR {money(receipt['tax'])}</span></div>
        <div class="summary-row final"><span>Total</span><span>MVR {money(receipt['total'])}</span></div>
    </div>

    <div class="footer">
        <div class="footer-title">Thank you for shopping with us.</div>
        <div class="footer-text">
            BML Transfer: <strong>{bml_account} ({bml_name})</strong><br>
            Viber: <strong>{contact_number}</strong>
        </div>
        <div class="theme-note">{theme['footer_note']}</div>
    </div>

</div>
</body>
</html>
"""

    safe_receipt_number = clean_filename(receipt["receipt_number"])
    output_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=f"_SM_SHOP_{safe_receipt_number}.png"
    ).name

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=["--no-sandbox", "--disable-dev-shm-usage"]
        )

        page = browser.new_page(
            viewport={"width": receipt_width, "height": viewport_height},
            device_scale_factor=3
        )

        page.set_content(html_content, wait_until="networkidle")
        receipt_element = page.locator(".receipt")
        img_bytes = receipt_element.screenshot(type="png", omit_background=True)
        browser.close()

    with open(output_file, "wb") as f:
        f.write(img_bytes)

    return output_file


# -----------------------------
# Routes
# -----------------------------

@app.route("/", methods=["GET"])
def home():
    theme = get_theme(RECEIPT_THEME)
    return jsonify({
        "ok": True,
        "service": "SM Shop Loyverse Telegram Receipt Bot",
        "active_theme": RECEIPT_THEME,
        "active_theme_name": theme["name"],
        "available_themes": list_themes(),
        "max_items_per_receipt": MAX_ITEMS_PER_RECEIPT,
        "webhook_log_retention_days": WEBHOOK_LOG_RETENTION_DAYS,
        "routes": {
            "health": "/health",
            "webhook": "/loyverse-webhook?secret=YOUR_SECRET",
            "last_payload": "/last-payload?secret=YOUR_SECRET",
            "cleanup_logs": "/cleanup-logs?secret=YOUR_SECRET"
        }
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"ok": True})


@app.route("/last-payload", methods=["GET"])
def last_payload():
    secret = request.args.get("secret", "")

    if WEBHOOK_SECRET and secret != WEBHOOK_SECRET:
        return jsonify({"ok": False, "error": "Invalid secret"}), 401

    if LAST_PAYLOAD is None:
        return jsonify({"ok": False, "message": "No webhook payload received yet"})

    return jsonify({"ok": True, "payload": LAST_PAYLOAD})


@app.route("/cleanup-logs", methods=["GET", "POST"])
def cleanup_logs():
    secret = request.args.get("secret", "")

    if WEBHOOK_SECRET and secret != WEBHOOK_SECRET:
        return jsonify({"ok": False, "error": "Invalid secret"}), 401

    cleanup_old_webhook_logs()

    return jsonify({
        "ok": True,
        "message": "Webhook log cleanup completed",
        "retention_days": WEBHOOK_LOG_RETENTION_DAYS
    })


@app.route("/themes", methods=["GET"])
def themes_route():
    return jsonify({
        "ok": True,
        "active_theme": RECEIPT_THEME,
        "available_themes": list_themes()
    })


@app.route("/loyverse-webhook", methods=["POST"])
def loyverse_webhook():
    global LAST_PAYLOAD

    secret = request.args.get("secret", "")

    if WEBHOOK_SECRET and secret != WEBHOOK_SECRET:
        return jsonify({"ok": False, "error": "Invalid secret"}), 401

    payload = request.get_json(silent=True)

    if not payload:
        return jsonify({"ok": False, "error": "Invalid JSON payload"}), 400

    LAST_PAYLOAD = payload

    print("LOYVERSE WEBHOOK PAYLOAD RECEIVED")
    print(json.dumps(payload, indent=4, ensure_ascii=False))

    payload_log_file = save_webhook_payload(payload)

    webhook_type = payload.get("type")
    receipts_payload = payload.get("receipts", [])

    if webhook_type != "receipts.update":
        return jsonify({
            "ok": True,
            "message": "Webhook type ignored",
            "webhook_type": webhook_type,
            "payload_log_file": payload_log_file
        })

    if not receipts_payload:
        return jsonify({
            "ok": False,
            "error": "No receipts found in payload",
            "payload_log_file": payload_log_file
        }), 400

    results = []

    for receipt_payload in receipts_payload:
        image_path = None

        try:
            receipt = parse_loyverse_receipt(receipt_payload)

            if receipt.get("cancelled_at"):
                results.append({
                    "receipt_number": receipt["receipt_number"],
                    "ok": True,
                    "message": "Cancelled receipt ignored"
                })
                continue

            if receipt.get("receipt_type") not in ["SALE", "REFUND"]:
                results.append({
                    "receipt_number": receipt["receipt_number"],
                    "ok": True,
                    "message": "Receipt type ignored",
                    "receipt_type": receipt.get("receipt_type")
                })
                continue

            image_path = generate_receipt_png(receipt)

            photo_caption = (
                f"🧾 <b>SM Shop Receipt</b>\n"
                f"Receipt No: <b>{safe_text(receipt['receipt_number'])}</b>\n"
                f"Customer: <b>{safe_text(receipt['customer_name'])}</b>\n"
                f"Payment: <b>{safe_text(receipt['payment_method'])}</b>\n"
                f"Total: <b>MVR {money(receipt['total'])}</b>\n"
                f"Items shown: <b>{receipt['items_shown_count']} of {receipt['original_item_count']}</b>\n"
                f"Date: {safe_text(receipt['date'])}"
            )

            document_caption = (
                f"📎 <b>Receipt Document</b>\n"
                f"Receipt No: <b>{safe_text(receipt['receipt_number'])}</b>\n"
                f"Customer: <b>{safe_text(receipt['customer_name'])}</b>\n"
                f"Payment: <b>{safe_text(receipt['payment_method'])}</b>\n"
                f"Total: <b>MVR {money(receipt['total'])}</b>\n"
                f"GST included: <b>MVR {money(receipt['tax'])}</b>\n"
                f"Items shown: <b>{receipt['items_shown_count']} of {receipt['original_item_count']}</b>\n"
                f"Date: {safe_text(receipt['date'])}"
            )

            telegram_photo_response = send_receipt_photo_to_telegram(image_path, photo_caption)
            telegram_document_response = send_receipt_document_to_telegram(image_path, document_caption)

            results.append({
                "ok": True,
                "message": "Receipt sent to Telegram as photo and document",
                "theme": RECEIPT_THEME,
                "receipt_number": receipt["receipt_number"],
                "customer_name": receipt["customer_name"],
                "customer_id": receipt["customer_id"],
                "total": receipt["total"],
                "gst_included": receipt["tax"],
                "items_shown_count": receipt["items_shown_count"],
                "original_item_count": receipt["original_item_count"],
                "items_were_limited": receipt["items_were_limited"],
                "telegram_photo_ok": telegram_photo_response.get("ok", False),
                "telegram_document_ok": telegram_document_response.get("ok", False)
            })

        except Exception as e:
            print("ERROR:", str(e))
            results.append({
                "ok": False,
                "receipt_number": receipt_payload.get("receipt_number", "Unknown"),
                "error": str(e)
            })

        finally:
            if image_path:
                try:
                    os.remove(image_path)
                    print(f"Deleted temporary image: {image_path}")
                except Exception as delete_error:
                    print(f"Could not delete temporary image: {delete_error}")

    return jsonify({
        "ok": True,
        "message": "Webhook processed",
        "payload_log_file": payload_log_file,
        "receipts_processed": len(results),
        "results": results
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
