# =================================================================
# نظام إدارة العيادة والتعافي (Clinic Management System)
# =================================================================

import streamlit as st
import streamlit.components.v1 as components


# إزالة أي عنصر ديناميكي يظهر كنص keyboard_ar أثناء التشغيل
components.html("""
<script>
(function () {
    const parentDoc = window.parent.document;
    function removeKeyboardText(node) {
        if (!node) return;
        if (node.nodeType === Node.TEXT_NODE) {
            const txt = (node.nodeValue || "").trim();
            if (txt.startsWith("keyboard_")) {
                node.nodeValue = "";
            }
        } else if (node.nodeName !== "SCRIPT" && node.nodeName !== "STYLE") {
            node.childNodes.forEach(removeKeyboardText);
        }
    }
    
    if (parentDoc) {
        // Initial cleanup
        removeKeyboardText(parentDoc.body);
        
        // Use MutationObserver for performance instead of setInterval
        const observer = new MutationObserver((mutations) => {
            mutations.forEach((mutation) => {
                if (mutation.type === 'childList') {
                    mutation.addedNodes.forEach((node) => {
                        removeKeyboardText(node);
                    });
                } else if (mutation.type === 'characterData') {
                    removeKeyboardText(mutation.target);
                }
            });
        });
        
        observer.observe(parentDoc.body, {
            childList: true,
            subtree: true,
            characterData: true
        });
    }
})();
</script>
""", height=0, width=0)

import pandas as pd
import json
import os
import re
import hashlib
import secrets
import shutil
import sqlite3
import html
from datetime import datetime, date, time, timedelta

# استيراد الملفات المنفصلة
from translations import TRANSLATIONS, PHRASE_TRANSLATIONS, tr
from clinical_content import (
    WEEKLY_STAGE_PROMPTS, DAILY_QUESTION_TEMPLATES, GAME_STAGE_PROGRAM,
    DAILY_GAME_STAGES, SESSIONS_DB, METRICS_DB, METRIC_KEYS, METRIC_LABELS,
    METRIC_SCORING_CONFIG, calculate_metric_score, metric_severity_from_interpretation,
    metric_interpretation_badge_html
)
from styles_final import apply_final_styles
from ui_enhancements import (
    inject_advanced_animations, render_enhanced_header,
    render_stat_cards, render_feature_cards, render_alert_box
)
from charts_enhancements import (
    create_modern_gauge, create_progress_chart, create_line_chart,
    create_pie_chart, create_bar_chart, render_stat_box, render_table
)
from notifications_enhancements import (
    show_success_message, show_error_message, show_warning_message,
    show_info_message, show_badge, show_loading_spinner, show_empty_state
)
from components_enhancements import (
    render_info_card, render_section_header, render_content_box,
    render_success_box, render_error_box, render_warning_box,
    render_divider, render_feature_list, render_stats_row
)

# =================================================================
# تكوين الصفحة والتهيئة المبكرة للمظهر
# =================================================================
st.set_page_config(page_title="عيادة الملاذ الآمن", layout="wide")

def get_user_theme_early():
    """قراءة مظهر المستخدم مباشرة من قاعدة بيانات SQLite قبل تحميل باقي الصفحة لتجنب مشاكل الترتيب"""
    try:
        import sqlite3
        import json
        if "temp_theme" in st.session_state:
            return st.session_state.temp_theme
        conn = sqlite3.connect("clinic_data.db", timeout=10)
        row = conn.execute("SELECT v FROM kv WHERE k = 'users'").fetchone()
        conn.close()
        if row:
            users = json.loads(row[0])
            if st.session_state.get("is_auth", False):
                uid = st.session_state.get("uid")
                return users.get(uid, {}).get("theme", "ocean_light")
    except Exception:
        pass
    return "ocean_light"

# الحصول على مظهر المستخدم الحالي وتخزين تكوينه
current_theme = get_user_theme_early()
st.session_state.theme_cfg = apply_final_styles(current_theme)
inject_advanced_animations()




