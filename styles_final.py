import streamlit as st

def apply_final_styles(theme_name="ocean_light"):
    """
    تطبيق التصميم النهائي الاحترافي المطور (Modern Ocean Glassmorphism)
    - يدعم 4 أنساق لونية (الأزرق المحيطي الفاتح والداكن، الزمرد الصحي، وغروب السكينة)
    - واجهة تفاعلية ذات طابع طبي زجاجي فاخر
    - دعم كامل لاتجاه النصوص العربية والعرض المتناسق (RTL)
    - حلول جذرية لأخطاء الـ CSS السابقة
    """
    st.markdown("""
    <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@300;400;500;600;700;800&family=Outfit:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" rel="stylesheet">
    """, unsafe_allow_html=True)

    
    # تعريف لوحات الألوان الخاصة بالأنساق الأربعة
    themes = {
        "ocean_light": {
            "primary": "#0B5364",
            "primary-light": "#147A8F",
            "primary-glow": "rgba(11, 83, 100, 0.12)",
            "primary-solid-glow": "rgba(11, 83, 100, 0.25)",
            "app-bg": """
                radial-gradient(ellipse at top left, rgba(64, 224, 208, 0.08) 0%, transparent 60%),
                radial-gradient(ellipse at bottom right, rgba(20, 122, 143, 0.08) 0%, transparent 60%),
                linear-gradient(135deg, #f4fafc 0%, #e2eff2 50%, #d8edf1 100%)
            """,
            "card-bg": "rgba(255, 255, 255, 0.75)",
            "card-border": "rgba(208, 236, 244, 0.5)",
            "text-color": "#0A2E3D",
            "text-secondary": "#5c7a82",
            "input-bg": "rgba(255, 255, 255, 0.9)",
            "input-border": "#D0ECF4",
            "sidebar-bg": "linear-gradient(180deg, #09404E 0%, #0B5364 50%, #106679 100%)",
            "sidebar-text": "rgba(255, 255, 255, 0.95)",
            "sidebar-item-bg": "rgba(255, 255, 255, 0.06)",
            "sidebar-item-active": "linear-gradient(135deg, #147A8F 0%, #1B6B7D 100%)",
            "active-border": "#40e0d0",
            "df-header": "linear-gradient(135deg, #0B5364 0%, #147A8F 100%)",
            "shadow-color": "rgba(11, 83, 100, 0.05)"
        },
        "ocean_dark": {
            "primary": "#147A8F",
            "primary-light": "#40e0d0",
            "primary-glow": "rgba(20, 122, 143, 0.22)",
            "primary-solid-glow": "rgba(64, 224, 208, 0.35)",
            "app-bg": """
                radial-gradient(ellipse at top left, rgba(64, 224, 208, 0.1) 0%, transparent 65%),
                radial-gradient(ellipse at bottom right, rgba(20, 122, 143, 0.1) 0%, transparent 65%),
                linear-gradient(135deg, #061317 0%, #081d22 50%, #0c2b33 100%)
            """,
            "card-bg": "rgba(12, 38, 45, 0.8)",
            "card-border": "rgba(20, 122, 143, 0.25)",
            "text-color": "#e2eff2",
            "text-secondary": "#a2c1c7",
            "input-bg": "rgba(12, 38, 45, 0.95)",
            "input-border": "#1b4d58",
            "sidebar-bg": "linear-gradient(180deg, #040d10 0%, #081d22 50%, #0c2b33 100%)",
            "sidebar-text": "rgba(255, 255, 255, 0.95)",
            "sidebar-item-bg": "rgba(255, 255, 255, 0.04)",
            "sidebar-item-active": "linear-gradient(135deg, #147A8F 0%, #1B6B7D 100%)",
            "active-border": "#40e0d0",
            "df-header": "linear-gradient(135deg, #09404E 0%, #147A8F 100%)",
            "shadow-color": "rgba(0, 0, 0, 0.3)"
        },
        "emerald": {
            "primary": "#1E5631",
            "primary-light": "#4C9A2A",
            "primary-glow": "rgba(30, 86, 49, 0.15)",
            "primary-solid-glow": "rgba(76, 154, 42, 0.3)",
            "app-bg": """
                radial-gradient(ellipse at top left, rgba(76, 154, 42, 0.08) 0%, transparent 60%),
                radial-gradient(ellipse at bottom right, rgba(30, 86, 49, 0.08) 0%, transparent 60%),
                linear-gradient(135deg, #f3faf4 0%, #e2f0e6 50%, #d8ebd3 100%)
            """,
            "card-bg": "rgba(255, 255, 255, 0.8)",
            "card-border": "rgba(208, 240, 218, 0.6)",
            "text-color": "#143d22",
            "text-secondary": "#587861",
            "input-bg": "rgba(255, 255, 255, 0.9)",
            "input-border": "#CDECD5",
            "sidebar-bg": "linear-gradient(180deg, #11361c 0%, #1E5631 50%, #2e7a46 100%)",
            "sidebar-text": "rgba(255, 255, 255, 0.95)",
            "sidebar-item-bg": "rgba(255, 255, 255, 0.06)",
            "sidebar-item-active": "linear-gradient(135deg, #2E7A46 0%, #4C9A2A 100%)",
            "active-border": "#85e085",
            "df-header": "linear-gradient(135deg, #1E5631 0%, #2E7A46 100%)",
            "shadow-color": "rgba(30, 86, 49, 0.05)"
        },
        "sunset": {
            "primary": "#8C3A3A",
            "primary-light": "#D97441",
            "primary-glow": "rgba(140, 58, 58, 0.15)",
            "primary-solid-glow": "rgba(217, 116, 65, 0.3)",
            "app-bg": """
                radial-gradient(ellipse at top left, rgba(217, 116, 65, 0.08) 0%, transparent 60%),
                radial-gradient(ellipse at bottom right, rgba(140, 58, 58, 0.08) 0%, transparent 60%),
                linear-gradient(135deg, #faf3f3 0%, #f0e2e2 50%, #ebd8d8 100%)
            """,
            "card-bg": "rgba(255, 255, 255, 0.8)",
            "card-border": "rgba(240, 208, 208, 0.6)",
            "text-color": "#3D1A1A",
            "text-secondary": "#785858",
            "input-bg": "rgba(255, 255, 255, 0.9)",
            "input-border": "#ECCDC7",
            "sidebar-bg": "linear-gradient(180deg, #592020 0%, #8C3A3A 50%, #bf5252 100%)",
            "sidebar-text": "rgba(255, 255, 255, 0.95)",
            "sidebar-item-bg": "rgba(255, 255, 255, 0.06)",
            "sidebar-item-active": "linear-gradient(135deg, #BF5252 0%, #D97441 100%)",
            "active-border": "#ff9980",
            "df-header": "linear-gradient(135deg, #8C3A3A 0%, #BF5252 100%)",
            "shadow-color": "rgba(140, 58, 58, 0.05)"
        },
        "high_contrast_dark": {
            "primary": "#FFD700",
            "primary-light": "#FFFF00",
            "primary-glow": "rgba(255, 215, 0, 0.25)",
            "primary-solid-glow": "rgba(255, 255, 0, 0.4)",
            "app-bg": "linear-gradient(135deg, #000000 0%, #0a0a0a 50%, #121212 100%)",
            "card-bg": "rgba(18, 18, 18, 0.95)",
            "card-border": "rgba(255, 215, 0, 0.5)",
            "text-color": "#FFFFFF",
            "text-secondary": "#CCCCCC",
            "input-bg": "rgba(0, 0, 0, 0.9)",
            "input-border": "#FFD700",
            "sidebar-bg": "linear-gradient(180deg, #000000 0%, #050505 50%, #111111 100%)",
            "sidebar-text": "#FFFFFF",
            "sidebar-item-bg": "rgba(255, 255, 255, 0.05)",
            "sidebar-item-active": "linear-gradient(135deg, #FFD700 0%, #FFFF00 100%)",
            "active-border": "#FFFFFF",
            "df-header": "linear-gradient(135deg, #000000 0%, #FFD700 100%)",
            "shadow-color": "rgba(255, 215, 0, 0.15)"
        }
    }

    # التأكد من صحة اسم النسق، والرجوع للافتراضي إذا تعذر
    if theme_name not in themes:
        theme_name = "ocean_light"
    cfg = themes[theme_name]

    st.markdown(f"""<style>
    /* ==================== Global Styles & Theme Variables ==================== */
    :root {{
        --primary: {cfg['primary']};
        --primary-light: {cfg['primary-light']};
        --primary-glow: {cfg['primary-glow']};
        --primary-solid-glow: {cfg['primary-solid-glow']};
        --app-bg: {cfg['app-bg']};
        --card-bg: {cfg['card-bg']};
        --card-border: {cfg['card-border']};
        --text-color: {cfg['text-color']};
        --text-secondary: {cfg['text-secondary']};
        --input-bg: {cfg['input-bg']};
        --input-border: {cfg['input-border']};
        --sidebar-bg: {cfg['sidebar-bg']};
        --sidebar-text: {cfg['sidebar-text']};
        --sidebar-item-bg: {cfg['sidebar-item-bg']};
        --sidebar-item-active: {cfg['sidebar-item-active']};
        --active-border: {cfg['active-border']};
        --df-header: {cfg['df-header']};
        --shadow-color: {cfg['shadow-color']};
    }}

    * {{
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }}
    
    /* Accessibility Focus States */
    *:focus-visible {{
        outline: 3px solid var(--primary-light) !important;
        outline-offset: 2px !important;
        box-shadow: 0 0 0 4px var(--primary-glow) !important;
    }}
    
    html, body {{
        scroll-behavior: smooth;
    }}
    
        /* ضبط اتجاه النصوص العربية والخط الافتراضي للواجهة */
    .stApp, .block-container, p, h1, h2, h3, h4, h5, h6, label, input, textarea, a, .stMarkdown, .stText {{
        direction: RTL !important;
        text-align: right !important;
        font-family: 'IBM Plex Sans Arabic', 'Outfit', sans-serif !important;
    }}

    /* نطبق الخط على الحاويات العامة ولكن باستثناء دقيق لأي عنصر يحتوي على أيقونة */
    div:not([data-testid="stSidebarCollapseButton"]):not([data-testid="stExpanderToggleIcon"]),
    span:not([class*="stIcon"]):not([class*="material"]),
    button:not([data-testid="stSidebarCollapseButton"]) {{
        font-family: 'IBM Plex Sans Arabic', 'Outfit', sans-serif !important;
    }}

    /* استثناء الأيقونات من خط النصوص لتجنب مشكلة تحولها إلى نصوص */
    .material-icons, .material-symbols-rounded, .material-symbols-outlined, 
    span[class*="material-icons"], span[class*="material-symbols"],
    [data-testid="stSidebarCollapseButton"] *, [data-testid="stExpanderToggleIcon"] *, .stIcon, svg {{
        font-family: "Material Symbols Rounded", "Material Icons", sans-serif !important;
        direction: ltr !important;
    }}

    /* إصلاح المزلقات (Sliders) في الوضع العربي لتجنب تداخل نقاط التعيين */
    div[data-baseweb="slider"] {{
        direction: ltr !important;
    }}

    
    /* إخفاء نص Press Enter to apply الذي يظهر داخل حقول الإدخال */
    [data-testid="InputInstructions"] {{
        display: none !important;
    }}

    /* تخصيص محاذاة عناصر الإدخال بشكل يتوافق مع اللغة العربية */
    div[data-baseweb="select"], 
    div[data-baseweb="input"],
    [data-testid="stSelectbox"],
    [data-testid="stMultiSelect"] {{
        direction: RTL !important;
        text-align: right !important;
    }}
    
    /* تخصيص نصوص العناوين والملصقات لتأخذ ألوان النسق */
    p, span, label, div {{
        color: var(--text-color);
    }}
    
    /* ==================== Premium App Background ==================== */
    .stApp {{
        background: var(--app-bg) !important;
        min-height: 100vh;
    }}
    
    .main .block-container {{
        max-width: 95% !important;
        padding: 3rem 1.5rem !important;
    }}

    /* ==================== Hide Streamlit Default UI Elements ==================== */
    .stDeployButton,
    [data-testid="stToolbar"],
    [data-testid="stHeaderActionElements"],
    footer,
    #MainMenu {{
        display: none !important;
        visibility: hidden !important;
        opacity: 0 !important;
    }}

    /* ==================== Headings ==================== */
    h1 {{
        color: var(--primary) !important;
        font-weight: 900 !important;
        font-size: 2.6rem !important;
        margin-bottom: 16px !important;
        text-shadow: 0 2px 10px var(--primary-glow);
        border-bottom: 2px solid var(--card-border);
        padding-bottom: 10px !important;
    }}

    h2 {{
        color: var(--primary) !important;
        font-weight: 800 !important;
        font-size: 2.1rem !important;
        margin-bottom: 16px !important;
    }}

    h3 {{
        color: var(--primary-light) !important;
        font-weight: 700 !important;
        font-size: 1.6rem !important;
        margin-bottom: 12px !important;
    }}
    
    h4, h5, h6 {{
        color: var(--text-color) !important;
        font-weight: 600 !important;
    }}

    /* ==================== Ultra-Premium Glassmorphic Buttons ==================== */
    .stButton > button {{
        background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%) !important;
        color: white !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 12px !important;
        padding: 12px 28px !important;
        font-weight: 700 !important;
        font-size: 1.05rem !important;
        box-shadow: 0 4px 15px var(--primary-solid-glow) !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        position: relative !important;
        overflow: hidden !important;
        cursor: pointer !important;
    }}

    .stButton > button::before {{
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.25), transparent);
        transition: left 0.6s ease !important;
    }}

    .stButton > button:hover::before {{
        left: 100%;
    }}

    .stButton > button:hover {{
        transform: translateY(-3px) !important;
        box-shadow: 0 10px 25px var(--primary-solid-glow) !important;
        background: linear-gradient(135deg, var(--primary-light) 0%, var(--primary) 100%) !important;
    }}

    .stButton > button:active {{
        transform: translateY(-1px) !important;
        box-shadow: 0 4px 12px var(--primary-glow) !important;
    }}

    /* ==================== Glass Input Fields ==================== */
    .stTextInput > div > div > input,
    .stTextArea textarea,
    .stNumberInput input,
    .stDateInput input {{
        background: var(--input-bg) !important;
        border: 2px solid var(--input-border) !important;
        border-radius: 12px !important;
        padding: 12px 16px !important;
        font-size: 1rem !important;
        color: var(--text-color) !important;
        box-shadow: 0 2px 8px var(--shadow-color) !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }}

    .stTextInput > div > div > input:focus,
    .stTextArea textarea:focus,
    .stNumberInput input:focus,
    .stDateInput input:focus {{
        border-color: var(--primary-light) !important;
        box-shadow: 0 0 0 4px var(--primary-glow) !important;
        outline: none !important;
        background: var(--card-bg) !important;
    }}
    
    .stTextInput > div > div > input::placeholder,
    .stTextArea textarea::placeholder {{
        color: var(--text-secondary) !important;
        opacity: 0.7 !important;
    }}

    /* ضبط حجم التباعد في نماذج الاختيار */
    div[data-baseweb="select"] > div {{
        background: var(--input-bg) !important;
        border: 2px solid var(--input-border) !important;
        border-radius: 12px !important;
        box-shadow: 0 2px 8px var(--shadow-color) !important;
        transition: all 0.3s ease !important;
    }}

    div[data-baseweb="select"]:hover > div {{
        border-color: var(--primary-light) !important;
    }}
    
    div[data-baseweb="select"] * {{
        color: var(--text-color) !important;
    }}

    /* ==================== Elegant Dark Sidebar ==================== */
    [data-testid="stSidebar"] {{
        background: var(--sidebar-bg) !important;
        border-left: 1px solid rgba(255, 255, 255, 0.08) !important;
        box-shadow: -4px 0 30px rgba(0, 0, 0, 0.15) !important;
    }}

    [data-testid="stSidebar"] * {{
        color: var(--sidebar-text) !important;
    }}

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {{
        color: white !important;
    }}

    /* ترقية تصميم أزرار الاختيار (Radio Buttons) بالكامل في القائمة الجانبية لتصبح بطاقات عصرية */
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label {{
        background: var(--sidebar-item-bg) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        padding: 12px 18px !important;
        margin-bottom: 10px !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        cursor: pointer !important;
        font-weight: 600 !important;
        display: flex !important;
        align-items: center !important;
        justify-content: flex-start !important;
        text-align: right !important;
        color: white !important;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.08) !important;
        width: 100% !important;
        gap: 10px !important;
        direction: rtl !important;
    }}
    
    /* إخفاء دائرة الاختيار الافتراضية ومؤشرات الراديو لتفادي أي تداخل أو ازدحام بصري */
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label [data-testid="stWidgetToggleIndicator"],
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label svg,
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label circle {{
        display: none !important;
        visibility: hidden !important;
        opacity: 0 !important;
        width: 0 !important;
        height: 0 !important;
    }}

    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label * {{
        color: white !important;
    }}

    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label .stMarkdown {{
        display: inline-block !important;
        width: auto !important;
        margin: 0 !important;
        padding: 0 !important;
        text-align: right !important;
    }}

    
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label:hover {{
        background: rgba(255, 255, 255, 0.2) !important;
        border-color: var(--active-border) !important;
        transform: translateX(-6px) !important;
        box-shadow: 0 8px 20px var(--primary-glow) !important;
    }}
    
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label[data-checked="true"] {{
        background: var(--sidebar-item-active) !important;
        border-color: var(--active-border) !important;
        box-shadow: 0 6px 20px var(--primary-glow) !important;
        font-weight: 700 !important;
    }}

    /* ==================== Glassmorphism Metrics ==================== */
    [data-testid="stMetric"] {{
        background: var(--card-bg) !important;
        backdrop-filter: blur(10px) !important;
        -webkit-backdrop-filter: blur(10px) !important;
        border: 1px solid var(--card-border) !important;
        border-radius: 16px !important;
        padding: 24px 26px !important;
        box-shadow: 0 4px 15px var(--shadow-color) !important;
        border-left: 5px solid var(--primary-light) !important;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }}

    [data-testid="stMetric"]:hover {{
        box-shadow: 0 12px 32px var(--shadow-color) !important;
        transform: translateY(-5px) !important;
        border-color: var(--primary-light) !important;
        background: rgba(255, 255, 255, 0.9) !important;
    }}

    [data-testid="stMetric"] * {{
        color: var(--primary) !important;
    }}

    /* ==================== Alerts & Messages ==================== */
    .stAlert {{
        background: var(--card-bg) !important;
        backdrop-filter: blur(10px) !important;
        -webkit-backdrop-filter: blur(10px) !important;
        border-radius: 12px !important;
        border: 1px solid var(--card-border) !important;
        border-right: 5px solid var(--primary) !important;
        border-left: none !important;
        box-shadow: 0 4px 15px var(--shadow-color) !important;
        padding: 18px 24px !important;
        transition: all 0.3s ease !important;
    }}

    .stAlert:hover {{
        transform: translateX(-4px) !important;
        box-shadow: 0 8px 25px var(--shadow-color) !important;
    }}
    
    .stAlert * {{
        color: var(--text-color) !important;
    }}

    .stSuccess {{
        border-right-color: #22C55E !important;
        background: linear-gradient(90deg, rgba(34, 197, 94, 0.06), var(--card-bg)) !important;
    }}
    
    .stError {{
        border-right-color: #EF4444 !important;
        background: linear-gradient(90deg, rgba(239, 68, 68, 0.06), var(--card-bg)) !important;
    }}

    .stWarning {{
        border-right-color: #F59E0B !important;
        background: linear-gradient(90deg, rgba(245, 158, 11, 0.06), var(--card-bg)) !important;
    }}

    .stInfo {{
        border-right-color: #3B82F6 !important;
        background: linear-gradient(90deg, rgba(59, 130, 246, 0.06), var(--card-bg)) !important;
    }}

    /* ==================== Beautiful Custom Tabs ==================== */
    .stTabs [data-baseweb="tab-list"] {{
        background: var(--card-bg) !important;
        backdrop-filter: blur(10px) !important;
        -webkit-backdrop-filter: blur(10px) !important;
        border: 1px solid var(--card-border) !important;
        border-radius: 16px !important;
        padding: 8px !important;
        box-shadow: 0 4px 15px var(--shadow-color) !important;
        gap: 6px !important;
    }}

    .stTabs [data-baseweb="tab"] {{
        border-radius: 12px !important;
        padding: 12px 26px !important;
        font-weight: 600 !important;
        color: var(--text-secondary) !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }}

    .stTabs [aria-selected="true"] {{
        background: var(--sidebar-item-active) !important;
        color: white !important;
        box-shadow: 0 6px 15px var(--primary-glow) !important;
        font-weight: 700 !important;
    }}

    /* ==================== Expanders ==================== */
    .streamlit-expanderHeader {{
        background: var(--card-bg) !important;
        border-radius: 12px !important;
        border: 1px solid var(--card-border) !important;
        box-shadow: 0 4px 12px var(--shadow-color) !important;
        transition: all 0.3s ease !important;
        padding: 14px 20px !important;
    }}
    
    .streamlit-expanderHeader:hover {{
        background: var(--card-bg) !important;
        border-color: var(--primary-light) !important;
        box-shadow: 0 6px 20px var(--primary-glow) !important;
    }}
    
    .streamlit-expanderHeader * {{
        color: var(--primary) !important;
    }}

    /* ==================== Dataframes & Tables ==================== */
    .stDataFrame {{
        border-radius: 14px !important;
        overflow: hidden !important;
        box-shadow: 0 6px 20px var(--shadow-color) !important;
        border: 1px solid var(--card-border) !important;
    }}
    
    .stDataFrame table {{
        width: 100% !important;
    }}
    
    .stDataFrame thead th {{
        background: var(--df-header) !important;
        color: white !important;
        font-weight: 700 !important;
        padding: 12px 16px !important;
    }}
    
    .stDataFrame tbody tr:hover {{
        background: var(--primary-glow) !important;
    }}

    /* ==================== Custom Smooth Scrollbar ==================== */
    ::-webkit-scrollbar {{
        width: 8px;
        height: 8px;
    }}

    ::-webkit-scrollbar-track {{
        background: var(--input-bg) !important;
        border-radius: 8px !important;
    }}

    ::-webkit-scrollbar-thumb {{
        background: linear-gradient(180deg, var(--primary) 0%, var(--primary-light) 100%) !important;
        border-radius: 8px !important;
        box-shadow: inset 0 0 6px rgba(0, 0, 0, 0.1) !important;
    }}

    ::-webkit-scrollbar-thumb:hover {{
        background: linear-gradient(180deg, var(--primary-light) 0%, var(--primary) 100%) !important;
    }}
    
    /* ==================== Premium Cards & Containers ==================== */
    .card-modern {{
        background: var(--card-bg) !important;
        backdrop-filter: blur(12px) !important;
        -webkit-backdrop-filter: blur(12px) !important;
        border-radius: 16px !important;
        padding: 28px !important;
        box-shadow: 0 8px 32px var(--shadow-color) !important;
        border: 1px solid var(--card-border) !important;
        border-top: 4px solid var(--primary) !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        margin-bottom: 24px !important;
    }}
    
    .card-modern:hover {{
        transform: translateY(-5px) !important;
        box-shadow: 0 16px 40px var(--primary-glow) !important;
        border-color: var(--primary-light) !important;
    }}

    /* ==================== Links & Interactions ==================== */
    a {{
        color: var(--primary) !important;
        text-decoration: none !important;
        transition: all 0.2s ease !important;
        font-weight: 600 !important;
    }}
    
    a:hover {{
        color: var(--primary-light) !important;
        text-decoration: underline !important;
    }}
    
    /* ==================== Premium Dialog Layout ==================== */
    [data-testid="stDialog"] {{
        background: var(--card-bg) !important;
        backdrop-filter: blur(15px) !important;
        border-radius: 20px !important;
        border: 1px solid var(--card-border) !important;
        box-shadow: 0 15px 50px rgba(0, 0, 0, 0.15) !important;
    }}
    
    /* ==================== Interactive Breathing Circle (4-7-8) ==================== */
    .breathing-container {{
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 30px;
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 20px;
        margin-top: 15px;
        text-align: center;
        box-shadow: 0 8px 32px var(--shadow-color);
        max-width: 480px;
        margin-left: auto;
        margin-right: auto;
    }}
    
    .breathing-ring-outer {{
        width: 220px;
        height: 220px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        background: radial-gradient(circle, var(--primary-glow) 0%, transparent 70%);
        border: 3px dashed var(--primary-light);
        margin: 25px auto;
        position: relative;
        transition: all 0.5s ease;
    }}
    
    .breathing-ring-inner {{
        width: 150px;
        height: 150px;
        border-radius: 50%;
        background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        color: white !important;
        font-weight: 800;
        font-size: 1.4rem;
        box-shadow: 0 10px 25px var(--primary-glow);
        transition: transform 1s ease-in-out, box-shadow 1s ease-in-out;
    }}
    
    /* Animation states controlled via JavaScript */
    .breathing-ring-outer.inhale {{
        border-style: solid;
        border-color: var(--active-border);
        box-shadow: 0 0 35px var(--primary-glow);
    }}
    
    .breathing-ring-inner.inhale {{
        transform: scale(1.25);
        box-shadow: 0 15px 35px var(--primary-solid-glow);
    }}
    
    .breathing-ring-outer.hold {{
        border-color: var(--active-border);
        box-shadow: 0 0 45px var(--primary-solid-glow);
    }}
    
    .breathing-ring-inner.hold {{
        transform: scale(1.25);
        background: linear-gradient(135deg, var(--primary-light) 0%, var(--active-border) 100%);
        box-shadow: 0 20px 45px var(--primary-solid-glow);
    }}
    
    .breathing-ring-outer.exhale {{
        border-style: dashed;
        border-color: var(--primary-light);
    }}
    
    .breathing-ring-inner.exhale {{
        transform: scale(0.9);
        box-shadow: 0 5px 15px var(--shadow-color);
    }}

    /* ==================== Winding Recovery Roadmap ==================== */
    .roadmap-container {{
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 20px;
        padding: 30px;
        box-shadow: 0 8px 32px var(--shadow-color);
        margin: 24px 0;
        width: 100%;
    }}
    
    .roadmap-grid {{
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(130px, 1fr));
        gap: 25px;
        justify-content: center;
        align-items: center;
        max-width: 1000px;
        margin: 0 auto;
    }}
    
    .roadmap-node-link {{
        text-decoration: none !important;
        display: block;
    }}
    
    .roadmap-node {{
        background: var(--card-bg);
        border: 3px solid var(--card-border);
        border-radius: 24px;
        padding: 20px 15px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        position: relative;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 6px 15px var(--shadow-color);
        cursor: pointer;
        text-align: center;
        min-height: 120px;
    }}
    
    .roadmap-node:hover {{
        transform: translateY(-8px);
        box-shadow: 0 15px 30px var(--primary-glow);
        border-color: var(--primary-light);
    }}
    
    .roadmap-node.completed {{
        background: linear-gradient(135deg, rgba(34, 197, 94, 0.15) 0%, rgba(34, 197, 94, 0.05) 100%) !important;
        border-color: #22C55E !important;
    }}
    
    .roadmap-node.completed .roadmap-node-num {{
        color: #22C55E !important;
    }}
    
    .roadmap-node.completed .roadmap-node-badge {{
        background: #22C55E !important;
        color: white !important;
    }}
    
    .roadmap-node.current {{
        background: linear-gradient(135deg, var(--primary-glow) 0%, transparent 100%) !important;
        border-color: var(--primary-light) !important;
        box-shadow: 0 0 20px var(--primary-solid-glow) !important;
    }}
    
    .roadmap-node.current::after {{
        content: '●';
        position: absolute;
        top: 6px;
        right: 12px;
        color: var(--active-border);
        font-size: 14px;
        animation: pulse 1.5s infinite alternate;
    }}
    
    .roadmap-node.current .roadmap-node-num {{
        color: var(--primary) !important;
    }}
    
    .roadmap-node.current .roadmap-node-badge {{
        background: var(--primary) !important;
        color: white !important;
    }}
    
    .roadmap-node.locked {{
        background: rgba(150, 150, 150, 0.05) !important;
        border-color: rgba(150, 150, 150, 0.15) !important;
        opacity: 0.7;
    }}
    
    .roadmap-node.locked .roadmap-node-num {{
        color: var(--text-secondary) !important;
        opacity: 0.6;
    }}
    
    .roadmap-node.locked .roadmap-node-badge {{
        background: var(--text-secondary) !important;
        color: white !important;
        opacity: 0.6;
    }}
    
    .roadmap-node-num {{
        font-size: 2.2rem;
        font-weight: 900;
        margin-bottom: 8px;
        line-height: 1;
    }}
    
    .roadmap-node-title {{
        font-size: 0.85rem;
        font-weight: 700;
        color: var(--text-color);
        margin-bottom: 8px;
    }}
    
    .roadmap-node-badge {{
        font-size: 0.75rem;
        font-weight: bold;
        padding: 4px 10px;
        border-radius: 12px;
        background: var(--card-border);
        color: var(--text-color);
    }}
    </style>""", unsafe_allow_html=True)
    return cfg

