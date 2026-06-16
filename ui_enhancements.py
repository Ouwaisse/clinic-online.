"""
تحسينات واجهة المستخدم المتقدمة
Advanced UI Enhancements
"""

import streamlit as st

def inject_advanced_animations():
    """إضافة حركات وتأثيرات متقدمة"""
    st.markdown("""
    <style>
    /* ==================== Animations ==================== */
    @keyframes slideInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideInRight {
        from {
            opacity: 0;
            transform: translateX(-20px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }
    
    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-10px); }
    }
    
    @keyframes glow {
        0%, 100% { box-shadow: 0 0 5px rgba(11, 83, 100, 0.3); }
        50% { box-shadow: 0 0 15px rgba(11, 83, 100, 0.5); }
    }
    
    @keyframes shimmer {
        0% { background-position: -1000px 0; }
        100% { background-position: 1000px 0; }
    }
    
    /* Apply animations */
    .stApp > div:first-child > div {
        animation: slideInUp 0.6s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .stButton > button {
        animation: slideInUp 0.5s ease-out;
    }
    
    [data-testid="stMetric"] {
        animation: slideInRight 0.5s ease-out;
    }
    
    .stAlert {
        animation: slideInDown 0.4s ease-out;
    }
    
    /* ==================== Gradient Backgrounds ==================== */
    .gradient-bg-primary {
        background: linear-gradient(135deg, #0B5364 0%, #147A8F 100%);
        color: white;
    }
    
    .gradient-bg-success {
        background: linear-gradient(135deg, #22C55E 0%, #16A34A 100%);
        color: white;
    }
    
    .gradient-bg-warning {
        background: linear-gradient(135deg, #F59E0B 0%, #D97706 100%);
        color: white;
    }
    
    .gradient-bg-danger {
        background: linear-gradient(135deg, #EF4444 0%, #DC2626 100%);
        color: white;
    }
    
    /* ==================== Glass Morphism ==================== */
    .glass {
        background: rgba(255, 255, 255, 0.7) !important;
        backdrop-filter: blur(10px) !important;
        -webkit-backdrop-filter: blur(10px) !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 12px !important;
    }
    
    .glass:hover {
        background: rgba(255, 255, 255, 0.8) !important;
        border-color: rgba(11, 83, 100, 0.2) !important;
    }
    
    /* ==================== Shadows ==================== */
    .shadow-sm {
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
    }
    
    .shadow-md {
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .shadow-lg {
        box-shadow: 0 10px 15px rgba(0, 0, 0, 0.1);
    }
    
    .shadow-xl {
        box-shadow: 0 20px 25px rgba(0, 0, 0, 0.15);
    }
    
    /* ==================== Badges ==================== */
    .badge {
        display: inline-block;
        padding: 6px 12px;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.875rem;
        transition: all 0.2s ease;
    }
    
    .badge-primary {
        background: rgba(11, 83, 100, 0.1);
        color: #0B5364;
    }
    
    .badge-success {
        background: rgba(34, 197, 94, 0.1);
        color: #22C55E;
    }
    
    .badge-warning {
        background: rgba(245, 158, 11, 0.1);
        color: #F59E0B;
    }
    
    .badge-danger {
        background: rgba(239, 68, 68, 0.1);
        color: #EF4444;
    }
    
    .badge:hover {
        transform: scale(1.05);
    }
    
    /* ==================== Stats Card ==================== */
    .stat-card {
        background: linear-gradient(145deg, #ffffff 0%, #f4f7f8 100%);
        border-radius: 16px;
        padding: 24px 20px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(11, 83, 100, 0.05);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        border: 1px solid rgba(208, 236, 244, 0.6);
        position: relative;
        overflow: hidden;
    }
    
    .stat-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 4px;
        background: linear-gradient(90deg, #0B5364, #40e0d0);
        opacity: 0;
        transition: opacity 0.3s ease;
    }

    .stat-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 12px 28px rgba(11, 83, 100, 0.12);
        border-color: #0B5364;
    }

    .stat-card:hover::before {
        opacity: 1;
    }
    
    .stat-icon {
        font-size: 2.8rem;
        margin-bottom: 16px;
        filter: drop-shadow(0 4px 6px rgba(0,0,0,0.1));
        transition: transform 0.3s ease;
    }

    .stat-card:hover .stat-icon {
        transform: scale(1.1);
    }
    
    .stat-value {
        font-size: 2.2rem;
        font-weight: 900;
        color: #0B5364;
        margin-bottom: 6px;
        line-height: 1.2;
    }
    
    .stat-label {
        font-size: 1rem;
        color: #5c7a82;
        font-weight: 700;
    }
    
    /* ==================== Feature Card ==================== */
    .feature-card {
        background: linear-gradient(145deg, #ffffff 0%, #f8fafb 100%);
        border-radius: 16px;
        padding: 28px 20px;
        text-align: center;
        box-shadow: 0 4px 16px rgba(11, 83, 100, 0.06);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        border: 1px solid rgba(208, 236, 244, 0.5);
    }
    
    .feature-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 16px 35px rgba(11, 83, 100, 0.12);
        border-color: #147A8F;
    }
    
    .feature-icon {
        font-size: 3.2rem;
        margin-bottom: 18px;
        filter: drop-shadow(0 4px 8px rgba(0,0,0,0.08));
    }
    
    .feature-title {
        font-size: 1.4rem;
        font-weight: 800;
        color: #0B5364;
        margin-bottom: 14px;
    }
    
    .feature-description {
        font-size: 1rem;
        color: #666;
        line-height: 1.7;
    }
    
    /* ==================== Timeline ==================== */
    .timeline {
        position: relative;
        padding: 20px 0;
    }
    
    .timeline::before {
        content: '';
        position: absolute;
        right: 0;
        top: 0;
        bottom: 0;
        width: 2px;
        background: linear-gradient(180deg, #0B5364 0%, #147A8F 50%, transparent 100%);
    }
    
    .timeline-item {
        margin-bottom: 30px;
        padding-right: 40px;
        position: relative;
    }
    
    .timeline-dot {
        position: absolute;
        right: -8px;
        top: 0;
        width: 16px;
        height: 16px;
        border-radius: 50%;
        background: white;
        border: 3px solid #0B5364;
        box-shadow: 0 0 0 4px rgba(11, 83, 100, 0.1);
    }
    
    .timeline-content {
        background: linear-gradient(135deg, #ffffff 0%, #f8fafb 100%);
        border-radius: 10px;
        padding: 16px;
        box-shadow: 0 2px 12px rgba(11, 83, 100, 0.08);
        border: 1px solid #D0ECF4;
    }
    
    /* ==================== Progress Bar ==================== */
    .progress-bar {
        height: 8px;
        background: #e0e0e0;
        border-radius: 10px;
        overflow: hidden;
        box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.06);
    }
    
    .progress-fill {
        height: 100%;
        background: linear-gradient(90deg, #0B5364 0%, #147A8F 100%);
        border-radius: 10px;
        transition: width 0.6s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 0 10px rgba(11, 83, 100, 0.3);
    }
    
    /* ==================== Divider ==================== */
    .divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, #0B5364, transparent);
        margin: 24px 0;
        border-radius: 1px;
    }
    
    /* ==================== Custom Text Effects ==================== */
    .gradient-text {
        background: linear-gradient(135deg, #0B5364 0%, #147A8F 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 800;
    }
    
    .highlight-text {
        background: linear-gradient(120deg, rgba(11, 83, 100, 0.2), rgba(20, 122, 143, 0.2));
        padding: 2px 6px;
        border-radius: 4px;
    }
    
    /* ==================== Spinner ==================== */
    .spinner {
        display: inline-block;
        width: 50px;
        height: 50px;
        border: 4px solid rgba(11, 83, 100, 0.2);
        border-top-color: #0B5364;
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }
    
    @keyframes spin {
        to { transform: rotate(360deg); }
    }
    </style>
    """, unsafe_allow_html=True)


