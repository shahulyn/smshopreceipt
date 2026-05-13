THEME = {
    "name": "Festive Glass",
    "class_name": "theme-festive-glass",
    "tagline": "Fresh Goods • Daily Essentials • Fast Service",
    "badge_html": '<div class="festive-line"></div>',
    "footer_note": "Please keep this receipt for your records.",
    "decor_html": """
    <div class="confetti-layer"></div>
    <div class="festive-orb-1"></div>
    <div class="festive-orb-2"></div>
    <div class="festive-orb-3"></div>
    """,
    "css": r'''
.theme-festive-glass {
    color: #1f1430;
    background:
        radial-gradient(circle at top left, rgba(255, 107, 45, 0.18), transparent 33%),
        radial-gradient(circle at top right, rgba(191, 90, 242, 0.18), transparent 34%),
        radial-gradient(circle at bottom left, rgba(52, 199, 89, 0.13), transparent 34%),
        radial-gradient(circle at bottom right, rgba(255, 214, 10, 0.16), transparent 34%),
        linear-gradient(180deg, #ffffff 0%, #fffaf4 48%, #f6f1ff 100%);
    box-shadow: 0 34px 90px rgba(45, 22, 71, 0.16), inset 0 1px 0 rgba(255, 255, 255, 0.90);
}
.theme-festive-glass::before {
    border: 1px solid rgba(255, 255, 255, 0.88);
    box-shadow: inset 0 0 0 1px rgba(122, 79, 160, 0.045);
}
.theme-festive-glass .shop-name { color: #1f1430; font-weight: 850; letter-spacing: -0.5px; }
.theme-festive-glass .shop-tagline { color: rgba(31, 20, 48, 0.62); font-weight: 550; }
.theme-festive-glass .info-card,
.theme-festive-glass .summary {
    background: rgba(255, 255, 255, 0.60);
    border: 1px solid rgba(255, 255, 255, 0.84);
    box-shadow: 0 12px 28px rgba(45, 22, 71, 0.065), inset 0 1px 0 rgba(255, 255, 255, 0.94);
    backdrop-filter: blur(18px);
}
.theme-festive-glass .info-row,
.theme-festive-glass .summary-row { color: rgba(31, 20, 48, 0.62); }
.theme-festive-glass .info-row strong,
.theme-festive-glass .summary-row span:last-child { color: #1f1430; }
.theme-festive-glass .total-card {
    color: #ffffff;
    background:
        radial-gradient(circle at top left, rgba(255, 255, 255, 0.26), transparent 36%),
        linear-gradient(135deg, #ff6b2d 0%, #db1c2f 36%, #7a4fa0 72%, #127952 100%);
    box-shadow: 0 22px 42px rgba(219, 28, 47, 0.18), inset 0 1px 0 rgba(255, 255, 255, 0.18);
}
.theme-festive-glass .total-label { color: rgba(255, 255, 255, 0.74); font-weight: 800; }
.theme-festive-glass .section-title { color: rgba(31, 20, 48, 0.46); }
.theme-festive-glass .product-row { border-bottom: 1px solid rgba(122, 79, 160, 0.08); }
.theme-festive-glass .item-name { color: #1f1430; font-weight: 760; }
.theme-festive-glass .item-meta { color: rgba(31, 20, 48, 0.48); font-weight: 550; }
.theme-festive-glass .item-note { color: rgba(31, 20, 48, 0.46); }
.theme-festive-glass .item-price { color: #127952; font-weight: 850; }
.theme-festive-glass .limited-note {
    background: rgba(219, 28, 47, 0.08);
    border: 1px solid rgba(219, 28, 47, 0.14);
    color: rgba(31, 20, 48, 0.68);
}
.theme-festive-glass .summary-row.discount span:last-child { color: #db1c2f; }
.theme-festive-glass .summary-row.final { border-top: 1px solid rgba(122, 79, 160, 0.10); color: #1f1430; }
.theme-festive-glass .footer { border-top: 1px solid rgba(122, 79, 160, 0.10); }
.theme-festive-glass .footer-title { color: #7a4fa0; }
.theme-festive-glass .footer-text { color: rgba(31, 20, 48, 0.58); font-weight: 550; }
.theme-festive-glass .footer-text strong { color: #1f1430; }
.theme-festive-glass .theme-note { color: rgba(31, 20, 48, 0.42); }
.theme-festive-glass .confetti-layer {
    position: absolute; inset: 0; opacity: 0.30; pointer-events: none;
    background-image:
        radial-gradient(circle, rgba(255, 107, 45, 0.50) 1.2px, transparent 1.2px),
        radial-gradient(circle, rgba(122, 79, 160, 0.42) 1.1px, transparent 1.1px),
        radial-gradient(circle, rgba(18, 121, 82, 0.36) 1px, transparent 1px),
        radial-gradient(circle, rgba(255, 193, 7, 0.44) 1px, transparent 1px);
    background-size: 38px 38px, 52px 52px, 46px 46px, 64px 64px;
    background-position: 0 0, 18px 14px, 9px 28px, 26px 8px;
    mask-image: linear-gradient(to bottom, rgba(0,0,0,0.42), rgba(0,0,0,0.08));
}
.theme-festive-glass .festive-orb-1 {
    position: absolute; top: -58px; right: -42px; width: 180px; height: 180px;
    border-radius: 50%; background: rgba(191, 90, 242, 0.14); filter: blur(2px); pointer-events: none;
}
.theme-festive-glass .festive-orb-2 {
    position: absolute; bottom: -62px; left: -52px; width: 170px; height: 170px;
    border-radius: 50%; background: rgba(255, 107, 45, 0.13); filter: blur(2px); pointer-events: none;
}
.theme-festive-glass .festive-orb-3 {
    position: absolute; bottom: 180px; right: -45px; width: 130px; height: 130px;
    border-radius: 50%; background: rgba(52, 199, 89, 0.10); filter: blur(2px); pointer-events: none;
}
.festive-line {
    width: 88px; height: 4px; margin: 13px auto 0; border-radius: 999px;
    background: linear-gradient(90deg, #ff6b2d, #db1c2f, #7a4fa0, #127952, #ffc107);
    opacity: 0.88;
}
'''
}
