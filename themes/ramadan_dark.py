THEME = {
    "name": "Ramadan Dark Night Sky",
    "class_name": "theme-ramadan-dark",
    "tagline": "Fresh Goods • Daily Essentials • Fast Service",
    "badge_html": '<div class="ramadan-badge" dir="rtl">رمضان كريم</div>',
    "footer_note": "Wishing you a peaceful and blessed Ramadan.",
    "decor_html": """
    <div class="pattern-overlay"></div>
    <div class="moon-accent"></div>
    <div class="star-dot star-1"></div>
    <div class="star-dot star-2"></div>
    <div class="star-dot star-3"></div>
    <div class="star-dot star-4"></div>
    <div class="lantern lantern-left"><span></span><i></i></div>
    <div class="lantern lantern-right"><span></span><i></i></div>
    """,
    "css": r'''
.theme-ramadan-dark {
    color: #eef4ff;
    background:
        radial-gradient(circle at top left, rgba(231, 191, 77, 0.10), transparent 28%),
        radial-gradient(circle at top right, rgba(38, 96, 180, 0.20), transparent 32%),
        radial-gradient(circle at bottom left, rgba(19, 55, 122, 0.22), transparent 34%),
        linear-gradient(160deg, #08111f 0%, #0b1730 42%, #13244a 100%);
    box-shadow: 0 30px 80px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.06);
}
.theme-ramadan-dark::before { border: 1px solid rgba(231, 191, 77, 0.18); }
.theme-ramadan-dark .shop-name { color: #ffffff; }
.theme-ramadan-dark .shop-tagline { color: rgba(236, 243, 255, 0.72); }
.theme-ramadan-dark .info-card,
.theme-ramadan-dark .summary {
    background: rgba(255, 255, 255, 0.09);
    border: 1px solid rgba(231, 191, 77, 0.16);
    box-shadow: 0 10px 24px rgba(0, 0, 0, 0.16);
    backdrop-filter: blur(6px);
}
.theme-ramadan-dark .info-row,
.theme-ramadan-dark .summary-row { color: rgba(236, 243, 255, 0.72); }
.theme-ramadan-dark .info-row strong,
.theme-ramadan-dark .summary-row span:last-child { color: #ffffff; }
.theme-ramadan-dark .total-card {
    color: #ffffff;
    background:
        radial-gradient(circle at top left, rgba(255, 255, 255, 0.20), transparent 34%),
        linear-gradient(135deg, #1a4f9c 0%, #15407d 45%, #e7bf4d 100%);
    box-shadow: 0 18px 40px rgba(8, 18, 38, 0.35);
}
.theme-ramadan-dark .total-label { color: rgba(255, 255, 255, 0.78); }
.theme-ramadan-dark .section-title { color: rgba(231, 238, 255, 0.62); }
.theme-ramadan-dark .product-row { border-bottom: 1px dashed rgba(231, 191, 77, 0.18); }
.theme-ramadan-dark .item-name { color: #ffffff; }
.theme-ramadan-dark .item-meta { color: rgba(236, 243, 255, 0.58); }
.theme-ramadan-dark .item-note { color: rgba(236, 243, 255, 0.52); }
.theme-ramadan-dark .item-price { color: #ffd86a; }
.theme-ramadan-dark .limited-note {
    background: rgba(231, 191, 77, 0.10);
    border: 1px solid rgba(231, 191, 77, 0.20);
    color: rgba(236, 243, 255, 0.76);
}
.theme-ramadan-dark .summary-row.discount span:last-child { color: #ffd86a; }
.theme-ramadan-dark .summary-row.final { border-top: 1px solid rgba(231, 191, 77, 0.18); color: #ffffff; }
.theme-ramadan-dark .footer { border-top: 1px solid rgba(231, 191, 77, 0.18); }
.theme-ramadan-dark .footer-title { color: #ffffff; }
.theme-ramadan-dark .footer-text { color: rgba(236, 243, 255, 0.68); }
.theme-ramadan-dark .footer-text strong { color: #ffe08a; }
.theme-ramadan-dark .theme-note { color: #e7bf4d; }
.theme-ramadan-dark .pattern-overlay {
    position: absolute; inset: 0; opacity: 0.10; pointer-events: none;
    background-image:
        radial-gradient(circle, rgba(255,255,255,0.85) 1px, transparent 1px),
        radial-gradient(circle, rgba(231,191,77,0.60) 1px, transparent 1px);
    background-size: 36px 36px, 56px 56px;
    background-position: 0 0, 18px 18px;
}
.theme-ramadan-dark .moon-accent {
    position: absolute; top: 54px; right: 54px; width: 62px; height: 62px;
    border-radius: 50%; box-shadow: -15px 0 0 0 rgba(231, 191, 77, 0.86);
    opacity: 0.98; pointer-events: none;
}
.theme-ramadan-dark .star-dot {
    position: absolute; border-radius: 50%; background: rgba(255, 238, 185, 0.92);
    box-shadow: 0 0 8px rgba(255, 229, 128, 0.55); pointer-events: none;
}
.theme-ramadan-dark .star-1 { top: 60px; right: 130px; width: 5px; height: 5px; }
.theme-ramadan-dark .star-2 { top: 94px; right: 112px; width: 4px; height: 4px; }
.theme-ramadan-dark .star-3 { top: 74px; right: 86px; width: 3px; height: 3px; }
.theme-ramadan-dark .star-4 { top: 118px; right: 148px; width: 3px; height: 3px; }
.theme-ramadan-dark .lantern {
    position: absolute; top: 12px; width: 40px; height: 82px; pointer-events: none;
}
.theme-ramadan-dark .lantern::before {
    content: ""; position: absolute; top: -18px; left: 50%; width: 2px; height: 20px;
    background: rgba(231, 191, 77, 0.45); transform: translateX(-50%);
}
.theme-ramadan-dark .lantern span {
    position: absolute; left: 50%; top: 8px; transform: translateX(-50%);
    width: 24px; height: 36px; border-radius: 8px;
    background: linear-gradient(180deg, rgba(255, 243, 204, 0.35), rgba(231, 191, 77, 0.08));
    border: 2px solid rgba(231, 191, 77, 0.65);
    box-shadow: 0 0 18px rgba(231, 191, 77, 0.14), 0 6px 12px rgba(0, 0, 0, 0.18);
}
.theme-ramadan-dark .lantern span::before {
    content: ""; position: absolute; top: -8px; left: 4px; right: 4px; height: 7px;
    border: 2px solid rgba(231, 191, 77, 0.65); border-bottom: none; border-radius: 4px 4px 0 0;
}
.theme-ramadan-dark .lantern span::after {
    content: ""; position: absolute; bottom: -9px; left: 5px; right: 5px; height: 8px;
    background: rgba(231, 191, 77, 0.60); clip-path: polygon(50% 100%, 0 0, 100% 0);
}
.theme-ramadan-dark .lantern i {
    position: absolute; left: 50%; top: 19px; transform: translateX(-50%);
    width: 10px; height: 14px; border-radius: 6px;
    background: rgba(255, 223, 111, 0.46); box-shadow: 0 0 10px rgba(255, 223, 111, 0.35);
}
.theme-ramadan-dark .lantern-left { left: 30px; }
.theme-ramadan-dark .lantern-right { right: 30px; }
.ramadan-badge {
    display: inline-block; margin-top: 10px; padding: 7px 16px; border-radius: 999px;
    background: linear-gradient(135deg, #e7bf4d, #b88b23); color: #ffffff;
    font-size: 14px; font-weight: 900; direction: rtl; unicode-bidi: isolate;
    box-shadow: 0 10px 20px rgba(184, 139, 35, 0.25);
    font-family: "Noto Sans Arabic", "Noto Sans", Arial, sans-serif;
}
'''
}