# =================================================================
# وظائف مساعدة للواجهة الاحترافية (Professional UI Helpers)
# =================================================================
def render_hero_section(title, subtitle, button_text="", button_url=""):
    """Render a modern hero section with gradient background"""
    button_html = ""
    if button_text:
        button_html = f"""
        <button class='btn-hero' onclick="window.location.href='{button_url}'" style='
            background: white;
            color: var(--primary-600);
            border: none;
            padding: 16px 32px;
            border-radius: 12px;
            font-size: 1.1rem;
            font-weight: 700;
            cursor: pointer;
            margin-top: 24px;
            box-shadow: var(--shadow-lg);
            transition: var(--transition-base);
        '>
            {button_text}
        </button>
        """
    
    st.markdown(f"""
    <div class='hero-section'>
        <div class='hero-content'>
            <h1 style='font-size: 3rem; font-weight: 900; margin-bottom: 16px; color: white;'>
                {title}
            </h1>
            <p style='font-size: 1.3rem; opacity: 0.95; margin-bottom: 24px; color: white;'>
                {subtitle}
            </p>
            {button_html}
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_modern_stats(stats_dict):
    """Render modern stats grid with animations
    stats_dict: {label: {"value": value, "icon": icon, "change": change}, ...}
    """
    cols = st.columns(len(stats_dict))
    for idx, (label, data) in enumerate(stats_dict.items()):
        with cols[idx]:
            value = data.get("value", "0")
            icon = data.get("icon", "📊")
            change = data.get("change", "")
            
            change_html = ""
            if change:
                change_color = "#22c55e" if "+" in change else "#ef4444"
                change_html = f"<span style='color: {change_color}; font-size: 0.9rem; font-weight: 600;'>{change}</span>"
            
            st.markdown(f"""
            <div class='stat-card'>
                <div class='stat-icon'>{icon}</div>
                <div class='stat-value'>{value}</div>
                <div class='stat-label'>{label}</div>
                {change_html}
            </div>
            """, unsafe_allow_html=True)

def render_feature_grid(features):
    """Render modern feature cards grid
    features: [{"title": title, "description": desc, "icon": icon}, ...]
    """
    cols = st.columns(min(len(features), 3))
    for i, feature in enumerate(features):
        with cols[i % 3]:
            st.markdown(f"""
            <div class='feature-card'>
                <div class='feature-icon'>{feature['icon']}</div>
                <div class='feature-title'>{feature['title']}</div>
                <div class='feature-description'>{feature['description']}</div>
            </div>
            """, unsafe_allow_html=True)

def render_modern_card(title, content, icon="📋", footer=""):
    """Render a modern card with enhanced styling"""
    footer_html = f"<div style='margin-top: 16px; padding-top: 16px; border-top: 1px solid var(--neutral-200); color: var(--neutral-500); font-size: 0.9rem;'>{footer}</div>" if footer else ""
    
    st.markdown(f"""
    <div class='card-modern'>
        <div style='display: flex; align-items: center; margin-bottom: 20px;'>
            <div style='font-size: 2rem; margin-left: 12px;'>{icon}</div>
            <h3 style='margin: 0; color: var(--neutral-800); font-size: 1.4rem; font-weight: 700;'>{title}</h3>
        </div>
        <div style='color: var(--neutral-600); line-height: 1.7;'>
            {content}
        </div>
        {footer_html}
    </div>
    """, unsafe_allow_html=True)

def render_timeline(events):
    """Render a modern timeline component
    events: [{"title": title, "description": desc, "time": time}, ...]
    """
    st.markdown("<div class='timeline'>", unsafe_allow_html=True)
    
    for event in events:
        st.markdown(f"""
        <div class='timeline-item'>
            <div class='timeline-dot'></div>
            <div class='timeline-content'>
                <h4 style='margin: 0 0 8px 0; color: var(--neutral-800); font-weight: 600;'>{event['title']}</h4>
                <p style='margin: 0 0 8px 0; color: var(--neutral-600); font-size: 0.95rem;'>{event['description']}</p>
                <small style='color: var(--neutral-400);'>{event['time']}</small>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

def show_toast(message, type="info", duration=3000):
    """Show a modern toast notification"""
    toast_class = f"toast-{type}"
    
    st.markdown(f"""
    <div id='toast' class='toast {toast_class}'>
        {message}
    </div>
    <script>
        setTimeout(function() {{
            document.getElementById('toast').style.display = 'none';
        }}, {duration});
    </script>
    """, unsafe_allow_html=True)

def render_glass_card(title, content, icon="🎯"):
    """Render a glass morphism card"""
    st.markdown(f"""
    <div class='glass' style='padding: 32px; margin-bottom: 24px;'>
        <div style='display: flex; align-items: center; margin-bottom: 20px;'>
            <div style='font-size: 2.5rem; margin-left: 16px; filter: drop-shadow(0 4px 6px rgba(0, 0, 0, 0.1));'>{icon}</div>
            <h3 style='margin: 0; color: var(--neutral-800); font-size: 1.5rem; font-weight: 700; text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);'>{title}</h3>
        </div>
        <div style='color: var(--neutral-700); line-height: 1.8; font-size: 1.1rem;'>
            {content}
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_gradient_text(text, size="1.5rem"):
    """Render text with gradient effect"""
    st.markdown(f"""
    <div class='gradient-text' style='font-size: {size}; font-weight: 800; text-align: center; margin: 24px 0;'>
        {text}
    </div>
    """, unsafe_allow_html=True)

def render_modern_divider():
    """Render a modern divider with gradient"""
    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

@st.dialog("جاري المعالجة...", width="small")
def show_loading_dialog(message="يرجى الانتظار..."):
    """Show professional loading dialog"""
    st.markdown(f"""
    <div style='text-align: center; padding: 20px;'>
        <div class='spinner' style='width: 60px; height: 60px; margin: 0 auto 16px auto; border-width: 4px;'></div>
        <p style='margin: 0; font-weight: 600; color: var(--primary-600); font-size: 1.1rem;'>{message}</p>
    </div>
    """, unsafe_allow_html=True)

@st.dialog("🆘 خطة الطوارئ والدعم التفاعلي", width="large")
def show_sos_dialog(p_rec):
    emergency_phone = p_rec.get("emergency_contact", "")
    
    st.markdown("""
    <div style='text-align: center; margin-bottom: 20px;'>
        <h3 style='color: var(--primary); margin: 0;'>خطة الاسترخاء وإدارة الرغبة أو القلق</h3>
        <p style='color: var(--text-secondary); margin: 5px 0 0 0;'>طبّق هذه الخطوات فوراً عند اشتداد الرغبة أو الشعور بالقلق الشديد</p>
    </div>
    """, unsafe_allow_html=True)
    
    col_breath, col_contacts = st.columns([1.2, 0.8])
    
    with col_breath:
        st.markdown("#### 💨 تمرين التنفس التفاعلي (4-7-8)")
        
        cfg = st.session_state.get("theme_cfg", {})
        primary = cfg.get("primary", "#0B5364")
        primary_light = cfg.get("primary-light", "#147A8F")
        primary_glow = cfg.get("primary-glow", "rgba(11, 83, 100, 0.12)")
        primary_solid_glow = cfg.get("primary-solid-glow", "rgba(11, 83, 100, 0.25)")
        card_bg = cfg.get("card-bg", "rgba(255, 255, 255, 0.75)")
        card_border = cfg.get("card-border", "rgba(208, 236, 244, 0.5)")
        text_color = cfg.get("text-color", "#0A2E3D")
        input_border = cfg.get("input-border", "#D0ECF4")
        active_border = cfg.get("active-border", "#40e0d0")
        
        breathing_html = f"""
        <!DOCTYPE html>
        <html dir="rtl">
        <head>
            <meta charset="UTF-8">
            <style>
                @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;700;800&family=Outfit:wght@400;700;800;900&display=swap');
                :root {{
                    --primary: {primary};
                    --primary-light: {primary_light};
                    --primary-glow: {primary_glow};
                    --primary-solid-glow: {primary_solid_glow};
                    --card-bg: {card_bg};
                    --card-border: {card_border};
                    --text-color: {text_color};
                    --input-border: {input_border};
                    --active-border: {active_border};
                }}
                body {{
                    font-family: 'IBM Plex Sans Arabic', 'Outfit', sans-serif;


                    background: transparent;
                    margin: 0;
                    padding: 0;
                    display: flex;
                    justify-content: center;
                    align-items: flex-start;
                    padding-top: 20px;
                }}
                .breathing-card {{
                    width: 100%;
                    max-width: 420px;
                    padding: 20px;
                    background: var(--card-bg);
                    border: 1px solid var(--card-border);
                    border-radius: 16px;
                    text-align: center;
                    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
                }}
                .breathing-ring-outer {{
                    width: 170px;
                    height: 170px;
                    border-radius: 50%;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    background: radial-gradient(circle, var(--primary-glow) 0%, transparent 70%);
                    border: 3px dashed var(--primary-light);
                    margin: 15px auto;
                    transition: all 1s ease-in-out;
                }}
                .breathing-ring-inner {{
                    width: 120px;
                    height: 120px;
                    border-radius: 50%;
                    background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    color: white;
                    font-weight: 800;
                    font-size: 1.2rem;
                    box-shadow: 0 6px 15px var(--primary-glow);
                    transition: transform 1s ease-in-out, background 1s ease-in-out;
                }}
                .breathing-ring-outer.inhale {{
                    border-style: solid;
                    border-color: var(--active-border);
                    box-shadow: 0 0 25px var(--primary-glow);
                }}
                .breathing-ring-inner.inhale {{
                    transform: scale(1.25);
                    box-shadow: 0 10px 25px var(--primary-solid-glow);
                }}
                .breathing-ring-outer.hold {{
                    border-color: var(--active-border);
                    box-shadow: 0 0 35px var(--primary-solid-glow);
                }}
                .breathing-ring-inner.hold {{
                    transform: scale(1.25);
                    background: linear-gradient(135deg, var(--primary-light) 0%, var(--active-border) 100%);
                    box-shadow: 0 12px 30px var(--primary-solid-glow);
                }}
                .breathing-ring-outer.exhale {{
                    border-style: dashed;
                    border-color: var(--primary-light);
                }}
                .breathing-ring-inner.exhale {{
                    transform: scale(0.95);
                    box-shadow: 0 3px 10px rgba(0,0,0,0.1);
                }}
                .timer-display {{
                    margin: 10px 0;
                }}
                .soundscape-control {{
                    margin: 15px 0;
                    padding: 10px;
                    background: rgba(0,0,0,0.03);
                    border-radius: 10px;
                    border: 1px solid var(--card-border);
                    text-align: right;
                }}
                .soundscape-control label {{
                    font-weight: 700;
                    color: var(--primary);
                    font-size: 0.9rem;
                    display: block;
                    margin-bottom: 6px;
                }}
                .soundscape-control select {{
                    width: 100%;
                    padding: 6px;
                    border-radius: 6px;
                    border: 1px solid var(--input-border);
                    background: white;
                    font-family: 'Cairo', sans-serif;
                    font-size: 0.85rem;
                }}
                .btn-breathing {{
                    background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
                    color: white;
                    border: none;
                    padding: 10px 20px;
                    border-radius: 8px;
                    font-weight: 700;
                    font-size: 0.95rem;
                    cursor: pointer;
                    width: 100%;
                    box-shadow: 0 3px 10px var(--primary-glow);
                }}
            </style>
        </head>
        <body>
            <div class="breathing-card">
                <div class="breathing-ring-outer" id="outer-ring">
                    <div class="breathing-ring-inner" id="inner-ring">
                        <span id="breath-text">ابدأ</span>
                    </div>
                </div>
                
                <div class="timer-display">
                    <span id="state-desc" style="font-weight: 700; font-size: 1.05rem; color: var(--primary);">تمرين التنفس (4-7-8)</span>
                    <h2 id="seconds-counter" style="margin: 2px 0; font-size: 1.8rem; color: var(--primary-light);">-</h2>
                    <p style="color: var(--text-color); font-size: 0.8rem; margin: 2px 0; opacity: 0.8;" id="tip-text">اضغط لبدء تمرين التهدئة والتركيز</p>
                </div>

                <div class="soundscape-control">
                    <label>🎵 أصوات مهدئة ومساعدة للاستماع:</label>
                    <select id="audio-select" onchange="changeAudio(this.value)">
                        <option value="none">🔇 صامت (بدون صوت)</option>
                        <option value="rain">🌧️ صوت المطر الهادئ</option>
                        <option value="ocean">🌊 أمواج المحيط</option>
                        <option value="river">🍃 خرير النهر والغابة</option>
                    </select>
                    <audio id="bg-audio" loop></audio>
                </div>

                <button id="start-btn" class="btn-breathing" onclick="toggleBreathing()" aria-label="بدء تمرين التنفس" role="button" tabindex="0">▶️ ابدأ التمرين</button>
            </div>

            <script>
                let breathingInterval = null;
                let state = 'stopped';
                let secondsRemaining = 0;
                const outerRing = document.getElementById('outer-ring');
                const innerRing = document.getElementById('inner-ring');
                const breathText = document.getElementById('breath-text');
                const stateDesc = document.getElementById('state-desc');
                const secondsCounter = document.getElementById('seconds-counter');
                const tipText = document.getElementById('tip-text');
                const startBtn = document.getElementById('start-btn');
                const bgAudio = document.getElementById('bg-audio');

                const audioSources = {{
                    rain: 'https://cdn.freesound.org/previews/530/530975_11793538-lq.mp3',
                    ocean: 'https://cdn.freesound.org/previews/768/768358_6652872-lq.mp3',
                    river: 'https://cdn.freesound.org/previews/674/674077_1661766-lq.mp3'
                }};

                function changeAudio(val) {{
                    if (val === 'none') {{
                        bgAudio.pause();
                        bgAudio.src = '';
                    }} else {{
                        bgAudio.src = audioSources[val];
                        bgAudio.play().catch(err => console.log('Audio autoplay blocked', err));
                    }}
                }}

                function toggleBreathing() {{
                    if (state === 'stopped') {{
                        startBreathing();
                    }} else {{
                        stopBreathing();
                    }}
                }}

                function startBreathing() {{
                    state = 'inhale';
                    secondsRemaining = 4;
                    startBtn.innerHTML = '⏹️ إيقاف التمرين';
                    runCycle();
                    breathingInterval = setInterval(updateTimer, 1000);
                }}

                function stopBreathing() {{
                    clearInterval(breathingInterval);
                    state = 'stopped';
                    outerRing.className = 'breathing-ring-outer';
                    innerRing.className = 'breathing-ring-inner';
                    breathText.innerHTML = 'ابدأ';
                    stateDesc.innerHTML = 'تمرين التنفس (4-7-8)';
                    secondsCounter.innerHTML = '-';
                    tipText.innerHTML = 'اضغط لبدء تمرين التهدئة والتركيز';
                    startBtn.innerHTML = '▶️ ابدأ التمرين';
                    bgAudio.pause();
                    document.getElementById('audio-select').value = 'none';
                }}

                function runCycle() {{
                    outerRing.className = 'breathing-ring-outer';
                    innerRing.className = 'breathing-ring-inner';
                    
                    if (state === 'inhale') {{
                        outerRing.classList.add('inhale');
                        innerRing.classList.add('inhale');
                        breathText.innerHTML = 'شهيق';
                        stateDesc.innerHTML = '💨 خذ شهيقاً عميقاً من الأنف...';
                        tipText.innerHTML = 'املأ رئتيك بالهواء واشعر بالهدوء يدخل جسدك';
                        secondsCounter.innerHTML = secondsRemaining;
                    }} else if (state === 'hold') {{
                        outerRing.classList.add('hold');
                        innerRing.classList.add('hold');
                        breathText.innerHTML = 'اكتم';
                        stateDesc.innerHTML = '🧘 اكتم النفس في صدرك...';
                        tipText.innerHTML = 'دع ذهنك يهدأ وركز على نبضات قلبك';
                        secondsCounter.innerHTML = secondsRemaining;
                    }} else if (state === 'exhale') {{
                        outerRing.classList.add('exhale');
                        innerRing.classList.add('exhale');
                        breathText.innerHTML = 'زفير';
                        stateDesc.innerHTML = '🌬️ اخرج زفيراً بطيئاً من الفم...';
                        tipText.innerHTML = 'دع كل التوتر والرغبة تخرج مع الزفير';
                        secondsCounter.innerHTML = secondsRemaining;
                    }}
                }}

                function updateTimer() {{
                    secondsRemaining--;
                    if (secondsRemaining <= 0) {{
                        if (state === 'inhale') {{
                            state = 'hold';
                            secondsRemaining = 7;
                        }} else if (state === 'hold') {{
                            state = 'exhale';
                            secondsRemaining = 8;
                        }} else if (state === 'exhale') {{
                            state = 'inhale';
                            secondsRemaining = 4;
                        }}
                        runCycle();
                    }} else {{
                        secondsCounter.innerHTML = secondsRemaining;
                    }}
                }}
            </script>
        </body>
        </html>
        """
        components.html(breathing_html, height=520)
        
    with col_contacts:
        st.markdown("#### 🆘 أرقام الطوارئ والدعم")
        if emergency_phone:
            st.markdown(f"""
            <div style='background: rgba(239, 68, 68, 0.08); border-right: 4px solid #EF4444; border-radius: 8px; padding: 12px; margin-bottom: 12px;'>
                <p style='margin: 0; font-weight: bold; color: #EF4444;'>📞 الاتصال المباشر بالأخصائي:</p>
                <h3 style='margin: 5px 0; color: #EF4444; text-align: center;'>{emergency_phone}</h3>
                <a href='tel:{emergency_phone}' style='display: block; text-align: center; background: #22C55E; color: white; padding: 8px; border-radius: 6px; text-decoration: none; font-weight: bold; font-size: 0.9rem;'>اتصل الآن</a>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.warning("⚠️ لم يتم تحديد رقم طوارئ خاص بك من الأخصائي.")
            
        st.markdown("""
        <div style='background: rgba(11, 83, 100, 0.05); border-right: 4px solid var(--primary); border-radius: 8px; padding: 12px;'>
            <p style='margin: 0; font-weight: bold; color: var(--primary);'>📌 خطة الملاذ الخماسية الفورية:</p>
            <ol style='margin: 5px 0 0 0; padding-right: 20px; color: var(--text-color); font-size: 0.85rem; line-height: 1.5;'>
                <li><b>توقف:</b> لا تتخذ أي إجراء لمدة 60 ثانية.</li>
                <li><b>تنفس:</b> قم بتشغيل تمرين التنفس التفاعلي لثلاث دورات.</li>
                <li><b>شتت نفسك:</b> اغسل وجهك بماء بارد أو تحرك من مكانك.</li>
                <li><b>تواصل:</b> اتصل بشخص موثوق أو تحدث مع الأخصائي.</li>
                <li><b>قيّم:</b> قيّم رغبتك الآن وسجلها في مفكرتك.</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
        
        # مقياس رغبة العميل
        st.markdown("---")
        st.markdown("##### 📊 مقياس شدة الرغبة الحالية:")
        urge_val = st.slider("مستوى شدة الرغبة (1-10):", 1, 10, 5, key="dialog_urge_val")
        if st.button("💾 حفظ الشدة ومتابعة التعافي", key="save_dialog_urge_btn", use_container_width=True):
            today_key = date.today().isoformat()
            log_record = {
                "type": "sos_urge_log",
                "p_id": st.session_state.uid,
                "p_name": st.session_state.u_name,
                "doc": p_rec.get("doctor", "غير محدد"),
                "urge_level": urge_val,
                "date": today_key,
                "time": datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            st.session_state.submissions = _db_append_list_item("submissions", log_record)
            log_audit("sos.urge_logged", {"patient_id": st.session_state.uid, "level": urge_val})
            st.success("✅ تم حفظ قراءتك بنجاح. استمر في المتابعة!")

@st.dialog("🎯 تفاصيل المرحلة", width="large")
def show_stage_dialog(selected_stage_id, p_rec, daily_submissions, current_stage_index, unlocked_stage_index, today_key):
    selected_stage = next((s for s in DAILY_GAME_STAGES if s["id"] == selected_stage_id), DAILY_GAME_STAGES[0])
    selected_stage_number = DAILY_GAME_STAGES.index(selected_stage) + 1
    selected_unlocked = selected_stage_number <= unlocked_stage_index
    selected_stage_info = daily_submissions.setdefault(selected_stage["id"], {"entries": {}})
    
    current_stage_id = f"stage_{current_stage_index:02d}"
    current_stage = next((s for s in DAILY_GAME_STAGES if s["id"] == current_stage_id), DAILY_GAME_STAGES[0])

    st.markdown("<div class='stage-floating-wrap'><div class='stage-floating-icon'>✦</div>", unsafe_allow_html=True)
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown(f"## 🎮 {selected_stage['title']}")
    st.caption(f"المرحلة {selected_stage_number:02} من {len(DAILY_GAME_STAGES)}")

    if not selected_unlocked:
        st.warning("⛔ هذه المرحلة مقفلة حالياً. اختر مرحلة مفتوحة من خريطة المراحل.")
    else:
        current_stage_week_key = f"الأسبوع {current_stage_index:02}"
        current_stage_questions = SESSIONS_DB.get(current_stage_week_key, {}).get("daily_questions", {})
        stage_week_key = f"الأسبوع {selected_stage_number:02}"
        stage_questions = SESSIONS_DB.get(stage_week_key, {}).get("daily_questions", {})
        
        daily_game_data = p_rec.setdefault("daily_game", {})
        current_day_index = daily_game_data.get("current_day_index", 0)
        day_number = current_day_index + 1
        visible_day = f"اليوم {day_number}"
        if visible_day not in current_stage_questions:
            visible_day = "اليوم 1"
        
        last_answer_time_str = daily_game_data.get("last_answer_time")
        can_answer = True
        time_remaining = 0
        has_answered_before = last_answer_time_str is not None
        
        if has_answered_before:
            last_answer_time = datetime.fromisoformat(last_answer_time_str)
            next_available_time = last_answer_time + timedelta(hours=24)
            now = datetime.now()
            if now < next_available_time:
                can_answer = False
                time_remaining = (next_available_time - now).total_seconds()
        
        custom_question = daily_game_data.get("current_question", "")
        if custom_question:
            day_question = custom_question
        else:
            assigned_stage_questions = p_rec.get("assigned_questions", {}).get(current_stage_week_key, {})
            day_question = assigned_stage_questions.get(visible_day, current_stage_questions.get(visible_day, "لا توجد مهمة محددة حالياً."))
        
        if not can_answer:
            hours_remaining = int(time_remaining // 3600)
            minutes_remaining = int((time_remaining % 3600) // 60)
            seconds_remaining = int(time_remaining % 60)
            
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, #ffc10722 0%, #ffc10711 100%); 
                        border: 2px solid #ffc107; border-radius: 15px; 
                        padding: 20px; text-align: center; margin: 15px 0;'>
                <div style='font-size: 48px; margin-bottom: 10px;'>⏳</div>
                <div style='color: #ffc107; font-weight: bold; font-size: 18px; margin-bottom: 5px;'>
                    🕐 انتظر المهلة الزمنية
                </div>
                <div style='color: #666; font-size: 16px;'>
                    يجب الانتظار 24 ساعة بين كل إجابة والتالية
                </div>
                <div style='color: #dc3545; font-weight: bold; font-size: 24px; margin-top: 15px;'>
                    {hours_remaining:02d}:{minutes_remaining:02d}:{seconds_remaining:02d}
                </div>
                <div style='color: #999; font-size: 12px; margin-top: 5px;'>
                    ساعة : دقيقة : ثانية
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"<div class='metric-card'><b>📅 {visible_day} - {current_stage_week_key} (المرحلة: {current_stage['title']})</b></div>", unsafe_allow_html=True)
            st.markdown(
                f"""<div class='card' style='opacity: 0.7;'>
                    <h4>🔒 السؤال القادم (متاح بعد المهلة):</h4>
                    <p>{_escape_html(day_question)}</p>
                </div>""",
                unsafe_allow_html=True
            )
            st.info("⏳ يمكنك الاطلاع على السؤال القادم لكن الإجابة متاحة فقط بعد انتهاء المهلة الزمنية")
        else:
            st.markdown(f"<div class='metric-card'><b>📅 {visible_day} - {current_stage_week_key} (المرحلة: {current_stage['title']})</b></div>", unsafe_allow_html=True)
            st.markdown(
                f"<div class='card'><h4>❓ مهمة اليوم المعروضة لك:</h4><p>{_escape_html(day_question)}</p></div>",
                unsafe_allow_html=True
            )
            stage_answer = st.text_area(
                "✍️ اكتب إجابتك هنا لإرسالها إلى المختص",
                height=220,
                key=f"stage_answer_{current_stage['id']}_{visible_day}_{today_key}",
                placeholder="اكتب إجابتك بصراحة..."
            )

            if st.button("📨 إرسال الإجابة للمختص", key=f"send_stage_answer_{current_stage['id']}", use_container_width=True):
                if not stage_answer.strip():
                    st.warning("❌ يرجى كتابة الإجابة قبل الإرسال.")
                else:
                    p_doctor = p_rec.get("doctor", "غير محدد")
                    submission_record = {
                        "type": "game_stage_answer",
                        "p_id": st.session_state.uid,
                        "p_name": st.session_state.u_name,
                        "doc": p_doctor,
                        "week": current_stage_week_key,
                        "day": visible_day,
                        "stage_id": current_stage["id"],
                        "stage_title": current_stage["title"],
                        "question": day_question,
                        "text": stage_answer,
                        "date": today_key,
                        "time": datetime.now().strftime("%Y-%m-%d %H:%M")
                    }
                    st.session_state.submissions = _db_append_list_item("submissions", submission_record)
                    selected_stage_info["entries"][today_key] = f"تم إرسال إجابة {visible_day}"
                    
                    now = datetime.now()
                    daily_game_data["last_answer_time"] = now.isoformat()
                    
                    day_keys = list(current_stage_questions.keys())
                    current_day_idx = day_keys.index(visible_day) if visible_day in day_keys else 0
                    next_day = None
                    if current_day_idx < len(day_keys) - 1:
                        next_day = day_keys[current_day_idx + 1]
                        if "assigned_visible_day" not in p_rec:
                            p_rec["assigned_visible_day"] = {}
                        p_rec["assigned_visible_day"][current_stage_week_key] = next_day
                        daily_game_data["current_day_index"] = current_day_idx + 1
                        daily_game_data["current_question"] = current_stage_questions.get(next_day, "")
                        daily_game_data["next_day_unlocked"] = True
                        st.info(f"📝 تم الانتقال للسؤال التالي: {next_day}")
                    
                    st.session_state.patients[st.session_state.uid] = p_rec
                    st.session_state.patients[st.session_state.uid]["daily_game"] = daily_game_data
                    _db_set_dict_entry("patients", st.session_state.uid, st.session_state.patients[st.session_state.uid])
                    log_audit(
                        "daily_game.answer_submitted",
                        {"patient_id": st.session_state.uid, "week": current_stage_week_key, "day": visible_day, "stage_id": current_stage["id"]}
                    )
                    if next_day:
                        success_msg = f"✅ تم إرسال إجابتك! انتقلنا تلقائياً إلى {next_day} (متاح للإجابة بعد 24 ساعة)."
                    else:
                        success_msg = "✅ تم إرسال إجابتك للمختص بنجاح! أكملت جميع أسئلة هذه المرحلة."
                    st.success(success_msg)
                    st.rerun()
    st.markdown("</div></div>", unsafe_allow_html=True)

def render_empty_state(title, description, icon="🔍", action_text="", action_callback=None):
    """Render a modern empty state component"""
    action_html = ""
    if action_text and action_callback:
        action_html = f"<button class='btn-primary' onclick='{action_callback}'>{action_text}</button>"
    
    st.markdown(f"""
    <div style='text-align: center; padding: 60px 20px; color: var(--neutral-500);'>
        <div style='font-size: 4rem; margin-bottom: 16px; opacity: 0.5;'>{icon}</div>
        <h3 style='color: var(--neutral-600); margin-bottom: 12px;'>{title}</h3>
        <p style='margin-bottom: 24px; font-size: 1.1rem;'>{description}</p>
        {action_html}
    </div>
    """, unsafe_allow_html=True)

# Legacy functions for backward compatibility
def render_card_pro(title, content, icon="📋"):
    """Legacy function - use render_modern_card instead"""
    render_modern_card(title, content, icon)

def render_stats_grid(stats_dict):
    """Legacy function - use render_modern_stats instead"""
    # Convert old format to new format
    new_stats = {}
    for label, value in stats_dict.items():
        new_stats[label] = {"value": value, "icon": "📊"}
    render_modern_stats(new_stats)

def render_header_gradient(title, subtitle=""):
    """Legacy function - use render_hero_section instead"""
    render_hero_section(title, subtitle)

def render_progress_bar(progress, label=""):
    """Render animated progress bar (0-100)"""
    if label:
        st.markdown(f"<p style='margin-bottom: 8px; font-weight: 600; color: var(--neutral-700);'>{label}</p>", unsafe_allow_html=True)
    st.markdown(f"""
    <div class='progress-bar' style='height: 8px; background: var(--neutral-200); border-radius: 999px; overflow: hidden;'>
        <div style='width: {progress}%; height: 100%; background: var(--gradient-primary); border-radius: 999px; transition: width 0.5s ease;'></div>
    </div>
    """, unsafe_allow_html=True)

# =================================================================
# 3. محرك حفظ البيانات (Persistent Data Storage)
# =================================================================
DATA_FILE = "clinic_data.json"
DB_FILE = "clinic_data.db"
BACKUP_DIR = "backups"
MAX_AUDIT_LOGS = 3000

def _escape_html(value):
    return html.escape(str(value if value is not None else ""), quote=True)

def _db_connect():
    conn = sqlite3.connect(DB_FILE, timeout=30, isolation_level=None, check_same_thread=False)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    conn.execute("PRAGMA foreign_keys=ON;")
    return conn

def _db_init():
    conn = _db_connect()
    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS kv (
                k TEXT PRIMARY KEY,
                v TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS meta (
                k TEXT PRIMARY KEY,
                v TEXT NOT NULL
            )
        """)
    finally:
        conn.close()

@st.cache_data(ttl=60, show_spinner=False)
def _db_get_json_cached(key, default):
    """Cached version of _db_get_json for frequently accessed data"""
    conn = _db_connect()
    try:
        row = conn.execute("SELECT v FROM kv WHERE k = ?", (key,)).fetchone()
        if not row:
            return default
        try:
            return json.loads(row[0])
        except Exception:
            return default
    finally:
        conn.close()

def _db_get_json(key, default):
    """Non-cached version for real-time data"""
    conn = _db_connect()
    try:
        row = conn.execute("SELECT v FROM kv WHERE k = ?", (key,)).fetchone()
        if not row:
            return default
        try:
            return json.loads(row[0])
        except Exception:
            return default
    finally:
        conn.close()

def _db_set_json(key, value):
    payload = json.dumps(value, ensure_ascii=False)
    conn = _db_connect()
    try:
        conn.execute("BEGIN IMMEDIATE;")
        conn.execute("INSERT INTO kv (k, v) VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v=excluded.v", (key, payload))
        conn.execute("COMMIT;")
    except Exception:
        try:
            conn.execute("ROLLBACK;")
        except Exception:
            pass
        raise
    finally:
        conn.close()

def _db_append_list_item(key, item, max_items=None):
    """
    Append an item to a JSON list stored in kv[key] atomically.
    Prevents lost updates when multiple users append concurrently.
    """
    _db_init()
    conn = _db_connect()
    try:
        conn.execute("BEGIN IMMEDIATE;")
        row = conn.execute("SELECT v FROM kv WHERE k = ?", (key,)).fetchone()
        if row and row[0]:
            try:
                current = json.loads(row[0])
            except Exception:
                current = []
        else:
            current = []
        if not isinstance(current, list):
            current = []
        current.append(item)
        if max_items and len(current) > int(max_items):
            current = current[-int(max_items):]
        payload = json.dumps(current, ensure_ascii=False)
        conn.execute(
            "INSERT INTO kv (k, v) VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v=excluded.v",
            (key, payload),
        )
        conn.execute("COMMIT;")
        return current
    except Exception:
        try:
            conn.execute("ROLLBACK;")
        except Exception:
            pass
        raise
    finally:
        conn.close()

def _db_set_dict_entry(key, entry_key, entry_value):
    """
    Set dict[entry_key] inside JSON object stored in kv[key] atomically.
    """
    _db_init()
    conn = _db_connect()
    try:
        conn.execute("BEGIN IMMEDIATE;")
        row = conn.execute("SELECT v FROM kv WHERE k = ?", (key,)).fetchone()
        if row and row[0]:
            try:
                current = json.loads(row[0])
            except Exception:
                current = {}
        else:
            current = {}
        if not isinstance(current, dict):
            current = {}
        current[str(entry_key)] = entry_value
        payload = json.dumps(current, ensure_ascii=False)
        conn.execute(
            "INSERT INTO kv (k, v) VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v=excluded.v",
            (key, payload),
        )
        conn.execute("COMMIT;")
        return current
    except Exception:
        try:
            conn.execute("ROLLBACK;")
        except Exception:
            pass
        raise
    finally:
        conn.close()

def _db_delete_dict_entry(key, entry_key):
    """
    Delete dict[entry_key] inside JSON object stored in kv[key] atomically.
    """
    _db_init()
    conn = _db_connect()
    try:
        conn.execute("BEGIN IMMEDIATE;")
        row = conn.execute("SELECT v FROM kv WHERE k = ?", (key,)).fetchone()
        if row and row[0]:
            try:
                current = json.loads(row[0])
            except Exception:
                current = {}
        else:
            current = {}
        if not isinstance(current, dict):
            current = {}
        current.pop(str(entry_key), None)
        payload = json.dumps(current, ensure_ascii=False)
        conn.execute(
            "INSERT INTO kv (k, v) VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v=excluded.v",
            (key, payload),
        )
        conn.execute("COMMIT;")
        return current
    except Exception:
        try:
            conn.execute("ROLLBACK;")
        except Exception:
            pass
        raise
    finally:
        conn.close()

def _meta_get(key, default=None):
    conn = _db_connect()
    try:
        row = conn.execute("SELECT v FROM meta WHERE k = ?", (key,)).fetchone()
        return row[0] if row else default
    finally:
        conn.close()

def _meta_set(key, value):
    conn = _db_connect()
    try:
        conn.execute("BEGIN IMMEDIATE;")
        conn.execute("INSERT INTO meta (k, v) VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v=excluded.v", (key, str(value)))
        conn.execute("COMMIT;")
    except Exception:
        try:
            conn.execute("ROLLBACK;")
        except Exception:
            pass
        raise
    finally:
        conn.close()

def _hash_password(raw_password, salt=None):
    if not isinstance(raw_password, str):
        raw_password = str(raw_password or "")
    salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        raw_password.encode("utf-8"),
        salt.encode("utf-8"),
        120000
    ).hex()
    return f"pbkdf2_sha256${salt}${digest}"

def _verify_password(raw_password, stored_password):
    if not isinstance(stored_password, str) or not stored_password.startswith("pbkdf2_sha256$"):
        return str(raw_password or "") == str(stored_password or "")
    parts = stored_password.split("$", 2)
    if len(parts) != 3:
        return False
    _, salt, stored_digest = parts
    computed = _hash_password(raw_password, salt=salt).split("$", 2)[2]
    return secrets.compare_digest(stored_digest, computed)

def _set_user_password(user_record, raw_password):
    user_record["pw"] = _hash_password(raw_password)

def _ensure_backup_dir():
    os.makedirs(BACKUP_DIR, exist_ok=True)

def _backup_current_data_file():
    if os.path.exists(DB_FILE):
        _ensure_backup_dir()
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = os.path.join(BACKUP_DIR, f"clinic_data_{ts}.db")
        conn = _db_connect()
        try:
            dest = sqlite3.connect(backup_path)
            try:
                conn.backup(dest)
            finally:
                dest.close()
        finally:
            conn.close()
        return
    if not os.path.exists(DATA_FILE):
        return
    _ensure_backup_dir()
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = os.path.join(BACKUP_DIR, f"clinic_data_{ts}.json")
    shutil.copy2(DATA_FILE, backup_path)

def clean_user_code(raw_code):
    code = (raw_code or "").strip().lower()
    return re.sub(r"[^a-z0-9_\\-]", "", code)

def clean_display_name(raw_name):
    return re.sub(r"\\s+", " ", (raw_name or "").strip())

def is_valid_money_value(value):
    return isinstance(value, (int, float)) and value >= 0

def _audit_actor():
    return {
        "uid": st.session_state.get("uid", "system"),
        "name": st.session_state.get("u_name", "system"),
        "role": st.session_state.get("u_role", "system"),
    }

def log_audit(action, details=None):
    record = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "action": action,
        "actor": _audit_actor(),
        "details": details or {}
    }
    # Atomic append to avoid lost updates across users.
    logs = _db_append_list_item("audit_logs", record, max_items=MAX_AUDIT_LOGS)
    st.session_state.audit_logs = logs