def render_enhanced_header(title, subtitle="", icon="🏥"):
    """تقديم رأس محسّن"""
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #0B5364 0%, #147A8F 100%);
        border-radius: 12px;
        padding: 32px 24px;
        margin-bottom: 24px;
        color: white;
        box-shadow: 0 8px 24px rgba(11, 83, 100, 0.15);
    ">
        <div style="display: flex; align-items: center; gap: 16px; margin-bottom: 12px;">
            <span style="font-size: 2.5rem;">{icon}</span>
            <h1 style="margin: 0; color: white; font-size: 2.2rem; font-weight: 900;">
                {title}
            </h1>
        </div>
        {f'<p style="margin: 0; color: rgba(255, 255, 255, 0.9); font-size: 1.1rem;">{subtitle}</p>' if subtitle else ''}
    </div>
    """, unsafe_allow_html=True)


def render_stat_cards(stats):
    """تقديم بطاقات إحصائيات محسّنة"""
    cols = st.columns(len(stats))
    for col, (label, value, icon) in zip(cols, stats):
        with col:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon">{icon}</div>
                <div class="stat-value">{value}</div>
                <div class="stat-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)


def render_feature_cards(features):
    """تقديم بطاقات الميزات محسّنة"""
    cols = st.columns(min(len(features), 3))
    for idx, feature in enumerate(features):
        with cols[idx % 3]:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{feature.get('icon', '✨')}</div>
                <div class="feature-title">{feature.get('title', '')}</div>
                <div class="feature-description">{feature.get('description', '')}</div>
            </div>
            """, unsafe_allow_html=True)


def render_alert_box(message, type="info", icon="ℹ️"):
    """تقديم صندوق تنبيه محسّن"""
    color_map = {
        "info": "#3B82F6",
        "success": "#22C55E",
        "warning": "#F59E0B",
        "error": "#EF4444",
    }
    color = color_map.get(type, "#3B82F6")
    
    st.markdown(f"""
    <div role="alert" aria-live="polite" style="
        background: linear-gradient(90deg, rgba(255, 255, 255, 0.8), white);
        border-left: 4px solid {color};
        border-radius: 8px;
        padding: 16px 20px;
        margin: 12px 0;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
    ">
        <div style="display: flex; align-items: center; gap: 12px;">
            <span style="font-size: 1.5rem;">{icon}</span>
            <span style="color: #333; font-weight: 500; line-height: 1.6;">{message}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_progress_bar(percent, label=""):
    """تقديم شريط تقدم بلمسة زجاجية احترافية"""
    percent = max(0, min(100, int(percent)))
    st.markdown(f"""
    <div style="margin-bottom: 24px; direction: rtl; text-align: right;">
        {f'<p style="margin: 0 0 8px 0; font-weight: 700; color: #0B5364; font-size: 0.95rem;">{label}</p>' if label else ''}
        <div class="progress-bar" role="progressbar" aria-valuenow="{percent}" aria-valuemin="0" aria-valuemax="100" tabindex="0">
            <div class="progress-fill" style="width: {percent}%;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

