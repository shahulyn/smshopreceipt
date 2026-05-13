THEME = {
    "name": "Eid Lantern",
    "class_name": "theme-eid-lantern",
    "tagline": "Fresh Goods • Daily Essentials • Fast Delivery",
    "badge_html": '<div class="eid-badge" dir="rtl">عيد مبارك</div>',
    "footer_note": "Wishing you and your family a blessed Eid.",
    "decor_html": """
    <div class="pattern-overlay"></div>
    <div class="moon-accent"></div>
    <div class="star-dot star-1"></div>
    <div class="star-dot star-2"></div>
    <div class="star-dot star-3"></div>
    <div class="lantern lantern-left"><span></span><i></i></div>
    <div class="lantern lantern-right"><span></span><i></i></div>
    """,
    "css": r'''
.theme-eid-lantern {
    color: #173126;
    background:
        radial-gradient(circle at top left, rgba(212, 175, 55, 0.12), transparent 34%),
        radial-gradient(circle at top right, rgba(15, 106, 82, 0.10), transparent 30%),
        radial-gradient(circle at bottom right, rgba(212, 175, 55, 0.10), transparent 32%),
        linear-gradient(145deg, #fffefb 0%, #f9f6ee 48%, #f2faf6 100%);
    box-shadow: 0 28px 70px rgba(19, 52, 41, 0.18), inset 0 1px 0 rgba(255, 255, 255, 0.82);
}

.theme-eid-lantern::before { border: 1px solid rgba(181, 145, 47, 0.22); }
.theme-eid-lantern .shop-name { color: #11634f; }
.theme-eid-lantern .shop-tagline { color: rgba(23, 49, 38, 0.62); }
.theme-eid-lantern .info-card,
.theme-eid-lantern .summary {
    background: rgba(255, 255, 255, 0.82);
    border: 1px solid rgba(181, 145, 47, 0.14);
    box-shadow: 0 10px 24px rgba(17, 99, 79, 0.06);
}
.theme-eid-lantern .info-row,
.theme-eid-lantern .summary-row { color: rgba(23, 49, 38, 0.62); }
.theme-eid-lantern .info-row strong,
.theme-eid-lantern .summary-row span:last-child { color: #173126; }
.theme-eid-lantern .total-card {
    color: white;
    background:
        radial-gradient(circle at top left, rgba(255, 255, 255, 0.22), transparent 34%),
        linear-gradient(135deg, #0f6a52 0%, #168066 55%, #d4af37 100%);
    box-shadow: 0 18px 40px rgba(15, 106, 82, 0.20);
}
.theme-eid-lantern .total-label { color: rgba(255, 255, 255, 0.78); }
.theme-eid-lantern .section-title { color: rgba(23, 49, 38, 0.44); }
.theme-eid-lantern .product-row { border-bottom: 1px dashed rgba(181, 145, 47, 0.22); }
.theme-eid-lantern .item-name { color: #173126; }
.theme-eid-lantern .item-meta { color: rgba(23, 49, 38, 0.48); }
.theme-eid-lantern .item-note { color: rgba(23, 49, 38, 0.46); }
.theme-eid-lantern .item-price { color: #0f6a52; }
.theme-eid-lantern .limited-note {
    background: rgba(212, 175, 55, 0.12);
    border: 1px solid rgba(181, 145, 47, 0.22);
    color: rgba(23, 49, 38, 0.70);
}
.theme-eid-lantern .summary-row.discount span:last-child { color: #b78b20; }
.theme-eid-lantern .summary-row.final { border-top: 1px solid rgba(181, 145, 47, 0.16); color: #173126; }
.theme-eid-lantern .footer { border-top: 1px solid rgba(181, 145, 47, 0.16); }
.theme-eid-lantern .footer-title { color: #11634f; }
.theme-eid-lantern .footer-text { color: rgba(23, 49, 38, 0.58); }
.theme-eid-lantern .footer-text strong { color: #173126; }
.theme-eid-lantern .theme-note { color: #b78b20; }

.theme-eid-lantern .pattern-overlay {
    position: absolute; inset: 0; opacity: 0.20; pointer-events: none;
    background-image:
        radial-gradient(circle, rgba(212,175,55,0.22) 1.2px, transparent 1.2px),
        radial-gradient(circle, rgba(15,106,82,0.14) 1px, transparent 1px);
    background-size: 34px 34px, 34px 34px;
    background-position: 0 0, 17px 17px;
    mask-image: linear-gradient(to bottom, rgba(0,0,0,0.55), rgba(0,0,0,0.08));
}
.theme-eid-lantern .moon-accent {
    position: absolute; top: 54px; right: 54px; width: 58px; height: 58px;
    border-radius: 50%; box-shadow: -14px 0 0 0 rgba(212, 175, 55, 0.34);
    opacity: 0.95; pointer-events: none;
}
.theme-eid-lantern .star-dot {
    position: absolute; width: 5px; height: 5px; border-radius: 50%;
    background: rgba(212, 175, 55, 0.60); pointer-events: none;
}
.theme-eid-lantern .star-1 { top: 58px; right: 126px; }
.theme-eid-lantern .star-2 { top: 94px; right: 112px; width: 4px; height: 4px; }
.theme-eid-lantern .star-3 { top: 72px; right: 84px; width: 3px; height: 3px; }
.theme-eid-lantern .lantern {
    position: absolute; top: 12px; width: 38px; height: 78px; pointer-events: none;
}
.theme-eid-lantern .lantern::before {
    content: ""; position: absolute; top: -18px; left: 50%; width: 2px; height: 20px;
    background: rgba(181, 145, 47, 0.42); transform: translateX(-50%);
}
.theme-eid-lantern .lantern span {
    position: absolute; left: 50%; top: 8px; transform: translateX(-50%);
    width: 24px; height: 34px; border-radius: 8px;
    background: linear-gradient(180deg, rgba(255,255,255,0.72), rgba(212,175,55,0.10));
    border: 2px solid rgba(181, 145, 47, 0.55);
    box-shadow: 0 6px 12px rgba(181, 145, 47, 0.12);
}
.theme-eid-lantern .lantern span::before {
    content: ""; position: absolute; top: -8px; left: 4px; right: 4px; height: 7px;
    border: 2px solid rgba(181, 145, 47, 0.55); border-bottom: none; border-radius: 4px 4px 0 0;
}
.theme-eid-lantern .lantern span::after {
    content: ""; position: absolute; bottom: -9px; left: 5px; right: 5px; height: 8px;
    background: rgba(181, 145, 47, 0.45); clip-path: polygon(50% 100%, 0 0, 100% 0);
}
.theme-eid-lantern .lantern i {
    position: absolute; left: 50%; top: 19px; transform: translateX(-50%);
    width: 10px; height: 14px; border-radius: 6px; background: rgba(212, 175, 55, 0.28);
}
.theme-eid-lantern .lantern-left { left: 30px; }
.theme-eid-lantern .lantern-right { right: 30px; }
.eid-badge {
    display: inline-block; margin-top: 10px; padding: 7px 16px; border-radius: 999px;
    background: linear-gradient(135deg, #d4af37, #b78b20); color: #ffffff;
    font-size: 14px; font-weight: 900; direction: rtl; unicode-bidi: isolate;
    box-shadow: 0 8px 18px rgba(183, 139, 32, 0.18);
    font-family: "Noto Sans Arabic", "Noto Sans", Arial, sans-serif;
}
'''
}