def save_data():
    data = {
        "patients": st.session_state.patients,
        "appointments": st.session_state.appointments,
        "submissions": st.session_state.submissions,
        "users": st.session_state.users,
        "metric_results": st.session_state.metric_results,
        "audit_logs": st.session_state.audit_logs,
        "community_posts": st.session_state.get("community_posts", []),
        "private_messages": st.session_state.get("private_messages", [])
    }
    _backup_current_data_file()
    _db_init()
    _db_set_json("patients", data["patients"])
    _db_set_json("appointments", data["appointments"])
    _db_set_json("submissions", data["submissions"])
    _db_set_json("users", data["users"])
    _db_set_json("metric_results", data["metric_results"])
    _db_set_json("audit_logs", data["audit_logs"])
    _db_set_json("community_posts", data["community_posts"])
    _db_set_json("private_messages", data["private_messages"])
    _meta_set("last_saved_at", datetime.now().isoformat(timespec="seconds"))

def load_data():
    _db_init()

    # Migration path: if old JSON exists but DB is empty, import once.
    if os.path.exists(DATA_FILE) and _meta_get("json_imported") != "1":
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            _db_set_json("patients", data.get("patients", {}))
            _db_set_json("appointments", data.get("appointments", []))
            _db_set_json("submissions", data.get("submissions", []))
            _db_set_json("users", data.get("users", {}))
            _db_set_json("metric_results", data.get("metric_results", []))
            _db_set_json("audit_logs", data.get("audit_logs", []))
            _meta_set("json_imported", "1")
        except Exception as e:
            print(f"Error importing data: {e}")
        else:
            initial_admin_pw = secrets.token_urlsafe(16)
            st.session_state.users = {
                "admin": {"pw": "", "role": "admin", "name": "المدير", "active": True, "language": "العربية"}
            }
            _set_user_password(st.session_state.users["admin"], initial_admin_pw)
            _db_set_json("users", st.session_state.users)
            _meta_set("initial_admin_pw", initial_admin_pw)
            _meta_set("initial_admin_pw_shown", "0")

    # Load all data from DB into session state
    st.session_state.patients = _db_get_json("patients", {})
    st.session_state.appointments = _db_get_json("appointments", [])
    st.session_state.submissions = _db_get_json("submissions", [])
    st.session_state.users = _db_get_json("users", {})
    st.session_state.metric_results = _db_get_json("metric_results", [])
    st.session_state.audit_logs = _db_get_json("audit_logs", [])
    st.session_state.community_posts = _db_get_json("community_posts", [])
    st.session_state.private_messages = _db_get_json("private_messages", [])

def migrate_patient_records():
    """
    تصحيح السجلات القديمة إلى البنية الحالية بشكل آمن.
    يرجع True إذا حصل أي تعديل يحتاج حفظ.
    """
    changed = False
    default_session = list(SESSIONS_DB.keys())[0]
    valid_sessions = set(SESSIONS_DB.keys())

    for pid, pdata in st.session_state.patients.items():
        if not isinstance(pdata, dict):
            st.session_state.patients[pid] = {
                "name": str(pdata),
                "active": True,
                "paid": 0,
                "session": default_session,
                "doctor": st.session_state.get("u_name", "غير محدد")
            }
            changed = True
            continue

        if "paid" not in pdata:
            pdata["paid"] = pdata.get("balance", 0)
            changed = True

        if "active" not in pdata:
            pdata["active"] = True
            changed = True

        if "doctor" not in pdata:
            pdata["doctor"] = "غير محدد"
            changed = True

        if "assigned_questions" not in pdata or not isinstance(pdata.get("assigned_questions"), dict):
            pdata["assigned_questions"] = {}
            changed = True
        
        # تحديث الأسئلة المحفوظة مع المحتوى الجديد
        current_session = pdata.get("session", default_session)
        if current_session in SESSIONS_DB:
            if current_session not in pdata["assigned_questions"]:
                pdata["assigned_questions"][current_session] = {}
            
            # تحديث الأسئلة اليومية مع المحتوى الجديد
            session_questions = SESSIONS_DB[current_session]["daily_questions"]
            for day_key, question in session_questions.items():
                if day_key not in pdata["assigned_questions"][current_session]:
                    pdata["assigned_questions"][current_session][day_key] = question
                    changed = True
                else:
                    # تحديث السؤال إذا كان مختلفاً عن المحتوى الجديد
                    if pdata["assigned_questions"][current_session][day_key] != question:
                        pdata["assigned_questions"][current_session][day_key] = question
                        changed = True
        if "assigned_visible_day" not in pdata or not isinstance(pdata.get("assigned_visible_day"), dict):
            pdata["assigned_visible_day"] = {}
            changed = True

        if "daily_game" not in pdata or not isinstance(pdata.get("daily_game"), dict):
            pdata["daily_game"] = {}
            changed = True

        stage_state = pdata["daily_game"].get("stage_state", {})
        if "unlocked_stage_index" not in pdata["daily_game"]:
            # ترحيل من نظام النجوم القديم: نفتح المرحلة التالية بعد آخر مرحلة مكتملة متسلسلة.
            sequential_completed = 0
            for idx, stage in enumerate(DAILY_GAME_STAGES, start=1):
                sid = stage["id"]
                if stage_state.get(sid, {}).get("completed", False):
                    sequential_completed = idx
                else:
                    break
            pdata["daily_game"]["unlocked_stage_index"] = min(max(1, sequential_completed + 1), len(DAILY_GAME_STAGES))
            changed = True

        if "daily_submissions" not in pdata["daily_game"] or not isinstance(pdata["daily_game"].get("daily_submissions"), dict):
            pdata["daily_game"]["daily_submissions"] = {}
            changed = True

        if "reported_daily_entries" not in pdata["daily_game"] or not isinstance(pdata["daily_game"].get("reported_daily_entries"), list):
            pdata["daily_game"]["reported_daily_entries"] = []
            changed = True

        if "weekly_review_dates" not in pdata["daily_game"] or not isinstance(pdata["daily_game"].get("weekly_review_dates"), dict):
            pdata["daily_game"]["weekly_review_dates"] = {}
            changed = True

        # تنظيف آثار النظام القديم إن وجدت
        if "reported_completed_stages" in pdata["daily_game"]:
            pdata["daily_game"].pop("reported_completed_stages", None)
            changed = True
        if "stage_state" in pdata["daily_game"]:
            pdata["daily_game"].pop("stage_state", None)
            changed = True

        session_value = pdata.get("session")
        if session_value is None and "current_session" in pdata:
            old_number = pdata.get("current_session", 1)
            if isinstance(old_number, int) and 1 <= old_number <= 30:
                pdata["session"] = f"الأسبوع {old_number:02}"
            else:
                pdata["session"] = default_session
            changed = True
        elif session_value not in valid_sessions:
            if isinstance(session_value, str) and session_value.startswith("الجلسة "):
                suffix = session_value.replace("الجلسة ", "").strip()
                if suffix.isdigit():
                    mapped_value = f"الأسبوع {int(suffix):02}"
                    if mapped_value in valid_sessions:
                        pdata["session"] = mapped_value
                        changed = True
                        continue
            pdata["session"] = default_session
            changed = True

    return changed

def migrate_user_records():
    """
    توحيد بنية المستخدمين (لغة/تفعيل/حالة الدفع) للنسخ القديمة.
    """
    changed = False
    for uid, udata in st.session_state.users.items():
        if "language" not in udata:
            udata["language"] = "العربية"
            changed = True
        if "theme" not in udata:
            udata["theme"] = "ocean_light"
            changed = True
        if "active" not in udata:
            udata["active"] = True
            changed = True
        if udata.get("role") == "specialist" and "paid" not in udata:
            udata["paid"] = False
            changed = True
        if udata.get("role") == "admin":
            udata["active"] = True
    return changed


def migrate_password_records():
    """
    ترحيل كلمات المرور القديمة (plain text) إلى صيغة hash آمنة.
    """
    changed = False
    for udata in st.session_state.users.values():
        current_pw = udata.get("pw", "")
        if not isinstance(current_pw, str) or not current_pw.startswith("pbkdf2_sha256$"):
            _set_user_password(udata, current_pw)
            changed = True
    return changed

def specialist_ref_matches(ref_value, specialist_uid):
    if ref_value == specialist_uid:
        return True
    specialist_name = st.session_state.users.get(specialist_uid, {}).get("name")
    return bool(specialist_name) and ref_value == specialist_name

def specialist_display(ref_value):
    if ref_value in st.session_state.users:
        return st.session_state.users[ref_value].get("name", ref_value)
    return ref_value

def migrate_specialist_references():
    """
    ترحيل مراجع الأخصائي من الاسم إلى uid حيثما أمكن.
    """
    changed = False
    specialist_name_to_uid = {
        udata.get("name"): uid
        for uid, udata in st.session_state.users.items()
        if udata.get("role") == "specialist" and udata.get("name")
    }

    for pdata in st.session_state.patients.values():
        doctor_ref = pdata.get("doctor")
        if doctor_ref in specialist_name_to_uid:
            pdata["doctor"] = specialist_name_to_uid[doctor_ref]
            changed = True

    for app in st.session_state.appointments:
        doctor_ref = app.get("doc")
        if doctor_ref in specialist_name_to_uid:
            app["doc"] = specialist_name_to_uid[doctor_ref]
            changed = True

    for sub in st.session_state.submissions:
        doctor_ref = sub.get("doc")
        if doctor_ref in specialist_name_to_uid:
            sub["doc"] = specialist_name_to_uid[doctor_ref]
            changed = True

    for result in st.session_state.metric_results:
        doctor_ref = result.get("doctor")
        if doctor_ref in specialist_name_to_uid:
            result["doctor"] = specialist_name_to_uid[doctor_ref]
            changed = True

    return changed

# تهيئة الجلسة الأصلية بعد تحميل كافة الدوال وقبل تفعيل واجهة تسجيل الدخول
if "initialized" not in st.session_state:
    load_data()
    patient_changed = migrate_patient_records()
    user_changed = migrate_user_records()
    refs_changed = migrate_specialist_references()
    pw_changed = migrate_password_records()
    if patient_changed or user_changed or refs_changed or pw_changed:
        save_data()
    st.session_state.initialized = True
    st.session_state.is_auth = False



# =================================================================
# 4. نظام الدخول المتطور (Security Layer)
# =================================================================
def login_ui():
    # Reset padding and margins at top level
    st.markdown("""
    <style>
    .main > div:first-child { padding-top: 0 !important; padding-bottom: 0 !important; }
    .block-container { padding: 0 !important; margin: 0 !important; max-width: 100% !important; }
    [data-testid="stAppViewContainer"] { padding: 0 !important; }
    [data-testid="stHeader"] { display: none !important; }
    .stForm [data-testid="stTextInput"] small { display: none !important; }
    </style>
    """, unsafe_allow_html=True)
    
    # Main layout with centered content - made narrower for a more compact card
    col_left, col_center, col_right = st.columns([1, 1.2, 1])
    
    with col_center:
        # Enhanced Logo and Header
        st.markdown("""
        <div style="
            text-align: center;
            padding: 30px 0 20px 0;
            background: linear-gradient(135deg, rgba(11, 83, 100, 0.05) 0%, rgba(20, 122, 143, 0.05) 100%);
            border-radius: 16px;
            margin-bottom: 20px;
        ">
            <div style="
                font-size: 4rem;
                margin-bottom: 12px;
                animation: bounce 2s infinite;
            ">🌿</div>
            <h1 style="
                color: #0B5364;
                margin: 0 0 8px 0;
                font-size: 2.2rem;
                font-weight: 900;
                letter-spacing: -1px;
            ">عيادة الملاذ الآمن</h1>
            <p style="
                color: #147A8F;
                margin: 0;
                font-size: 1rem;
                font-weight: 600;
            ">نظام إدارة العلاج النفسي والتعافي</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Initial password warning
        initial_pw = _meta_get("initial_admin_pw")
        if initial_pw and _meta_get("initial_admin_pw_shown", "0") != "1":
            st.markdown("""
            <div style="
                background: linear-gradient(90deg, rgba(245, 158, 11, 0.05), white);
                border-right: 4px solid #F59E0B;
                border-radius: 10px;
                padding: 16px 20px;
                margin-bottom: 20px;
                box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
            ">
                <p style="margin: 0; font-weight: 600; color: #F59E0B;">⚠️ كلمة المرور الأولية للمدير تم إنشاؤها</p>
                <p style="margin: 8px 0 0 0; font-size: 0.9rem; color: #666;">انسخها الآن وغيّرها من الإعدادات</p>
            </div>
            """, unsafe_allow_html=True)
            st.code(initial_pw, language="text")
            _meta_set("initial_admin_pw_shown", "1")
        
        # Apply glassmorphism to the form itself
        st.markdown("""
        <style>
            [data-testid="stForm"], .stForm {
                background: rgba(255, 255, 255, 0.85) !important;
                backdrop-filter: blur(20px) !important;
                -webkit-backdrop-filter: blur(20px) !important;
                border-radius: 24px !important;
                padding: 24px !important;
                box-shadow: 0 20px 40px rgba(11, 83, 100, 0.15) !important;
                border: 1px solid rgba(255, 255, 255, 0.9) !important;
                margin-top: 20px !important;
            }
        </style>
        """, unsafe_allow_html=True)
        
        with st.form("login_form", clear_on_submit=False):
            st.markdown("""
            <div style="
                background: linear-gradient(135deg, rgba(11, 83, 100, 0.08) 0%, rgba(20, 122, 143, 0.05) 100%);
                border-radius: 10px;
                padding: 16px;
                margin-bottom: 24px;
                border-left: 4px solid #0B5364;
            ">
                <h4 style="color: #0B5364; margin: 0 0 6px 0; font-size: 1.1rem; font-weight: 700;">👋 مرحباً بك</h4>
                <p style="color: #147A8F; margin: 0; font-size: 0.95rem;">سجّل دخولك للمتابعة في رحلة التعافي</p>
            </div>
            """, unsafe_allow_html=True)
            # User ID
            st.markdown("<div style='margin-bottom: 8px;'><p style='margin: 0 0 4px 0; font-weight: 700; color: #0B5364; font-size: 0.95rem;'>🆔 كود المستخدم</p></div>", unsafe_allow_html=True)
            u_id = st.text_input("", placeholder="أدخل كود المستخدم", label_visibility="collapsed", key="login_user")
            
            # Password
            st.markdown("<div style='margin: 16px 0 8px 0;'><p style='margin: 0 0 4px 0; font-weight: 700; color: #0B5364; font-size: 0.95rem;'>🔒 كلمة المرور</p></div>", unsafe_allow_html=True)
            u_pw = st.text_input("", type="password", placeholder="أدخل كلمة المرور", label_visibility="collapsed", key="login_pass")
            
            # Submit Button
            st.markdown("<div style='margin-top: 20px;'></div>", unsafe_allow_html=True)
            login_submitted = st.form_submit_button("🔐 تسجيل الدخول", use_container_width=True, type="primary")
            
            if login_submitted:
                if not u_id or not u_pw:
                    st.error("❌ يرجى ملء جميع الحقول")
                elif u_id in st.session_state.users:
                    user = st.session_state.users[u_id]
                    if _verify_password(u_pw, user.get("pw", "")):
                        if user["role"] == "specialist" and not user.get("active", True):
                            st.error("⚠️ حسابك غير مفعّل. يرجى التواصل مع الإدارة.")
                            return
                        if user["role"] == "patient":
                            prof = st.session_state.patients.get(u_id)
                            if prof and not prof.get("active", False):
                                st.error("⚠️ حسابك غير مفعّل. يرجى التواصل مع الأخصائي.")
                                return
                        
                        st.session_state.is_auth = True
                        st.session_state.uid = u_id
                        st.session_state.u_role = user["role"]
                        st.session_state.u_name = user["name"]
                        st.success("✅ تم تسجيل الدخول بنجاح! مرحباً بك 💚")
                        st.balloons()
                        st.rerun()
                    else: 
                        st.error("❌ كلمة المرور غير صحيحة")
                else: 
                    st.error("❌ كود المستخدم غير موجود")
        
            # Footer inside card
            st.markdown("""
            <div style="
                text-align: center;
                margin-top: 20px;
                padding-top: 16px;
                border-top: 1px solid rgba(208, 236, 244, 0.6);
            ">
                <div style="
                    display: flex;
                    justify-content: center;
                    gap: 20px;
                    font-size: 0.85rem;
                    color: #999;
                    margin-bottom: 12px;
                ">
                    <span>🔒 أمان عالي</span>
                    <span>📱 متجاوب</span>
                    <span>🧠 علاج فعال</span>
                </div>
                <p style="
                    font-size: 0.8rem;
                    color: #ccc;
                    margin: 0;
                ">© 2025 عيادة الملاذ الآمن • جميع الحقوق محفوظة</p>
            </div>
            """, unsafe_allow_html=True)

if not st.session_state.get("is_auth", False):
    login_ui()
    st.stop()

# =================================================================
# 5. الهيكل الجانبي (Professional Navigation)
# =================================================================
role = st.session_state.get("u_role", "patient")
ui_language = st.session_state.users.get(st.session_state.get("uid", ""), {}).get("language", "العربية")
st.session_state["runtime_ui_lang"] = ui_language
# تم تعطيل وظيفة الترجمة الديناميكية لتجنب الخلط في النصوص
# enable_runtime_translation()

# شريط جانبي احترافي
with st.sidebar:
    st.markdown("""
    <style>
    [data-testid="stSidebar"] {
        padding: 20px 0 !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header section

    
    # عرض دور واسم المستخدم بشكل بسيط وأنيق (Native Streamlit)
    role_emoji = {"admin": "👨‍💼", "specialist": "👨‍⚕️", "patient": "👤"}
    role_label = {"admin": "مدير النظام", "specialist": "أخصائي", "patient": "عميل"}
    
    st.markdown(f"""
        <div style='text-align: right; padding: 0 10px 10px 10px;'>
            <h3 style='color: white; margin: 0; font-size: 1.2rem; font-weight: 700;'>
                {role_emoji.get(role, '👤')} {st.session_state.get('u_name', 'مستخدم')}
            </h3>
            <p style='color: rgba(255,255,255,0.7); margin: 0; font-size: 0.9rem; font-weight: 500; padding-right: 35px;'>
                {role_label.get(role, role)}
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")

menu = ""
if role == "admin":
    menu_options = ["dashboard", "admin_specialists", "admin_stats", "account_settings"]
    menu = st.sidebar.radio(
        "📋 إدارة النظام",
        menu_options,
        format_func=lambda k: tr(f"menu_{k}", ui_language) if k != "dashboard" else "🏠 لوحة التحكم",
        key="admin_menu"
    )
elif role == "specialist":
    unread_game_results = [
        s for s in st.session_state.submissions
        if s.get("type") == "game_stage_answer"
        and specialist_ref_matches(s.get("doc"), st.session_state.uid)
    ]
    inbox_count = len(unread_game_results)
    menu_options = ["dashboard", "specialist_patients", "specialist_appointments", "specialist_metrics", "specialist_inbox", "account_settings"]
    menu = st.sidebar.radio(
        "🏥 المساحة السريرية",
        menu_options,
        format_func=lambda k: (
            f"{tr(f'menu_{k}', ui_language)} 🔔 {inbox_count}"
            if k == "specialist_inbox" and inbox_count > 0
            else tr(f"menu_{k}", ui_language) if k != "dashboard" else "🏠 لوحة التحكم"
        ),
        key="spec_menu"
    )
elif role == "patient":
    menu_options = ["dashboard", "patient_daily_tasks", "patient_mood_log", "patient_my_appointments", "patient_metrics", "support_circle", "account_settings"]
    menu = st.sidebar.radio(
        "🎯 بوابة التعافي",
        menu_options,
        format_func=lambda k: tr(f"menu_{k}", ui_language) if k != "dashboard" else "🏠 لوحة التحكم",
        key="patient_menu"
    )
    
    # زر الطوارئ SOS للعميل - يظهر دائماً في البار الجانبي
    st.sidebar.markdown("---")
    p_rec_sidebar = st.session_state.patients.get(st.session_state.uid, {})
    emergency_phone_sidebar = p_rec_sidebar.get("emergency_contact", "")
    
    if st.sidebar.button("🆘 SOS طوارئ", use_container_width=True, type="primary", key="sidebar_sos_btn"):
        show_sos_dialog(p_rec_sidebar)


st.sidebar.markdown("---")
if st.sidebar.button("🚪 تسجيل الخروج", use_container_width=True, key="logout_btn"):
    st.session_state.is_auth = False
    st.success("✅ تم تسجيل الخروج بنجاح")
    st.rerun()

# =================================================================
# 6. لوحة التحكم والنظرة العامة (Dashboard)
# =================================================================
def render_dashboard():
    """عرض لوحة تحكم احترافية حسب دور المستخدم"""
    
    # عنوان لوحة التحكم
    st.markdown("""
    <div style='background: linear-gradient(135deg, #5C7A6B 0%, #88A693 100%); 
                color: white; padding: 25px; border-radius: 15px; margin-bottom: 25px; 
                text-align: center; box-shadow: 0 4px 15px rgba(92, 122, 107, 0.3);'>
        <h1 style='margin: 0; color: white; font-size: 2rem;'>🎯 مرحباً بك في عيادة الملاذ الآمن</h1>
        <p style='margin: 10px 0 0 0; opacity: 0.9; font-size: 1.1rem;'>
            نظام متكامل لإدارة العلاج النفسي ودعم رحلة التعافي
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    if role == "admin":
        total_specialists = len([u for u in st.session_state.users.values() if u.get("role") == "specialist"])

        st.markdown("""
        <div style='background: #f8f9fa; padding: 20px; border-radius: 10px; border-right: 4px solid #C97B5C; margin-bottom: 20px;'>
            <h4 style='color: #C97B5C; margin-top: 0;'>👨‍⚕️ فريق العمل</h4>
            <p>إدارة حسابات الأخصائيين وتفعيلهم</p>
        </div>
        """, unsafe_allow_html=True)
        st.metric("👨‍⚕️ إجمالي الأخصائيين المسجلين", total_specialists)

    elif role == "specialist":
        my_patients = [pid for pid, pdata in st.session_state.patients.items() 
                      if specialist_ref_matches(pdata.get("doctor"), st.session_state.uid)]
        my_appointments = [a for a in st.session_state.appointments 
                          if specialist_ref_matches(a.get("doc"), st.session_state.uid)]
        my_submissions = [s for s in st.session_state.submissions 
                         if specialist_ref_matches(s.get("doc"), st.session_state.uid) 
                         and s.get("type") in ["daily_homework", "game_stage_answer"]]
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("👥 عملائي", len(my_patients))
        with col2:
            today_apps = len([a for a in my_appointments if a.get("date") == str(date.today())])
            st.metric("📅 مواعيد اليوم", today_apps)
        with col3:
            st.metric("📝 الواجبات", len(my_submissions))
        with col4:
            pending_metrics = len([m for m in st.session_state.metric_results 
                                 if specialist_ref_matches(m.get("doctor"), st.session_state.uid)
                                 and m.get("submitted_by") == "patient"])
            st.metric("📊 مقاييس جديدة", pending_metrics)
        
        st.markdown("---")
        
        if my_patients:
            st.markdown("### 👥 نظرة سريعة على عملائي")
            cols = st.columns(min(len(my_patients), 4))
            for idx, pid in enumerate(my_patients[:4]):
                pdata = st.session_state.patients[pid]
                progress = pdata.get("daily_game", {}).get("unlocked_stage_index", 1)
                total_stages = len(DAILY_GAME_STAGES)
                progress_pct = (progress / total_stages) * 100
                
                with cols[idx]:
                    st.markdown(f"""
                    <div style='background: white; padding: 15px; border-radius: 10px; 
                                box-shadow: 0 2px 8px rgba(0,0,0,0.1); border-right: 4px solid #5C7A6B;'>
                        <h4 style='margin: 0 0 10px 0;'>{pdata.get('name', 'Unknown')}</h4>
                        <div style='background: #e8f0ea; height: 8px; border-radius: 4px; margin: 10px 0;'>
                            <div style='background: #5C7A6B; width: {progress_pct}%; height: 100%; 
                                        border-radius: 4px; transition: width 0.3s ease;'></div>
                        </div>
                        <p style='margin: 0; font-size: 12px; color: #666;'>
                            المرحلة {progress} من {total_stages} ({progress_pct:.0f}%)
                        </p>
                    </div>
                    """, unsafe_allow_html=True)
    
    elif role == "patient":
        p_rec = st.session_state.patients.get(st.session_state.uid, {})
        progress = p_rec.get("daily_game", {}).get("unlocked_stage_index", 1)
        total_stages = len(DAILY_GAME_STAGES)
        progress_pct = (progress / total_stages) * 100
        
        # بطاقة الترحيب
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, #E8F0EA 0%, #F8E8DD 100%); 
                    padding: 25px; border-radius: 15px; margin-bottom: 20px; 
                    border: 2px solid #C5D4C8;'>
            <h2 style='color: #5C7A6B; margin: 0 0 15px 0;'>🌟 أهلاً بك، {st.session_state.get('u_name', 'صديقنا')}!</h2>
            <p style='color: #5C4A3A; font-size: 1.1rem; margin: 0;'>
                كل خطوة تقربك من هدفك. استمر، أنت تستحق حياة أفضل.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("🎯 مرحلتك الحالية", f"{progress:02}")
        with col2:
            st.metric("📊 نسبة التقدم", f"{progress_pct:.0f}%")
        with col3:
            remaining = total_stages - progress
            st.metric("🏁 المتبقي", f"{remaining:02}")
        
        # شريط التقدم المرئي
        st.markdown(f"""
        <div style='background: #e8f0ea; height: 20px; border-radius: 10px; margin: 20px 0; overflow: hidden;'>
            <div style='background: linear-gradient(90deg, #5C7A6B 0%, #88A693 100%); 
                        width: {progress_pct}%; height: 100%; border-radius: 10px;
                        display: flex; align-items: center; justify-content: center;
                        color: white; font-size: 12px; font-weight: bold;'>
                {progress_pct:.0f}%
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # رسالة تحفيزية
        motivational_messages = [
            "💪 كل يوم جديد هو فرصة للتغيير. أنت أقوى مما تظن!",
            "🌈 التعافي رحلة، ليس وجهة. استمتع بكل خطوة صغيرة.",
            "⭐ ثقتك بنفسك هي أقوى أدواتك. استمر!",
            "🦋 التغيير يأتي من الداخل. أنت تستحق السعادة.",
            "🎯 التركيز على الهدف يجعل الطريق أسهل. استمر!"
        ]
        import random
        message = random.choice(motivational_messages)
        
        st.markdown(f"""
        <div style='background: #FDFAF4; padding: 20px; border-radius: 10px; 
                    border-right: 5px solid #C97B5C; margin-top: 20px;'>
            <p style='margin: 0; font-size: 1.1rem; color: #5C4A3A; text-align: center;'>
                {message}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # الوصول السريع
        st.markdown("---")
        st.markdown("### 🚀 الوصول السريع")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.info("📝 **مهام اليوم**\n\nمن القائمة الجانبية")
        with col2:
            st.info("📔 **سجل المزاج**\n\nمن القائمة الجانبية")
        with col3:
            st.info("📅 **مواعيدي**\n\nمن القائمة الجانبية")

# =================================================================
# 7. منطق العمل (The Core Logic)
# =================================================================

# --- [لوحة التحكم] عرض الصفحة الرئيسية ---
if menu == "dashboard":
    render_dashboard()

# --- [إعدادات الحساب] لجميع المستخدمين ---
elif menu == "account_settings":
    current_user = st.session_state.users.get(st.session_state.uid, {})
    
    # Simple header
    st.header("⚙️ إعدادات الحساب")
    
    # Language section
    with st.expander("🌐 اللغة", expanded=True):
        language_options = ["العربية", "Français", "English"]
        current_language = current_user.get("language", "العربية")
        if current_language not in language_options:
            current_language = "العربية"
        chosen_language = st.selectbox(
            "اختر اللغة",
            language_options,
            index=language_options.index(current_language),
            key="lang_select"
        )
        if st.button("💾 حفظ اللغة", key="save_lang_btn"):
            previous_language = st.session_state.users[st.session_state.uid].get("language", "العربية")
            st.session_state.users[st.session_state.uid]["language"] = chosen_language
            log_audit("account.language_updated", {"uid": st.session_state.uid, "from": previous_language, "to": chosen_language})
            save_data()
            st.success("✅ تم تحديث اللغة!")
            st.rerun()
    
    # Theme selector section
    with st.expander("🎨 مظهر التطبيق (Theme Selector)", expanded=True):
        theme_options = {
            "ocean_light": "🌊 الأزرق المحيطي الفاتح (Ocean Light - Classic)",
            "ocean_dark": "🌌 أعماق المحيط الداكن (Ocean Dark - Premium Dark Mode)",
            "emerald": "🌿 الزمرد الشافي (Emerald Healing)",
            "sunset": "🌅 غروب السكينة (Sunset Calming)",
            "high_contrast_dark": "👁️ تباين عالي مظلم (High Contrast Dark - Accessibility)"
        }
        current_theme = current_user.get("theme", "ocean_light")
        if current_theme not in theme_options:
            current_theme = "ocean_light"
            
        chosen_theme_label = st.selectbox(
            "اختر مظهر الواجهة المفضل لديك:",
            list(theme_options.values()),
            index=list(theme_options.keys()).index(current_theme),
            key="theme_select"
        )
        
        # Get the key from value
        chosen_theme = [k for k, v in theme_options.items() if v == chosen_theme_label][0]
        
        if st.button("💾 حفظ وتطبيق المظهر", key="save_theme_btn", use_container_width=True):
            previous_theme = st.session_state.users[st.session_state.uid].get("theme", "ocean_light")
            st.session_state.users[st.session_state.uid]["theme"] = chosen_theme
            st.session_state.temp_theme = chosen_theme
            log_audit("account.theme_updated", {"uid": st.session_state.uid, "from": previous_theme, "to": chosen_theme})
            save_data()
            st.success("✅ تم تحديث مظهر التطبيق بنجاح!")
            st.rerun()

    
    # Password section
    with st.expander("🔐 كلمة المرور", expanded=True):
        new_pw = st.text_input("كلمة مرور جديدة", type="password", key="pw_new")
        confirm_pw = st.text_input("تأكيد كلمة المرور", type="password", key="pw_confirm")
        if st.button("🔄 تحديث كلمة المرور", key="update_pw_btn"):
            if not new_pw:
                st.error("❌ أدخل كلمة المرور")
            elif len(new_pw) < 8:
                st.error("❌ 8 أحرف على الأقل")
            elif new_pw != confirm_pw:
                st.error("❌ كلمتا المرور غير متطابقتين")
            else:
                _set_user_password(st.session_state.users[st.session_state.uid], new_pw)
                log_audit("account.password_changed", {"uid": st.session_state.uid})
                save_data()
                st.success("✅ تم تحديث كلمة المرور!")
    
    # Profile section
    with st.expander("👤 الملف الشخصي", expanded=True):
        if role == "specialist":
            new_name = st.text_input("الاسم الكامل", value=current_user.get("name", ""), key="profile_name")
            if st.button("💾 حفظ الاسم", key="save_name_btn"):
                if not new_name.strip():
                    st.error("❌ الاسم فارغ")
                elif len(clean_display_name(new_name)) < 2:
                    st.error("❌ الاسم قصير")
                else:
                    old_name = st.session_state.users[st.session_state.uid].get("name", "")
                    cleaned_name = clean_display_name(new_name)
                    st.session_state.users[st.session_state.uid]["name"] = cleaned_name
                    st.session_state.u_name = cleaned_name
                    
                    # Update references
                    for pdata in st.session_state.patients.values():
                        if pdata.get("doctor") in [old_name, st.session_state.uid]:
                            pdata["doctor"] = st.session_state.uid
                    for app in st.session_state.appointments:
                        if app.get("doc") in [old_name, st.session_state.uid]:
                            app["doc"] = st.session_state.uid
                    for msg in st.session_state.submissions:
                        if msg.get("doc") in [old_name, st.session_state.uid]:
                            msg["doc"] = st.session_state.uid
                    
                    log_audit("specialist.profile_updated", {"uid": st.session_state.uid, "old_name": old_name, "new_name": cleaned_name})
                    save_data()
                    st.success("✅ تم تحديث الاسم!")
                    st.rerun()
        else:
            st.write(f"**الاسم:** {current_user.get('name', 'غير محدد')}")
            role_display = {"admin": "مدير", "specialist": "أخصائي", "patient": "عميل"}
            st.write(f"**الدور:** {role_display.get(role, role)}")

# --- [0] العميل: لعبة مهامي الأسبوعية ---
elif role == "patient" and menu == "patient_daily_tasks":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("# 🎮 مهامي الأسبوعية - لعبة المراحل")
    st.caption("30 مرحلة تدريبية متدرجة مع مهام أسبوعية")
    st.markdown("</div>", unsafe_allow_html=True)

    p_rec = st.session_state.patients.get(st.session_state.uid, {})
    if "daily_game" not in p_rec or not isinstance(p_rec.get("daily_game"), dict):
        p_rec["daily_game"] = {}

    unlocked_stage_index = int(p_rec["daily_game"].setdefault("unlocked_stage_index", 1))
    unlocked_stage_index = min(max(1, unlocked_stage_index), len(DAILY_GAME_STAGES))
    daily_submissions = p_rec["daily_game"].setdefault("daily_submissions", {})
    reported_daily_entries = p_rec["daily_game"].setdefault("reported_daily_entries", [])
    weekly_review_dates = p_rec["daily_game"].setdefault("weekly_review_dates", {})
    today_key = date.today().isoformat()

    # عرض تقدم العميل
    progress_percentage = (unlocked_stage_index / len(DAILY_GAME_STAGES)) * 100
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("المرحلة الحالية", f"{unlocked_stage_index:02} / {len(DAILY_GAME_STAGES):02}")
    with col2:
        st.metric("نسبة التقدم", f"{progress_percentage:.0f}%")
    with col3:
        st.metric("المراحل المتبقية", f"{len(DAILY_GAME_STAGES) - unlocked_stage_index}")

    # استخدام المرحلة المحددة من المختص (current_stage_index) أو الافتراضية
    current_stage_index = p_rec["daily_game"].get("current_stage_index", unlocked_stage_index)
    current_stage_index = min(max(1, current_stage_index), len(DAILY_GAME_STAGES))
    
    # للعرض: العميل يمكنه اختيار مرحلة للتصفح
    selected_stage_id = st.session_state.get("selected_game_stage_id")
    if not selected_stage_id:
        selected_stage_id = DAILY_GAME_STAGES[0]["id"]

    selected_stage = next((s for s in DAILY_GAME_STAGES if s["id"] == selected_stage_id), DAILY_GAME_STAGES[0])
    selected_stage_number = DAILY_GAME_STAGES.index(selected_stage) + 1
    selected_unlocked = selected_stage_number <= unlocked_stage_index
    selected_stage_info = daily_submissions.setdefault(selected_stage["id"], {"entries": {}})
    
    # المرحلة الحالية للمهام الأسبوعية (من المختص)
    current_stage_id = f"stage_{current_stage_index:02d}"
    current_stage = next((s for s in DAILY_GAME_STAGES if s["id"] == current_stage_id), DAILY_GAME_STAGES[0])

    st.markdown("---")
    
    st.markdown("<h3 style='text-align: center; color: var(--primary);'>🗺️ خريطة طريق التعافي</h3>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: var(--text-secondary); margin-bottom: 20px;'>مراحل رحلتك الشاملة للتعافي (30 مرحلة)</p>", unsafe_allow_html=True)
    
    cols = st.columns(3)
    for idx, stage in enumerate(DAILY_GAME_STAGES):
        sid = stage["id"]
        stage_number = idx + 1
        unlocked = stage_number <= unlocked_stage_index
        stage_info = daily_submissions.setdefault(sid, {"entries": {}})
        
        if stage_number < unlocked_stage_index:
            node_class = "completed"
            badge_text = "✅ منجزة بالكامل"
        elif stage_number == unlocked_stage_index:
            node_class = "current"
            badge_text = "🔓 متاح حالياً"
        else:
            node_class = "locked"
            badge_text = "🔒 مغلقة حالياً"
            
        with cols[idx % 3]:
            st.markdown(f"""
            <div class='roadmap-node {node_class}'>
                <div class='roadmap-node-num'>{stage_number:02}</div>
                <div class='roadmap-node-title'>{stage['title']}</div>
                <span class='roadmap-node-badge'>{badge_text}</span>
            </div>
            """, unsafe_allow_html=True)
            
            if unlocked:
                if st.button("📂 فتح المرحلة", key=f"roadmap_btn_{sid}", use_container_width=True):
                    show_stage_dialog(sid, p_rec, daily_submissions, current_stage_index, unlocked_stage_index, today_key)
            else:
                st.button("🔒 مقفلة", key=f"roadmap_btn_locked_{sid}", disabled=True, use_container_width=True)
            
            st.markdown("<div style='margin-bottom: 15px;'></div>", unsafe_allow_html=True)

# --- [1] واجهة الأخصائي: إدارة وتفعيل المرضى ---
elif role == "specialist" and menu == "specialist_patients":
    st.header("👥 إدارة العملاء")
    my_patient_ids = [
        pid for pid, pdata in st.session_state.patients.items()
        if specialist_ref_matches(pdata.get("doctor"), st.session_state.uid)
    ]
    
    t_add, t_manage = st.tabs(["➕ عميل جديد", "⚙️ إدارة العملاء"])
    
    # --- تبويب إضافة عميل جديد ---
    with t_add:
        with st.form("new_p_form"):
            c1, c2 = st.columns(2)
            p_name = c1.text_input("الاسم الكامل")
            p_code = c2.text_input("كود الدخول")
            p_pass = c1.text_input("كلمة المرور", type="password")
            p_paid = c2.number_input("المبلغ المدفوع (دج)", value=0)
            p_emergency = st.text_input("📱 رقم الطوارئ (SOS)", placeholder="رقم المختص أو الطوارئ")
            p_sess = st.selectbox(
                "الجلسة الأولى",
                list(SESSIONS_DB.keys()),
                format_func=lambda k: f"{k} - {SESSIONS_DB[k]['title']}"
            )
            
            if st.form_submit_button("✅ تفعيل العميل"):
                cleaned_name = clean_display_name(p_name)
                cleaned_code = clean_user_code(p_code)
                if not cleaned_name or not cleaned_code or not p_pass.strip():
                    st.error("أكمل جميع البيانات.")
                elif len(cleaned_name) < 2:
                    st.error("الاسم قصير جداً.")
                elif cleaned_code in st.session_state.users:
                    st.error("الكود مستخدم مسبقاً.")
                elif len(p_pass) < 6:
                    st.error("كلمة المرور يجب أن تكون 6 أحرف على الأقل.")
                elif not is_valid_money_value(p_paid):
                    st.error("المبلغ غير صالح.")
                else:
                    st.session_state.users[cleaned_code] = {
                        "role": "patient", "name": cleaned_name, "active": True, "language": "العربية"
                    }
                    _set_user_password(st.session_state.users[cleaned_code], p_pass)
                    st.session_state.patients[cleaned_code] = {
                        "name": cleaned_name, "active": True, "paid": p_paid, 
                        "session": p_sess, "doctor": st.session_state.uid,
                        "emergency_contact": p_emergency if p_emergency else "",
                        "assigned_questions": {}, "assigned_visible_day": {},
                        "daily_game": {
                            "unlocked_stage_index": 1, "daily_submissions": {},
                            "reported_daily_entries": [], "weekly_review_dates": {}
                        }
                    }
                    log_audit("patient.created", {
                        "patient_id": cleaned_code, "patient_name": cleaned_name,
                        "assigned_doctor": st.session_state.uid
                    })
                    _db_set_dict_entry("users", cleaned_code, st.session_state.users[cleaned_code])
                    _db_set_dict_entry("patients", cleaned_code, st.session_state.patients[cleaned_code])
                    st.success(f"✅ تم تفعيل حساب {cleaned_name} بنجاح!")

    # --- تبويب إدارة العملاء ---
    with t_manage:
        if not my_patient_ids:
            st.info("لا يوجد عملاء مرتبطون بك حالياً.")
        else:
            # قائمة العملاء في selectbox واحد
            patient_options = {f"{st.session_state.patients[pid]['name']} (كود: {pid})": pid for pid in my_patient_ids}
            selected_patient_label = st.selectbox(
                "👤 اختر العميل للتعديل:",
                list(patient_options.keys()),
                key="selected_patient_manage"
            )
            pid = patient_options[selected_patient_label]
            pdata = st.session_state.patients[pid]
            
            # بطاقة العميل الرئيسية
            st.markdown("---")
            
            # صف المعلومات الأساسية
            col_i, col_s, col_a = st.columns([3, 2, 2])
            
            with col_i:
                st.subheader(f"👤 {pdata['name']}")
                st.caption(f"كود: `{pid}`")
            
            with col_s:
                status_str = "🟢 نشط" if pdata['active'] else "🔴 معطل"
                st.write(f"**الحالة:** {status_str}")
                st.write(f"**الجلسة:** {pdata.get('session', 'غير محدد')}")
                st.write(f"**المدفوع:** {pdata.get('paid', 0):,} دج")
            
            with col_a:
                if pdata['active']:
                    if st.button("⏹️ إيقاف الحساب", key=f"stop_{pid}"):
                        st.session_state.patients[pid]['active'] = False
                        log_audit("patient.deactivated", {"patient_id": pid})
                        save_data()
                        st.rerun()
                else:
                    if st.button("▶️ تفعيل الحساب", key=f"start_{pid}"):
                        st.session_state.patients[pid]['active'] = True
                        log_audit("patient.activated", {"patient_id": pid})
                        save_data()
                        st.rerun()
            
            # الإعدادات السريعة
            st.write("#### ⚙️ الإعدادات الأساسية")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                session_options = list(SESSIONS_DB.keys())
                current_session = pdata.get("session", session_options[0])
                new_s = st.selectbox(
                    "الجلسة الحالية", session_options,
                    index=session_options.index(current_session) if current_session in session_options else 0,
                    key=f"sess_{pid}"
                )
            
            with col2:
                new_m = st.number_input(
                    "المبلغ المدفوع (دج)", value=pdata['paid'], key=f"money_{pid}"
                )
            
            with col3:
                new_emergency = st.text_input(
                    "📱 رقم الطوارئ (SOS)", value=pdata.get("emergency_contact", ""),
                    key=f"sos_{pid}", placeholder="رقم المختص أو الطوارئ"
                )
            
            if st.button("💾 حفظ الإعدادات", key=f"save_quick_{pid}"):
                if not is_valid_money_value(new_m):
                    st.error("المبلغ غير صالح.")
                else:
                    st.session_state.patients[pid]['session'] = new_s
                    st.session_state.patients[pid]['paid'] = new_m
                    st.session_state.patients[pid]['emergency_contact'] = new_emergency
                    save_data()
                    st.success("✅ تم حفظ الإعدادات!")
            
            # --- لوحة التحكم المتكاملة ---
            st.write("#### 🎮 لوحة التحكم المتقدمة")
            
            # تهيئة البيانات
            if "daily_game" not in st.session_state.patients[pid]:
                st.session_state.patients[pid]["daily_game"] = {}
            if "weekly_review_dates" not in st.session_state.patients[pid]["daily_game"]:
                st.session_state.patients[pid]["daily_game"]["weekly_review_dates"] = {}
            if "visible_sessions" not in st.session_state.patients[pid]:
                st.session_state.patients[pid]["visible_sessions"] = list(SESSIONS_DB.keys())
            
            daily_game = st.session_state.patients[pid]["daily_game"]
            current_unlock = int(daily_game.get("unlocked_stage_index", 1))
            current_day = daily_game.get("current_day_index", 0)
            
            # صف المقاييس الرئيسية
            met1, met2, met3, met4 = st.columns(4)
            with met1:
                st.metric("المرحلة المفتوحة", f"{current_unlock:02}/{len(DAILY_GAME_STAGES)}")
            with met2:
                st.metric("الأسبوع الحالي", f"{current_day}")
            with met3:
                visible_count = len(st.session_state.patients[pid].get("visible_sessions", []))
                st.metric("الجلسات المرئية", visible_count)
            with met4:
                last_answer = daily_game.get("last_answer_time")
                status = "✅ جاهز" if not last_answer else "⏳ ينتظر"
                st.metric("حالة المؤقت", status)
            
            # قسم المراحل الأسبوعية
            with st.expander("🎯 التحكم في المراحل والمهام الأسبوعية", expanded=True):
                
                # تحديد المرحلة
                col_u1, col_u2, col_u3 = st.columns([2, 1, 1])
                with col_u1:
                    target_unlock = st.number_input(
                        "المرحلة المفتوحة (1-30)",
                        min_value=1, max_value=len(DAILY_GAME_STAGES),
                        value=current_unlock, step=1,
                        key=f"unlock_{pid}"
                    )
                with col_u2:
                    if st.button("💾 حفظ", key=f"save_unlock_{pid}", use_container_width=True):
                        daily_game["unlocked_stage_index"] = int(target_unlock)
                        save_data()
                        st.success("✅ تم!")
                        st.rerun()
                with col_u3:
                    if st.button("➕ التالي", key=f"next_{pid}", use_container_width=True):
                        if current_unlock < len(DAILY_GAME_STAGES):
                            daily_game["unlocked_stage_index"] = current_unlock + 1
                            save_data()
                            st.success("✅ تم!")
                            st.rerun()
                
                st.divider()
                
                # تحديد اليوم والسؤال - الحصول على الأسئلة من SESSIONS_DB
                stage_id = f"stage_{target_unlock:02d}"
                stage_data = next((s for s in DAILY_GAME_STAGES if s["id"] == stage_id), None)
                week_key = f"الأسبوع {target_unlock:02d}"
                stage_questions = SESSIONS_DB.get(week_key, {}).get("daily_questions", {})
                daily_questions = list(stage_questions.values()) if stage_questions else []
                
                col_d1, col_d2 = st.columns([1, 2])
                with col_d1:
                    new_day = st.number_input(
                        "اليوم (0-6)", min_value=0, max_value=6,
                        value=current_day, key=f"day_{pid}"
                    )
                with col_d2:
                    if daily_questions and 0 <= new_day < len(daily_questions):
                        q_preview = daily_questions[new_day]
                        st.info(f"📋 {q_preview[:80]}..." if len(q_preview) > 80 else f"📋 {q_preview}")
                    else:
                        st.caption("لا يوجد سؤال لهذا اليوم")
                
                col_s1, col_s2, col_s3 = st.columns(3)
                with col_s1:
                    if st.button("💾 حفظ اليوم", key=f"save_day_{pid}", use_container_width=True):
                        daily_game["current_stage_index"] = int(target_unlock)
                        daily_game["current_day_index"] = int(new_day)
                        daily_game["last_answer_time"] = None
                        if daily_questions and 0 <= new_day < len(daily_questions):
                            daily_game["current_question"] = daily_questions[new_day]
                        save_data()
                        st.success("✅ تم حفظ اليوم!")
                        st.rerun()
                with col_s2:
                    if st.button("🔄 إعادة ضبط المؤقت", key=f"reset_timer_{pid}", use_container_width=True):
                        daily_game["last_answer_time"] = None
                        save_data()
                        st.success("✅ تم إعادة ضبط المؤقت!")
                        st.rerun()
                with col_s3:
                    hours = st.number_input("ساعات الانتظار", min_value=1, max_value=72, value=24, key=f"hours_{pid}")
                    if st.button("⏱️ تعيين", key=f"set_time_{pid}", use_container_width=True):
                        new_time = datetime.now() - timedelta(hours=24-hours)
                        daily_game["last_answer_time"] = new_time.isoformat()
                        save_data()
                        st.success(f"✅ تم تعيين المهلة!")
                        st.rerun()
            
            # قسم تعديل الأسئلة
            with st.expander("✏️ تعديل أسئلة المراحل", expanded=False):
                stage_opts = {}
                for s in DAILY_GAME_STAGES:
                    stage_num = s['id'].replace('stage_', '')
                    stage_opts[f"مرحلة {stage_num} - {s['title'][:20]}..."] = s
                sel_stage_title = st.selectbox(
                    "اختر المرحلة للتعديل:", list(stage_opts.keys()),
                    key=f"edit_st_{pid}"
                )
                sel_stage = stage_opts[sel_stage_title]
                
                # Get questions from SESSIONS_DB
                stage_num = sel_stage['id'].replace('stage_', '')
                week_key = f"الأسبوع {stage_num}"
                stage_questions = SESSIONS_DB.get(week_key, {}).get("daily_questions", {})
                
                if not stage_questions:
                    st.warning("لا توجد أسئلة محددة لهذه المرحلة")
                else:
                    # تهيئة الأسئلة المخصصة
                    if "assigned_questions" not in st.session_state.patients[pid]:
                        st.session_state.patients[pid]["assigned_questions"] = {}
                    if week_key not in st.session_state.patients[pid]["assigned_questions"]:
                        st.session_state.patients[pid]["assigned_questions"][week_key] = {}
                    
                    st.write("**أسئلة المرحلة:**")
                    edited = {}
                    for day_key, orig_q in sorted(stage_questions.items()):
                        current_q = st.session_state.patients[pid]["assigned_questions"][week_key].get(day_key, orig_q)
                        edited[day_key] = st.text_area(
                            day_key, value=current_q, height=60,
                            key=f"q_{pid}_{sel_stage['id']}_{day_key}"
                        )
                    
                    if st.button("💾 حفظ التعديلات", key=f"save_q_{pid}_{sel_stage['id']}", use_container_width=True):
                        for day_key, q_text in edited.items():
                            st.session_state.patients[pid]["assigned_questions"][week_key][day_key] = q_text
                        save_data()
                        st.success("✅ تم حفظ التعديلات!")
            
            # قسم الجلسات المرئية
            with st.expander("📚 الجلسات المرئية للعميل", expanded=False):
                col_all, col_none = st.columns(2)
                with col_all:
                    if st.button("👁️ عرض الكل", key=f"showall_{pid}", use_container_width=True):
                        st.session_state.patients[pid]["visible_sessions"] = list(SESSIONS_DB.keys())
                        save_data()
                        st.rerun()
                with col_none:
                    if st.button("🙈 إخفاء الكل", key=f"hideall_{pid}", use_container_width=True):
                        st.session_state.patients[pid]["visible_sessions"] = []
                        save_data()
                        st.rerun()
                
                current_visible = st.session_state.patients[pid]["visible_sessions"]
                all_sess = list(SESSIONS_DB.keys())
                
                cols = st.columns(3)
                for i, session in enumerate(all_sess):
                    with cols[i % 3]:
                        is_vis = session in current_visible
                        if st.checkbox(
                            f"{session}", value=is_vis,
                            key=f"vis_{pid}_{session}"
                        ):
                            if session not in current_visible:
                                current_visible.append(session)
                        else:
                            if session in current_visible:
                                current_visible.remove(session)
                
                st.session_state.patients[pid]["visible_sessions"] = current_visible
                save_data()
            
            # قسم المراجعة الأسبوعية
            with st.expander("📅 المراجعة الأسبوعية", expanded=False):
                stg_opts = {f"{s['title'][:25]}...": s["id"] for s in DAILY_GAME_STAGES}
                sel_stg = st.selectbox("اختر المرحلة:", list(stg_opts.keys()), key=f"wk_{pid}")
                sel_stg_id = stg_opts[sel_stg]
                
                curr_due = daily_game["weekly_review_dates"].get(sel_stg_id)
                def_due = date.today()
                if curr_due:
                    try:
                        def_due = datetime.strptime(curr_due, "%Y-%m-%d").date()
                    except:
                        def_due = date.today()
                
                due_d = st.date_input("تاريخ المراجعة المطلوبة:", value=def_due, key=f"due_{pid}_{sel_stg_id}")
                rem_txt = st.text_area(
                    "نص التذكير للعميل:",
                    value=f"تذكير بمراجعة: {sel_stg}. يرجى الإنجاز قبل الموعد المحدد.",
                    key=f"rem_{pid}_{sel_stg_id}",
                    height=60
                )
                
                c1, c2 = st.columns(2)
                with c1:
                    if st.button("💾 حفظ التاريخ", key=f"svdue_{pid}_{sel_stg_id}", use_container_width=True):
                        daily_game["weekly_review_dates"][sel_stg_id] = due_d.isoformat()
                        save_data()
                        st.success("✅ تم حفظ التاريخ!")
                        st.rerun()
                with c2:
                    if st.button("📨 إرسال التذكير", key=f"sndrem_{pid}_{sel_stg_id}", use_container_width=True):
                        daily_game["weekly_review_dates"][sel_stg_id] = due_d.isoformat()
                        reminder = {
                            "type": "game_weekly_reminder", "p_id": pid,
                            "p_name": pdata.get("name", pid), "doc": st.session_state.uid,
                            "stage_id": sel_stg_id, "stage_title": sel_stg,
                            "date": due_d.isoformat(), "text": rem_txt.strip(),
                            "time": datetime.now().strftime("%Y-%m-%d %H:%M")
                        }
                        st.session_state.submissions = _db_append_list_item("submissions", reminder)
                        save_data()
                        st.success("✅ تم إرسال التذكير!")
                        st.rerun()
            
            # قسم يوميات المزاج
            with st.expander("📔 سجل المزاج اليومي للعميل", expanded=False):
                p_mood_log = pdata.get("mood_log", {}).get("entries", [])
                if not p_mood_log:
                    st.info("لم يقم العميل بتسجيل مزاجه بعد.")
                else:
                    mood_emojis = {1: "😭", 2: "😢", 3: "😞", 4: "😟", 5: "😐", 6: "🙂", 7: "😊", 8: "😄", 9: "😃", 10: "🤩"}
                    mood_colors = {1: "#FF4B4B", 2: "#FF4B4B", 3: "#FF7676", 4: "#FFA847", 5: "#FFA847", 6: "#FFA847", 7: "#23C552", 8: "#23C552", 9: "#23C552", 10: "#23C552"}
                    
                    recent_entries = sorted(p_mood_log, key=lambda x: x.get("date", ""), reverse=True)[:10]
                    for entry in recent_entries:
                        mood = entry.get('mood_score', 0)
                        m_emoji = mood_emojis.get(mood, "❓")
                        m_color = mood_colors.get(mood, "#FFA847")
                        
                        st.markdown(f"""
                        <div style="background: rgba(255,255,255,0.8); border-right: 4px solid {m_color}; padding: 15px; border-radius: 10px; margin-bottom: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.05);">
                            <div style="display: flex; justify-content: space-between; margin-bottom: 10px;">
                                <div style="font-weight: bold; color: {m_color};"><i class='far fa-calendar-alt'></i> {{entry.get('date', '')}}</div>
                                <div style="color: #888; font-size: 0.8rem;">{{entry.get('timestamp', '')}}</div>
                            </div>
                            <div style="display: flex; gap: 15px; align-items: center;">
                                <div style="text-align: center;">
                                    <div style="font-size:1.5rem;">{m_emoji}</div>
                                    <div style="font-size:0.8rem; font-weight:bold; color:{m_color};">{{mood}}/10</div>
                                </div>
                                <div style="flex-grow: 1;">
                                    <div style="margin-bottom: 5px;"><strong>⚡ الطاقة:</strong> {{entry.get('energy_level', 0)}}/10</div>
                                    <div style="margin-bottom: 5px;"><strong>🎭 المشاعر:</strong> {{', '.join(entry.get('emotions', [])) or 'لا يوجد'}}</div>
                                    <div style="margin-bottom: 5px;"><strong>🧠 المحفزات:</strong> {{', '.join(entry.get('triggers', [])) or 'لا يوجد'}}</div>
                                    <div style="margin-bottom: 5px;"><strong>📝 ملاحظات:</strong> {{entry.get('notes', 'لا يوجد')}}</div>
                                </div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)

            st.markdown("---")

# --- [1.5] سجل المزاج اليومي ---
elif role == "patient" and menu == "patient_mood_log":
    
    # جلب ألوان المظهر
    cfg = st.session_state.get("theme_cfg", {})
    primary = cfg.get("primary", "#0B5364")
    primary_light = cfg.get("primary-light", "#147A8F")
    card_bg = cfg.get("card-bg", "rgba(255, 255, 255, 0.75)")
    card_border = cfg.get("card-border", "rgba(208, 236, 244, 0.5)")
    text_color = cfg.get("text-color", "#0A2E3D")
    
    # رأس الصفحة الفخم
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, {primary} 0%, {primary_light} 100%); 
                padding: 30px; border-radius: 20px; color: white; text-align: center; margin-bottom: 30px; box-shadow: 0 10px 30px {cfg.get('shadow-color', 'rgba(11, 83, 100, 0.15)')};">
        <h1 style="margin: 0; font-size: 2.5rem; font-weight: 800; text-shadow: 0 2px 4px rgba(0,0,0,0.2);">📔 سجل المزاج اليومي</h1>
        <p style="margin: 10px 0 0 0; font-size: 1.1rem; opacity: 0.9;">سجل حالتك النفسية وطاقتك وتابع تقدمك بصورة احترافية سريرية</p>
    </div>
    """, unsafe_allow_html=True)
    
    p_rec = st.session_state.patients.get(st.session_state.uid, {})
    if "mood_log" not in p_rec or not isinstance(p_rec.get("mood_log"), dict):
        p_rec["mood_log"] = {"entries": []}
    
    mood_entries = p_rec["mood_log"].setdefault("entries", [])
    
    # مقاييس المزاج والطاقة
    mood_emojis = {1: "😭", 2: "😢", 3: "😞", 4: "😟", 5: "😐", 6: "🙂", 7: "😊", 8: "😄", 9: "😃", 10: "🤩"}
    mood_labels = {1: "سيء جداً", 2: "سيء", 3: "مقبض", 4: "محبط", 5: "عادي", 6: "مقبول", 7: "جيد", 8: "جيد جداً", 9: "رائع", 10: "ممتاز"}
    mood_colors = {1: "#FF4B4B", 2: "#FF4B4B", 3: "#FF7676", 4: "#FFA847", 5: "#FFA847", 6: "#FFA847", 7: "#23C552", 8: "#23C552", 9: "#23C552", 10: "#23C552"}
    
    energy_emojis = {1: "🪫", 2: "🪫", 3: "🔋", 4: "🔋", 5: "🔋", 6: "🔋", 7: "🔋", 8: "🔋⚡", 9: "🔋⚡", 10: "🔋⚡🔥"}
    energy_labels = {1: "منهك", 2: "مرهق", 3: "ضعيف", 4: "بطيء", 5: "متوسط", 6: "مقبول", 7: "جيد", 8: "جيد جداً", 9: "عالي", 10: "نشط جداً"}
    
    st.markdown(f"<h3 style='color: {primary}; font-weight: 700; margin-bottom: 20px;'><i class='fas fa-pen-fancy'></i> تسجيل اليوم</h3>", unsafe_allow_html=True)
    
    # إعداد النماذج بشكل زجاجي
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""<div style='background: {card_bg}; border: 1px solid {card_border}; border-radius: 15px; padding: 15px; margin-bottom: 10px; text-align: center;'>
            <h4 style='color: {primary}; margin-top:0;'><i class='fas fa-smile-beam'></i> المزاج</h4>
        </div>""", unsafe_allow_html=True)
        if "mood_slider" not in st.session_state: st.session_state["mood_slider"] = 5
        mood_score = st.slider("المزاج", min_value=1, max_value=10, key="mood_slider", label_visibility="collapsed")
        mc = mood_colors.get(mood_score, "#FFA847")
        st.markdown(f"""
        <div style='background: {card_bg}; border-left: 5px solid {mc}; border-radius: 12px; padding: 15px; text-align: center; box-shadow: 0 8px 30px rgba(11, 83, 100, 0.08); background: linear-gradient(145deg, rgba(255,255,255,0.95) 0%, rgba(240,248,250,0.8) 100%); backdrop-filter: blur(10px); border: 1px solid rgba(255,255,255,0.8);'>
            <div style='font-size: 3rem;'>{mood_emojis.get(mood_score, "😐")}</div>
            <div style='color: {mc}; font-weight: bold; font-size: 1.2rem; margin-top: 5px;'>{mood_labels.get(mood_score, "عادي")} <span style='color:#888; font-size:0.9rem;'>({mood_score}/10)</span></div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown(f"""<div style='background: {card_bg}; border: 1px solid {card_border}; border-radius: 15px; padding: 15px; margin-bottom: 10px; text-align: center;'>
            <h4 style='color: {primary}; margin-top:0;'><i class='fas fa-bolt'></i> الطاقة</h4>
        </div>""", unsafe_allow_html=True)
        if "energy_slider" not in st.session_state: st.session_state["energy_slider"] = 5
        energy_level = st.slider("الطاقة", min_value=1, max_value=10, key="energy_slider", label_visibility="collapsed")
        ec = mood_colors.get(energy_level, "#FFA847")
        st.markdown(f"""
        <div style='background: {card_bg}; border-left: 5px solid {ec}; border-radius: 12px; padding: 15px; text-align: center; box-shadow: 0 8px 30px rgba(11, 83, 100, 0.08); background: linear-gradient(145deg, rgba(255,255,255,0.95) 0%, rgba(240,248,250,0.8) 100%); backdrop-filter: blur(10px); border: 1px solid rgba(255,255,255,0.8);'>
            <div style='font-size: 3rem;'>{energy_emojis.get(energy_level, "🔋")}</div>
            <div style='color: {ec}; font-weight: bold; font-size: 1.2rem; margin-top: 5px;'>{energy_labels.get(energy_level, "متوسط")} <span style='color:#888; font-size:0.9rem;'>({energy_level}/10)</span></div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    
    with st.form("mood_log_form"):
        st.markdown(f"<div style='color: {primary}; font-weight: bold; font-size: 1.1rem; margin-bottom: 15px;'><i class='fas fa-tags'></i> المشاعر السائدة</div>", unsafe_allow_html=True)
        e_col1, e_col2, e_col3, e_col4 = st.columns(4)
        with e_col1:
            happy = st.checkbox("😊 سعادة", key="mood_happy")
            hope = st.checkbox("🌟 أمل", key="mood_hope")
        with e_col2:
            calm = st.checkbox("🧘 هدوء", key="mood_calm")
            satisfied = st.checkbox("😌 رضا", key="mood_satisfied")
        with e_col3:
            sad = st.checkbox("😢 حزن", key="mood_sad")
            anxious = st.checkbox("😰 قلق", key="mood_anxious")
        with e_col4:
            angry = st.checkbox("😠 غضب", key="mood_angry")
            frustrated = st.checkbox("😤 إحباط", key="mood_frustrated")
            
        emotions = []
        if happy: emotions.append("سعادة")
        if hope: emotions.append("أمل")
        if calm: emotions.append("هدوء")
        if satisfied: emotions.append("رضا")
        if sad: emotions.append("حزن")
        if anxious: emotions.append("قلق")
        if angry: emotions.append("غضب")
        if frustrated: emotions.append("إحباط")
        
        st.markdown("<hr style='opacity: 0.2;'>", unsafe_allow_html=True)
        
        st.markdown(f"<div style='color: {primary}; font-weight: bold; font-size: 1.1rem; margin-bottom: 15px;'><i class='fas fa-crosshairs'></i> المحفزات والتأثيرات</div>", unsafe_allow_html=True)
        t_col1, t_col2, t_col3 = st.columns(3)
        with t_col1:
            work = st.checkbox("💼 العمل/الدراسة", key="trig_work")
            family = st.checkbox("👨‍👩‍👧‍👦 العائلة", key="trig_family")
        with t_col2:
            health = st.checkbox("🏥 الصحة", key="trig_health")
            social = st.checkbox("👥 العلاقات", key="trig_social")
        with t_col3:
            sleep = st.checkbox("😴 النوم", key="trig_sleep")
            other = st.checkbox("📝 أخرى", key="trig_other")
            
        triggers = []
        if work: triggers.append("العمل/الدراسة")
        if family: triggers.append("العائلة")
        if health: triggers.append("الصحة")
        if social: triggers.append("العلاقات")
        if sleep: triggers.append("النوم")
        if other: triggers.append("أخرى")
        
        st.markdown("<hr style='opacity: 0.2;'>", unsafe_allow_html=True)
        notes = st.text_area("📝 ملاحظات سريرية:", placeholder="كيف كان يومك بالتفصيل؟ ما الذي تحسن؟", height=100)
        
        st.markdown("<br>", unsafe_allow_html=True)
        submitted = st.form_submit_button("💾 حفظ التسجيل اليومي", use_container_width=True, type="primary")
        
        if submitted:
            today = date.today().isoformat()
            existing_entry = next((e for e in mood_entries if e.get("date") == today), None)
            if existing_entry:
                st.warning("⚠️ لقد سجلت مزاجك اليوم بالفعل.")
            else:
                new_entry = {
                    "date": today,
                    "mood_score": mood_score,
                    "energy_level": energy_level,
                    "emotions": emotions,
                    "triggers": triggers,
                    "notes": notes,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M")
                }
                mood_entries.append(new_entry)
                _db_set_dict_entry("patients", st.session_state.uid, p_rec)
                st.success("✅ تم حفظ تسجيل المزاج بنجاح!")
                st.rerun()

    # --- السجل السابق ---
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown(f"<h3 style='color: {primary}; font-weight: 700;'><i class='fas fa-history'></i> سجل المزاج السابق</h3>", unsafe_allow_html=True)
    
    if not mood_entries:
        st.info("لم يتم تسجيل أي مزاج بعد. ابدأ برصد حالتك اليوم!")
    else:
        # إحصائيات سريعة
        total_days = len(mood_entries)
        avg_mood = sum(e.get("mood_score", 0) for e in mood_entries) / total_days
        avg_energy = sum(e.get("energy_level", 0) for e in mood_entries) / total_days
        
        st.markdown(f"""
        <div style="display: flex; gap: 15px; margin-bottom: 25px;">
            <div style="flex: 1; background: {card_bg}; border: 1px solid {card_border}; border-radius: 15px; padding: 20px; text-align: center; box-shadow: 0 8px 30px rgba(11, 83, 100, 0.08); background: linear-gradient(145deg, rgba(255,255,255,0.95) 0%, rgba(240,248,250,0.8) 100%); backdrop-filter: blur(10px); border: 1px solid rgba(255,255,255,0.8);">
                <div style="font-size: 2rem; color: {primary};"><i class='fas fa-calendar-check'></i></div>
                <div style="font-size: 1.5rem; font-weight: 800; color: {text_color}; margin-top: 10px;">{total_days}</div>
                <div style="color: #888; font-size: 0.9rem;">أيام التسجيل</div>
            </div>
            <div style="flex: 1; background: {card_bg}; border: 1px solid {card_border}; border-radius: 15px; padding: 20px; text-align: center; box-shadow: 0 8px 30px rgba(11, 83, 100, 0.08); background: linear-gradient(145deg, rgba(255,255,255,0.95) 0%, rgba(240,248,250,0.8) 100%); backdrop-filter: blur(10px); border: 1px solid rgba(255,255,255,0.8);">
                <div style="font-size: 2rem; color: {mood_colors.get(int(avg_mood), '#FFA847')};"><i class='fas fa-heartbeat'></i></div>
                <div style="font-size: 1.5rem; font-weight: 800; color: {text_color}; margin-top: 10px;">{avg_mood:.1f}</div>
                <div style="color: #888; font-size: 0.9rem;">متوسط المزاج</div>
            </div>
            <div style="flex: 1; background: {card_bg}; border: 1px solid {card_border}; border-radius: 15px; padding: 20px; text-align: center; box-shadow: 0 8px 30px rgba(11, 83, 100, 0.08); background: linear-gradient(145deg, rgba(255,255,255,0.95) 0%, rgba(240,248,250,0.8) 100%); backdrop-filter: blur(10px); border: 1px solid rgba(255,255,255,0.8);">
                <div style="font-size: 2rem; color: {mood_colors.get(int(avg_energy), '#FFA847')};"><i class='fas fa-battery-half'></i></div>
                <div style="font-size: 1.5rem; font-weight: 800; color: {text_color}; margin-top: 10px;">{avg_energy:.1f}</div>
                <div style="color: #888; font-size: 0.9rem;">متوسط الطاقة</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # عرض آخر 10 أيام
        recent_entries = sorted(mood_entries, key=lambda x: x.get("date", ""), reverse=True)[:10]
        
        for entry in recent_entries:
            mood = entry.get('mood_score', 0)
            energy = entry.get('energy_level', 0)
            m_emoji = mood_emojis.get(mood, "😐")
            m_color = mood_colors.get(mood, "#FFA847")
            
            emo_tags = "".join([f"<span style='background: {m_color}15; color: {m_color}; padding: 3px 10px; border-radius: 12px; font-size: 0.8rem; margin-left: 5px; font-weight: 600; display: inline-block; margin-bottom: 5px;'>{e}</span>" for e in entry.get('emotions', [])])
            trig_tags = "".join([f"<span style='background: rgba(100,100,100,0.1); color: #666; padding: 3px 10px; border-radius: 12px; font-size: 0.8rem; margin-left: 5px; font-weight: 600; display: inline-block; margin-bottom: 5px;'>{t}</span>" for t in entry.get('triggers', [])])
            
            notes_html = f"<div style='margin-top: 15px; background: rgba(0,0,0,0.02); padding: 12px; border-radius: 10px; border-right: 3px solid #ccc; font-style: italic; color: #555; font-size: 0.9rem;'>{entry.get('notes')}</div>" if entry.get('notes') else ""
            
            st.markdown(f"""
            <div style="background: {card_bg}; border: 1px solid {card_border}; border-right: 6px solid {m_color}; border-radius: 15px; padding: 20px; margin-bottom: 15px; box-shadow: 0 4px 15px rgba(0,0,0,0.03); transition: transform 0.2s;">
                <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px dashed rgba(0,0,0,0.1); padding-bottom: 10px; margin-bottom: 15px;">
                    <div style="font-weight: bold; color: {primary}; font-size: 1.1rem;"><i class='far fa-calendar-alt'></i> {entry.get('date', 'غير محدد')}</div>
                    <div style="display: flex; gap: 15px;">
                        <div style="text-align: center;"><div style="font-size:1.5rem;">{m_emoji}</div><div style="font-size:0.8rem; font-weight:bold; color:{m_color};">{mood}/10</div></div>
                        <div style="text-align: center;"><div style="font-size:1.5rem;">🔋</div><div style="font-size:0.8rem; font-weight:bold; color:#888;">{energy}/10</div></div>
                    </div>
                </div>
                <div>{emo_tags}</div>
                <div style="margin-top: 5px;">{trig_tags}</div>
                {notes_html}
            </div>
            """, unsafe_allow_html=True)

# --- [2] نظام المواعيد المحسن ---
elif menu in ["specialist_appointments", "patient_my_appointments"]:
    st.markdown("""
    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                color: white; padding: 20px; border-radius: 15px; margin-bottom: 20px; text-align: center;'>
        <h2 style='margin: 0; color: white;'>📅 نظام المواعيد</h2>
        <p style='margin: 5px 0; opacity: 0.9;'>إدارة المواعيد بكل سهولة وفعالية</p>
    </div>
    """, unsafe_allow_html=True)
    
    if role == "specialist":
        patient_ids = [
            pid for pid, pdata in st.session_state.patients.items()
            if specialist_ref_matches(pdata.get("doctor"), st.session_state.uid)
        ]
        if not patient_ids:
            st.warning("📭 لا يوجد عملاء حالياً. أضف عميلاً أولاً قبل حجز موعد.")
        else:
            with st.form("appointment_form"):
                st.markdown("<div class='card'>", unsafe_allow_html=True)
                
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("**👤 اختر العميل:**")
                    p_sel = st.selectbox("", patient_ids, format_func=lambda p: st.session_state.patients[p]["name"], key="book_patient_select", label_visibility="collapsed")
                with col2:
                    st.markdown("**📅 اختر التاريخ:**")
                    d_sel = st.date_input("", min_value=date.today(), key="book_date_input", label_visibility="collapsed")
                
                col3, col4 = st.columns(2)
                with col3:
                    st.markdown("**🕐 اختر الوقت:**")
                    t_sel = st.time_input("", value=time(9, 0), key="book_time_input", label_visibility="collapsed")
                with col4:
                    st.markdown("**💡 ملاحظة:**")
                    st.info("يمكنك حجز موعد لأي يوم من الساعة 9 صباحاً حتى 6 مساءً")
                
                st.markdown("</div>", unsafe_allow_html=True)
                
                st.markdown("---")
                form_submitted = st.form_submit_button("✅ تأكيد الحجز", use_container_width=True, type="primary")
                
                if form_submitted:
                    duplicated = any(
                        a.get("p_id") == p_sel and a.get("date") == str(d_sel) and a.get("time") == str(t_sel) and specialist_ref_matches(a.get("doc"), st.session_state.uid)
                        for a in st.session_state.appointments
                    )
                    if duplicated:
                        st.warning("⚠️ يوجد موعد مسجل مسبقاً لنفس المريض في نفس التاريخ والوقت.")
                    else:
                        appointment_record = {
                            "p_id": p_sel, "p_name": st.session_state.patients[p_sel]['name'],
                            "date": str(d_sel), "time": str(t_sel), "doc": st.session_state.uid,
                            "status": "confirmed", "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
                        }
                        st.session_state.appointments = _db_append_list_item("appointments", appointment_record)
                        log_audit("appointment.created", {"patient_id": p_sel, "date": str(d_sel), "time": str(t_sel), "doctor": st.session_state.uid})
                        st.success("✅ تم حجز الموعد بنجاح!")
                        st.balloons()
                        st.rerun()
            
            # عرض المواعيد منظمة حسب التاريخ
            st.markdown("---")
            st.markdown("### 📋 المواعيد المسجلة")
            upcoming_apps = [a for a in st.session_state.appointments if specialist_ref_matches(a.get("doc"), st.session_state.uid)]
            if not upcoming_apps:
                st.info("📭 لا توجد مواعيد مسجلة حالياً.")
            else:
                # ترتيب المواعيد حسب التاريخ
                upcoming_apps.sort(key=lambda x: (x['date'], x.get('time', '00:00')))
                
                # إحصائيات سريعة
                today_apps = [a for a in upcoming_apps if a['date'] == str(date.today())]
                future_apps = [a for a in upcoming_apps if a['date'] > str(date.today())]
                past_apps = [a for a in upcoming_apps if a['date'] < str(date.today())]
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("📅 اليوم", len(today_apps))
                with col2:
                    st.metric("📆 القادمة", len(future_apps))
                with col3:
                    st.metric("📋 الكل", len(upcoming_apps))
                
                st.markdown("---")
                
                # عرض المواعيد
                for idx, app in enumerate(upcoming_apps):
                    app_date = datetime.strptime(app['date'], "%Y-%m-%d").date()
                    days_remaining = (app_date - date.today()).days
                    
                    if days_remaining < 0:
                        status_color = "#6b7280"
                        status_bg = "#f3f4f6"
                        status_text = "✅ انتهى"
                    elif days_remaining == 0:
                        status_color = "#ef4444"
                        status_bg = "#fef2f2"
                        status_text = "🔴 اليوم"
                    elif days_remaining == 1:
                        status_color = "#f59e0b"
                        status_bg = "#fffbeb"
                        status_text = "⏳ غداً"
                    else:
                        status_color = "#10b981"
                        status_bg = "#ecfdf5"
                        status_text = f"⏳ بعد {days_remaining} يوم"
                    
                    with st.container():
                        col1, col2, col3 = st.columns([3, 2, 1])
                        with col1:
                            st.markdown(f"""
                            <div style='background: {status_bg}; border-right: 5px solid {status_color}; 
                                        padding: 15px; border-radius: 10px; margin: 10px 0;'>
                                <div style='font-weight: bold; font-size: 16px; color: #374151;'>
                                    👤 {_escape_html(app['p_name'])}
                                </div>
                                <div style='color: #6b7280; font-size: 14px;'>
                                    📅 {_escape_html(app['date'])} | 🕐 {_escape_html(app.get('time', 'غير محدد'))}
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                        with col2:
                            st.markdown(f"""
                            <div style='background: {status_color}20; color: {status_color}; 
                                        padding: 10px; border-radius: 20px; text-align: center; 
                                        font-weight: bold; margin: 15px 0;'>
                                {status_text}
                            </div>
                            """, unsafe_allow_html=True)
                        with col3:
                            if st.button("🗑️", key=f"del_app_{idx}_{app['p_id']}_{app['date']}", use_container_width=True):
                                st.session_state.appointments = [a for a in st.session_state.appointments if not (a['p_id'] == app['p_id'] and a['date'] == app['date'] and a.get('time') == app.get('time'))]
                                save_data()
                                log_audit("appointment.deleted", {"patient_id": app['p_id'], "date": app['date']})
                                st.success("✅ تم حذف الموعد!")
                                st.rerun()
                        st.markdown("---")
        
    elif role == "patient":
        my_apps = [a for a in st.session_state.appointments if a['p_id'] == st.session_state.uid]
        if not my_apps:
            st.info("📭 لا توجد مواعيد مسجلة حالياً. سيتم إعلامك عندما يقوم الأخصائي بحجز موعد لك.")
        else:
            # ترتيب المواعيد حسب التاريخ
            my_apps.sort(key=lambda x: (x['date'], x.get('time', '00:00')))
            
            # إحصائيات
            today_apps = [a for a in my_apps if a['date'] == str(date.today())]
            future_apps = [a for a in my_apps if a['date'] > str(date.today())]
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("📅 مواعيد اليوم", len(today_apps))
            with col2:
                st.metric("📆 المواعيد القادمة", len(future_apps))
            with col3:
                st.metric("📋 إجمالي المواعيد", len(my_apps))
            
            st.markdown("---")
            st.markdown("### 📋 مواعيدك القادمة")
            
            # عرض المواعيد
            for idx, a in enumerate(my_apps):
                app_date = datetime.strptime(a['date'], "%Y-%m-%d").date()
                days_remaining = (app_date - date.today()).days
                
                if days_remaining < 0:
                    status_color = "#6b7280"
                    status_bg = "#f3f4f6"
                    status_text = "✅ انتهى"
                elif days_remaining == 0:
                    status_color = "#ef4444"
                    status_bg = "#fef2f2"
                    status_text = "🔴 اليوم - لا تنسَ موعدك!"
                elif days_remaining == 1:
                    status_color = "#f59e0b"
                    status_bg = "#fffbeb"
                    status_text = "⏳ غداً"
                else:
                    status_color = "#10b981"
                    status_bg = "#ecfdf5"
                    status_text = f"⏳ بعد {days_remaining} يوم"
                
                with st.container():
                    st.markdown(f"""
                    <div style='background: {status_bg}; border-right: 5px solid {status_color}; 
                                padding: 20px; border-radius: 15px; margin: 15px 0; box-shadow: 0 2px 8px rgba(0,0,0,0.1);'>
                        <div style='display: flex; justify-content: space-between; align-items: center;'>
                            <div>
                                <div style='font-size: 24px; margin-bottom: 5px;'>🧑‍⚕️</div>
                                <div style='font-weight: bold; font-size: 18px; color: #1f2937;'>
                                    موعدك مع الأخصائي
                                </div>
                            </div>
                            <div style='background: {status_color}20; color: {status_color}; 
                                        padding: 8px 15px; border-radius: 20px; font-weight: bold; font-size: 14px;'>
                                {status_text}
                            </div>
                        </div>
                        <div style='margin-top: 15px; padding-top: 15px; border-top: 1px solid {status_color}30;'>
                            <div style='display: flex; gap: 30px; color: #4b5563;'>
                                <div><b>📅 التاريخ:</b> {_escape_html(a['date'])}</div>
                                <div><b>🕐 الوقت:</b> {_escape_html(a.get('time', 'غير محدد'))}</div>
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

# --- [3] المقاييس: تقييم مباشر من الأخصائي (اختياري) ---
elif role == "specialist" and menu == "specialist_metrics":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("# 📑 تطبيق المقاييس السريرية")
    st.caption("قييّم حالة العميل باستخدام المقاييس المعتمدة")
    st.markdown("</div>", unsafe_allow_html=True)
    
    patient_ids = [
        pid for pid, pdata in st.session_state.patients.items()
        if specialist_ref_matches(pdata.get("doctor"), st.session_state.uid)
    ]
    if not patient_ids:
        st.info("📭 لا يوجد عملاء مرتبطون بك حالياً.")
    else:
        col1, col2 = st.columns(2)
        with col1:
            selected_pid = st.selectbox("👤 اختر العميل:", patient_ids, format_func=lambda p: st.session_state.patients[p]["name"])
        with col2:
            m_choice = st.selectbox(
                "📊 اختر المقياس:",
                METRIC_KEYS,
                format_func=lambda k: METRIC_LABELS.get(k, k)
            )

        st.markdown("---")
        answer_values = []
        answer_map = {}
        st.markdown(f"### {m_choice}")
        st.caption("قييّم كل بند من 0 (أبداً) إلى 4 (دائماً)")

        for idx, q in enumerate(METRICS_DB[m_choice], start=1):
            question_label = f"{idx}. {q}"
            val = st.radio(question_label, [0, 1, 2, 3, 4], horizontal=True, key=f"{selected_pid}_{m_choice}_{idx}")
            answer_values.append(val)
            answer_map[q] = val

        score_info = calculate_metric_score(m_choice, answer_values)
        
        st.markdown("---")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("الدرجة", f"{score_info['corrected_score']}")
        with col2:
            st.metric("الحد الأقصى", f"{score_info['max_score']}")
        with col3:
            st.markdown(metric_interpretation_badge_html(score_info["interpretation"]), unsafe_allow_html=True)

        st.info(f"**التفسير:** {score_info['interpretation']}")

        if st.button("💾 حفظ النتيجة", use_container_width=True, key="save_specialist_metric"):
            metric_record = {
                "p_id": selected_pid,
                "p_name": st.session_state.patients[selected_pid]["name"],
                "metric": m_choice,
                "score": score_info["corrected_score"],
                "raw_score": score_info["raw_score"],
                "max_score": score_info["max_score"],
                "interpretation": score_info["interpretation"],
                "doctor": st.session_state.uid,
                "answers": answer_map,
                "submitted_by": "specialist",
                "time": datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            st.session_state.metric_results = _db_append_list_item("metric_results", metric_record)
            log_audit(
                "metric.saved_by_specialist",
                {
                    "patient_id": selected_pid,
                    "metric": m_choice,
                    "score": score_info["corrected_score"],
                    "interpretation": score_info["interpretation"]
                }
            )
            st.success("✅ تم حفظ النتيجة بنجاح!")
            st.balloons()
            
            if metric_severity_from_interpretation(score_info["interpretation"])[0] == "high":
                st.error("⚠️ تنبيه سريري: النتيجة ضمن نطاق مرتفع وتحتاج متابعة علاجية أقرب.")
            elif metric_severity_from_interpretation(score_info["interpretation"])[0] == "medium":
                st.warning("⚠️ تنبيه: النتيجة ضمن نطاق متوسط وتحتاج متابعة منتظمة.")

# --- [4] المريض: المقاييس ---
elif role == "patient" and menu == "patient_metrics":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("# 📈 المقاييس النفسية")
    st.caption("الإجابة على الأسئلة بصراحة تساعد الأخصائي على فهم حالتك بشكل أفضل")
    st.markdown("</div>", unsafe_allow_html=True)
    
    p_rec = st.session_state.patients.get(st.session_state.uid, {})
    assigned_doctor = p_rec.get("doctor", "غير محدد")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("🏥 الأخصائي المسؤول", specialist_display(assigned_doctor))
    
    st.markdown("---")
    m_choice = st.selectbox(
        "🔍 اختر المقياس الذي تريد حله:",
        METRIC_KEYS,
        format_func=lambda k: METRIC_LABELS.get(k, k),
        key="patient_metric_select"
    )
    
    st.markdown("**📝 دليل الدرجات:**")
    st.markdown("""
    <div class='metric-card'>
        <b>0 = أبداً</b> - لم يحدث هذا العرض إطلاقاً<br>
        <b>1 = نادراً</b> - حدث بشكل خفيف أو نادر<br>
        <b>2 = أحياناً</b> - حدث بدرجة متوسطة من وقت لآخر<br>
        <b>3 = غالباً</b> - حدث بشكل واضح ومتكرر<br>
        <b>4 = دائماً</b> - العرض مستمر أو شديد أغلب الوقت
    </div>
    """, unsafe_allow_html=True)

    answers = {}
    answer_values = []
    
    st.markdown("---")
    for idx, q in enumerate(METRICS_DB[m_choice], start=1):
        question_label = f"**{idx}. {q}**"
        val = st.radio(question_label, [0, 1, 2, 3, 4], horizontal=True, key=f"patient_metric_{st.session_state.uid}_{m_choice}_{idx}")
        answers[q] = val
        answer_values.append(val)

    score_info = calculate_metric_score(m_choice, answer_values)

    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("الدرجة المحققة", f"{score_info['corrected_score']}")
    with col2:
        st.metric("الحد الأقصى", f"{score_info['max_score']}")
    with col3:
        st.metric("النسبة المئوية", f"{(score_info['corrected_score']/score_info['max_score']*100):.0f}%")
    
    st.markdown(metric_interpretation_badge_html(score_info["interpretation"]), unsafe_allow_html=True)
    st.info(f"**التفسير:** {score_info['interpretation']}")

    if st.button("📨 إرسال المقياس للأخصائي", use_container_width=True, key="submit_metric"):
        metric_record = {
            "p_id": st.session_state.uid,
            "p_name": st.session_state.u_name,
            "metric": m_choice,
            "score": score_info["corrected_score"],
            "raw_score": score_info["raw_score"],
            "max_score": score_info["max_score"],
            "interpretation": score_info["interpretation"],
            "doctor": assigned_doctor,
            "answers": answers,
            "submitted_by": "patient",
            "time": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        st.session_state.metric_results = _db_append_list_item("metric_results", metric_record)
        log_audit(
            "metric.submitted_by_patient",
            {
                "patient_id": st.session_state.uid,
                "metric": m_choice,
                "score": score_info["corrected_score"],
                "raw_score": score_info["raw_score"],
                "interpretation": score_info["interpretation"]
            }
        )
        st.success("✅ تم إرسال المقياس للأخصائي بنجاح!")
        st.balloons()

    st.markdown("---")
    st.markdown("### 📋 سجل المقاييس المرسلة")
    my_sent_results = [r for r in st.session_state.metric_results if r.get("p_id") == st.session_state.uid]
    if not my_sent_results:
        st.info("📭 لم ترسل أي مقاييس بعد.")
    else:
        for r in reversed(my_sent_results[:10]):
            sender_type = "أنت" if r.get("submitted_by") == "patient" else "الأخصائي"
            st.markdown(f"""
            <div class='metric-card'>
                <h4>{r['metric']}</h4>
                <p><b>الدرجة:</b> {r['score']} / {r['max_score']}</p>
                <p><b>التفسير:</b> {r['interpretation']}</p>
                <small>📤 المرسل: {sender_type} | 📅 {r['time']}</small>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

# --- [5] الأخصائي: صندوق الوارد ---
elif role == "specialist" and menu == "specialist_inbox":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("# 📩 الرسائل والواجبات المستلمة")
    st.caption("مراجعة إجابات المرضى ونتائج المقاييس")
    st.markdown("</div>", unsafe_allow_html=True)
    
    # الحصول على قائمة عملاء المختص
    my_patient_ids = [pid for pid, pdata in st.session_state.patients.items()
                      if specialist_ref_matches(pdata.get("doctor"), st.session_state.uid)]
    
    # قائمة العملاء للاختيار
    all_patients_option = "👤 جميع العملاء"
    patient_options = {all_patients_option: None}
    for pid in my_patient_ids:
        pdata = st.session_state.patients[pid]
        label = f"{pdata['name']} (كود: {pid})"
        patient_options[label] = pid
    
    # اختيار العميل
    selected_patient_label = st.selectbox(
        "🔍 اختر العميل لعرض إجاباته:",
        list(patient_options.keys()),
        key="inbox_patient_filter"
    )
    selected_patient_id = patient_options[selected_patient_label]
    
    # تصفية الإجابات حسب العميل المختار
    if selected_patient_id:
        my_msgs = [
            m for m in st.session_state.submissions
            if m.get("p_id") == selected_patient_id and m.get("type", "daily_homework") == "daily_homework"
        ]
        my_game_stage_msgs = [
            m for m in st.session_state.submissions
            if m.get("p_id") == selected_patient_id and m.get("type") == "game_stage_answer"
        ]
        my_metric_msgs = [
            m for m in st.session_state.metric_results
            if m.get("p_id") == selected_patient_id and m.get("submitted_by") == "patient"
        ]
        st.info(f"📋 عرض إجابات العميل: {st.session_state.patients[selected_patient_id]['name']}")
    else:
        # عرض جميع الإجابات
        my_msgs = [
            m for m in st.session_state.submissions
            if specialist_ref_matches(m.get("doc"), st.session_state.uid) and m.get("type", "daily_homework") == "daily_homework"
        ]
        my_game_stage_msgs = [
            m for m in st.session_state.submissions
            if specialist_ref_matches(m.get("doc"), st.session_state.uid) and m.get("type") == "game_stage_answer"
        ]
        my_metric_msgs = [
            m for m in st.session_state.metric_results
            if specialist_ref_matches(m.get("doctor"), st.session_state.uid) and m.get("submitted_by") == "patient"
        ]
    
    st.markdown("---")
    
    tab1, tab2, tab3 = st.tabs([
        f"📝 الواجبات ({len(my_msgs)})",
        f"🎮 المراحل ({len(my_game_stage_msgs)})",
        f"📈 المقاييس ({len(my_metric_msgs)})"
    ])
    
    with tab1:
        if not my_msgs:
            st.info("📭 لم تستقبل أي واجبات بعد.")
        else:
            for m in reversed(my_msgs):
                week_label = m.get("week", m.get("sess", "غير محدد"))
                day_label = m.get("day", "غير محدد")
                question_label = m.get("question", "لا يوجد نص سؤال محفوظ.")
                st.markdown(f"""
                <div class='metric-card'>
                    <h4>👤 {_escape_html(m.get('p_name', 'مريض'))}</h4>
                    <p><b>الأسبوع:</b> {_escape_html(week_label)} | <b>اليوم:</b> {_escape_html(day_label)}</p>
                    <p><b>❓ السؤال:</b> {_escape_html(question_label)}</p>
                    <p><b>💭 الإجابة:</b></p>
                    <p style='background: #f3f4f6; padding: 12px; border-radius: 8px;'>{_escape_html(m.get('text', ''))}</p>
                    <small>⏰ {_escape_html(m.get('time', ''))}</small>
                </div>
                """, unsafe_allow_html=True)
    
    with tab2:
        if not my_game_stage_msgs:
            st.info("📭 لم تستقبل أي مهام أسبوعية بعد.")
        else:
            clear_label = f"🗑️ مسح نتائج {st.session_state.patients[selected_patient_id]['name']}" if selected_patient_id else "🗑️ مسح كل نتائج المراحل"
            if st.button(clear_label, key="clear_game_results"):
                if selected_patient_id:
                    # مسح إجابات عميل محدد فقط
                    st.session_state.submissions = [
                        m for m in st.session_state.submissions
                        if not (m.get("p_id") == selected_patient_id and m.get("type") == "game_stage_answer")
                    ]
                else:
                    # مسح جميع إجابات المختص
                    st.session_state.submissions = [
                        m for m in st.session_state.submissions
                        if not (specialist_ref_matches(m.get("doc"), st.session_state.uid) and m.get("type") == "game_stage_answer")
                    ]
                log_audit("game_results.cleared", {"specialist_id": st.session_state.uid, "patient_id": selected_patient_id})
                save_data()
                st.success("✅ تم مسح النتائج بنجاح.")
                st.rerun()
            
            for g in reversed(my_game_stage_msgs):
                st.markdown(f"""
                <div class='metric-card'>
                    <h4>👤 {_escape_html(g.get('p_name', 'مريض'))} | 🎮 {_escape_html(g.get('stage_title', ''))}</h4>
                    <p><b>📅 التاريخ:</b> {_escape_html(g.get('date', ''))}</p>
                    <p><b>📝 التمرين:</b></p>
                    <p style='background: #f3f4f6; padding: 12px; border-radius: 8px;'>{_escape_html(g.get('text', ''))}</p>
                    <small>⏰ {_escape_html(g.get('time', ''))}</small>
                </div>
                """, unsafe_allow_html=True)
    
    with tab3:
        if not my_metric_msgs:
            st.info("📭 لم يرسل أي مرضى مقاييس بعد.")
        else:
            for mr in reversed(my_metric_msgs):
                interpretation = mr.get('interpretation', 'غير متوفر')
                st.markdown(f"""
                <div class='metric-card'>
                    <h4>👤 {_escape_html(mr.get('p_name', 'مريض'))} | 📊 {_escape_html(mr.get('metric', ''))}</h4>
                    <p><b>الدرجة:</b> {_escape_html(str(mr.get('score', 0)))} / {_escape_html(str(mr.get('max_score', 40)))}</p>
                    <p><b>التفسير:</b> {_escape_html(interpretation)}</p>
                    <p>{metric_interpretation_badge_html(interpretation)}</p>
                    <small>⏰ {_escape_html(mr.get('time', ''))}</small>
                </div>
                """, unsafe_allow_html=True)

# --- [6] واجهة المدير (Admin) ---
elif role == "admin":
    if menu == "admin_specialists":
        st.header("🔑 إدارة حسابات طاقم العمل")
        with st.form("new_doc"):
            d_name = st.text_input("اسم الأخصائي")
            d_user = st.text_input("كود المستخدم")
            d_pass = st.text_input("كلمة المرور")
            if st.form_submit_button("إضافة أخصائي"):
                cleaned_name = clean_display_name(d_name)
                cleaned_user = clean_user_code(d_user)
                if not cleaned_name or not cleaned_user or not d_pass.strip():
                    st.error("يرجى إكمال جميع البيانات.")
                elif len(cleaned_name) < 2:
                    st.error("اسم الأخصائي قصير جداً.")
                elif cleaned_user in st.session_state.users:
                    st.error("هذا الكود مستخدم مسبقاً.")
                elif len(d_pass) < 6:
                    st.error("كلمة المرور يجب أن تكون 6 أحرف على الأقل.")
                else:
                    st.session_state.users[cleaned_user] = {
                        "role": "specialist",
                        "name": cleaned_name,
                        "active": False,
                        "language": "العربية",
                        "paid": False
                    }
                    _set_user_password(st.session_state.users[cleaned_user], d_pass)
                    log_audit("specialist.created", {"specialist_id": cleaned_user, "specialist_name": cleaned_name})
                    save_data()
                    st.success(f"تم إضافة {cleaned_name} كحساب غير مفعل حتى الدفع.")

        st.divider()
        st.subheader("إدارة حسابات الأخصائيين (الدفع/التفعيل/الحذف)")
        specialist_ids = [uid for uid, u in st.session_state.users.items() if u.get("role") == "specialist"]
        if not specialist_ids:
            st.info("لا يوجد أخصائيون حالياً.")
        else:
            for sid in specialist_ids:
                s_data = st.session_state.users[sid]
                paid_status = "✅ مدفوع" if s_data.get("paid", False) else "💳 غير مدفوع"
                active_status = "✅ مفعّل" if s_data.get("active", True) else "⛔ معطّل"
                st.markdown("<div class='card'>", unsafe_allow_html=True)
                st.write(f"**{s_data.get('name', sid)}** (كود: {sid})")
                st.caption(f"الحالة المالية: {paid_status} | حالة الحساب: {active_status}")

                c_pay, c_active, c_delete = st.columns(3)
                if c_pay.button("تأكيد الدفع", key=f"mark_paid_{sid}", use_container_width=True):
                    st.session_state.users[sid]["paid"] = True
                    st.session_state.users[sid]["active"] = True
                    log_audit("specialist.payment_confirmed", {"specialist_id": sid})
                    save_data()
                    st.success(f"تم تأكيد الدفع وتفعيل حساب {s_data.get('name', sid)}.")
                    st.rerun()

                active_btn_label = "تعطيل الحساب" if s_data.get("active", True) else "تفعيل الحساب"
                if c_active.button(active_btn_label, key=f"toggle_active_{sid}", use_container_width=True):
                    st.session_state.users[sid]["active"] = not s_data.get("active", True)
                    log_audit("specialist.active_toggled", {"specialist_id": sid, "active": st.session_state.users[sid]["active"]})
                    save_data()
                    st.success("تم تحديث حالة الحساب.")
                    st.rerun()

                if c_delete.button("🗑️ حذف الحساب", key=f"delete_specialist_{sid}", use_container_width=True):
                    st.session_state.users.pop(sid, None)
                    for pid, pdata in st.session_state.patients.items():
                        if specialist_ref_matches(pdata.get("doctor"), sid):
                            st.session_state.patients[pid]["doctor"] = "غير محدد"
                    st.session_state.appointments = [a for a in st.session_state.appointments if not specialist_ref_matches(a.get("doc"), sid)]
                    st.session_state.submissions = [m for m in st.session_state.submissions if not specialist_ref_matches(m.get("doc"), sid)]
                    st.session_state.metric_results = [r for r in st.session_state.metric_results if not specialist_ref_matches(r.get("doctor"), sid)]
                    log_audit("specialist.deleted", {"specialist_id": sid, "specialist_name": s_data.get("name", sid)})
                    save_data()
                    st.warning(f"تم حذف حساب {s_data.get('name', sid)}.")
                    st.rerun()
                
                st.markdown("</div>", unsafe_allow_html=True)
    
    elif menu == "admin_stats":
        st.header("📊 ملخص الأخصائيين")
        
        st.write("**قائمة الأخصائيين:**")
        specialists = [u for u in st.session_state.users.values() if u.get("role") == "specialist"]
        if not specialists:
            st.info("لا يوجد أخصائيون مسجلون.")
        else:
            for spec in specialists:
                paid = "💰 مدفوع" if spec.get("paid") else "⏳ معلق"
                active = "✅ نشط" if spec.get("active") else "⛔ معطّل"
                st.write(f"{spec['name']} - {paid} | {active}")

# --- [7] المجتمع الاجتماعي للمرضى ---
elif role == "patient" and menu == "support_circle":
    # Get patient's specialist
    patient_data = st.session_state.patients.get(st.session_state.uid, {})
    my_specialist = patient_data.get("doctor", "غير محدد")
    my_specialist_name = specialist_display(my_specialist) if my_specialist != "غير محدد" else "غير محدد"
    
    st.markdown("<div class='card' style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 15px;'>", unsafe_allow_html=True)
    st.markdown("# 👥 دائرة الدعم")
    st.caption(f"مجتمع آمن وخاص مع زملاء الرحلة | الأخصائي: {my_specialist_name}")
    st.markdown("</div>", unsafe_allow_html=True)
    
    # تهيئة بيانات المجتمع إذا لم تكن موجودة
    if "community_posts" not in st.session_state:
        st.session_state.community_posts = []
    
    # Filter posts for this specialist's patients only
    specialist_posts = [
        p for p in st.session_state.community_posts
        if p.get("specialist_id") == my_specialist or p.get("specialist_id") == "غير محدد"
    ]
    
    # Tabs for different views
    tab_feed, tab_new_post, tab_my_posts = st.tabs(["📰 منشورات الزملاء", "✍️ نشر جديد", "📝 منشوراتي"])
    
    with tab_new_post:
        st.markdown("### ✍️ نشر محتوى جديد")
        
        with st.form("new_post_form"):
            post_content = st.text_area(
                "📝 اكتب منشورك هنا:",
                height=150,
                placeholder="شارك تجربتك، اطرح سؤالاً، أو حفز غيرك...",
                key="post_content_input"
            )
            
            # Image upload option
            uploaded_image = st.file_uploader(
                "📷 إرفاق صورة (اختياري):",
                type=["png", "jpg", "jpeg"],
                key="post_image_upload"
            )
            
            col1, col2 = st.columns(2)
            with col1:
                post_anonymous = st.checkbox("🕵️ نشر بشكل مجهول", value=False, key="post_anonymous")
            with col2:
                allow_comments = st.checkbox("💬 السماح بالتعليقات", value=True, key="allow_comments")
            
            submitted = st.form_submit_button("📤 نشر", use_container_width=True, type="primary")
            
            if submitted:
                if not post_content.strip():
                    st.error("❌ يرجى كتابة محتوى المنشور")
                else:
                    # Process image if uploaded
                    image_data = None
                    if uploaded_image:
                        import base64
                        image_data = base64.b64encode(uploaded_image.read()).decode()
                    
                    # Create new post
                    new_post = {
                        "id": f"post_{datetime.now().strftime('%Y%m%d%H%M%S')}_{st.session_state.uid}",
                        "author_id": st.session_state.uid,
                        "author_name": st.session_state.u_name if not post_anonymous else "مجهول",
                        "content": post_content.strip(),
                        "image": image_data,
                        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
                        "likes": [],
                        "comments": [],
                        "allow_comments": allow_comments,
                        "specialist_id": my_specialist
                    }
                    
                    st.session_state.community_posts.insert(0, new_post)
                    save_data()
                    log_audit("community.post_created", {"post_id": new_post["id"]})
                    st.success("✅ تم نشر المنشور بنجاح!")
                    st.balloons()
    
    with tab_feed:
        st.markdown("### 📰 آخر المنشورات")
        
        if not st.session_state.community_posts:
            st.info("📭 لا توجد منشورات بعد. كن أول من يشارك! 💚")
        else:
            for post in st.session_state.community_posts[:20]:  # Show last 20 posts
                with st.container():
                    # Post header
                    col1, col2 = st.columns([1, 6])
                    with col1:
                        st.markdown("👤" if post["author_name"] != "مجهول" else "🕵️")
                    with col2:
                        st.markdown(f"**{post['author_name']}**<br><small>{post['created_at']}</small>", unsafe_allow_html=True)
                    
                    # Post content
                    st.markdown(f"<div style='padding: 15px; background: #f8f9fa; border-radius: 10px; margin: 10px 0;'>{post['content']}</div>", unsafe_allow_html=True)
                    
                    # Display image if exists
                    if post.get("image"):
                        import base64
                        st.image(f"data:image/png;base64,{post['image']}", use_container_width=True)
                    
                    # Actions
                    col_like, col_comment, col_delete = st.columns([1, 1, 4])
                    
                    with col_like:
                        liked = st.session_state.uid in post.get("likes", [])
                        like_btn_label = f"❤️ {len(post.get('likes', []))}" if liked else f"🤍 {len(post.get('likes', []))}"
                        if st.button(like_btn_label, key=f"like_{post['id']}"):
                            if liked:
                                post["likes"].remove(st.session_state.uid)
                            else:
                                post["likes"].append(st.session_state.uid)
                            save_data()
                            st.rerun()
                    
                    with col_comment:
                        if post.get("allow_comments", True):
                            comment_count = len(post.get("comments", []))
                            if st.button(f"💬 {comment_count}", key=f"comment_btn_{post['id']}"):
                                st.session_state[f"show_comments_{post['id']}"] = True
                                st.rerun()
                    
                    with col_delete:
                        if post["author_id"] == st.session_state.uid or role in ["admin", "specialist"]:
                            if st.button("🗑️ حذف", key=f"del_post_{post['id']}", type="secondary"):
                                st.session_state.community_posts = [p for p in st.session_state.community_posts if p["id"] != post["id"]]
                                save_data()
                                log_audit("community.post_deleted", {"post_id": post["id"]})
                                st.success("✅ تم حذف المنشور")
                                st.rerun()
                    
                    # Comments section
                    if st.session_state.get(f"show_comments_{post['id']}", False) and post.get("allow_comments", True):
                        st.markdown("---")
                        st.markdown("#### 💬 التعليقات")
                        
                        # Show existing comments
                        for comment in post.get("comments", []):
                            with st.container():
                                st.markdown(f"**{comment['author_name']}**: {comment['content']}<br><small>{comment['created_at']}</small>", unsafe_allow_html=True)
                        
                        # Add new comment
                        with st.form(f"comment_form_{post['id']}"):
                            comment_text = st.text_input("💬 أضف تعليقاً...", key=f"comment_input_{post['id']}")
                            col1, col2 = st.columns([4, 1])
                            with col1:
                                comment_anonymous = st.checkbox("🕵️ مجهول", key=f"anon_comment_{post['id']}")
                            with col2:
                                if st.form_submit_button("📤 إرسال"):
                                    if comment_text.strip():
                                        new_comment = {
                                            "author_id": st.session_state.uid,
                                            "author_name": st.session_state.u_name if not comment_anonymous else "مجهول",
                                            "content": comment_text.strip(),
                                            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
                                        }
                                        post["comments"].append(new_comment)
                                        save_data()
                                        log_audit("community.comment_added", {"post_id": post["id"]})
                                        st.rerun()
                        
                        if st.button("إخفاء التعليقات", key=f"hide_comments_{post['id']}"):
                            st.session_state[f"show_comments_{post['id']}"] = False
                            st.rerun()
                    
                    st.markdown("---")
    
    with tab_my_posts:
        st.markdown("### 📝 منشوراتي")
        
        my_posts = [p for p in st.session_state.community_posts if p["author_id"] == st.session_state.uid]
        
        if not my_posts:
            st.info("📭 لم تنشر أي محتوى بعد. شارك تجربتك مع المجتمع! 💚")
        else:
            for post in my_posts:
                with st.container():
                    st.markdown(f"<small>{post['created_at']}</small>", unsafe_allow_html=True)
                    st.markdown(f"<div style='padding: 15px; background: #f8f9fa; border-radius: 10px; margin: 10px 0;'>{post['content']}</div>", unsafe_allow_html=True)
                    
                    if post.get("image"):
                        import base64
                        st.image(f"data:image/png;base64,{post['image']}", use_container_width=True)
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.markdown(f"❤️ {len(post.get('likes', []))}")
                    with col2:
                        st.markdown(f"💬 {len(post.get('comments', []))}")
                    with col3:
                        if st.button("🗑️ حذف", key=f"my_del_{post['id']}"):
                            st.session_state.community_posts = [p for p in st.session_state.community_posts if p["id"] != post["id"]]
                            save_data()
                            st.rerun()
                    
                    st.markdown("---")