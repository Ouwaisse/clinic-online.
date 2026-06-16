"""
تحسينات الإشعارات والتنبيهات
Notifications and Alerts Enhancements
"""

import streamlit as st


def show_success_message(title, description="", icon="✅"):
    """عرض رسالة نجاح محسّنة"""
    st.markdown(f"""
    <div style="
        background: linear-gradient(90deg, rgba(34, 197, 94, 0.05), white);
        border-right: 4px solid #22C55E;
        border-radius: 10px;
        padding: 16px 20px;
        margin: 12px 0;
        box-shadow: 0 2px 12px rgba(34, 197, 94, 0.15);
        animation: slideInDown 0.4s ease-out;
    ">
        <div style="display: flex; align-items: flex-start; gap: 12px;">
            <span style="font-size: 1.5rem; margin-top: 2px;">{icon}</span>
            <div>
                <div style="font-weight: 700; color: #22C55E; margin-bottom: 4px;">{title}</div>
                {f'<div style="color: #666; font-size: 0.95rem; line-height: 1.5;">{description}</div>' if description else ''}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def show_error_message(title, description="", icon="❌"):
    """عرض رسالة خطأ محسّنة"""
    st.markdown(f"""
    <div style="
        background: linear-gradient(90deg, rgba(239, 68, 68, 0.05), white);
        border-right: 4px solid #EF4444;
        border-radius: 10px;
        padding: 16px 20px;
        margin: 12px 0;
        box-shadow: 0 2px 12px rgba(239, 68, 68, 0.15);
        animation: slideInDown 0.4s ease-out;
    ">
        <div style="display: flex; align-items: flex-start; gap: 12px;">
            <span style="font-size: 1.5rem; margin-top: 2px;">{icon}</span>
            <div>
                <div style="font-weight: 700; color: #EF4444; margin-bottom: 4px;">{title}</div>
                {f'<div style="color: #666; font-size: 0.95rem; line-height: 1.5;">{description}</div>' if description else ''}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def show_warning_message(title, description="", icon="⚠️"):
    """عرض رسالة تحذير محسّنة"""
    st.markdown(f"""
    <div style="
        background: linear-gradient(90deg, rgba(245, 158, 11, 0.05), white);
        border-right: 4px solid #F59E0B;
        border-radius: 10px;
        padding: 16px 20px;
        margin: 12px 0;
        box-shadow: 0 2px 12px rgba(245, 158, 11, 0.15);
        animation: slideInDown 0.4s ease-out;
    ">
        <div style="display: flex; align-items: flex-start; gap: 12px;">
            <span style="font-size: 1.5rem; margin-top: 2px;">{icon}</span>
            <div>
                <div style="font-weight: 700; color: #F59E0B; margin-bottom: 4px;">{title}</div>
                {f'<div style="color: #666; font-size: 0.95rem; line-height: 1.5;">{description}</div>' if description else ''}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def show_info_message(title, description="", icon="ℹ️"):
    """عرض رسالة معلومات محسّنة"""
    st.markdown(f"""
    <div style="
        background: linear-gradient(90deg, rgba(59, 130, 246, 0.05), white);
        border-right: 4px solid #3B82F6;
        border-radius: 10px;
        padding: 16px 20px;
        margin: 12px 0;
        box-shadow: 0 2px 12px rgba(59, 130, 246, 0.15);
        animation: slideInDown 0.4s ease-out;
    ">
        <div style="display: flex; align-items: flex-start; gap: 12px;">
            <span style="font-size: 1.5rem; margin-top: 2px;">{icon}</span>
            <div>
                <div style="font-weight: 700; color: #3B82F6; margin-bottom: 4px;">{title}</div>
                {f'<div style="color: #666; font-size: 0.95rem; line-height: 1.5;">{description}</div>' if description else ''}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def show_badge(text, color="primary", size="md"):
    """عرض شارة"""
    color_map = {
        "primary": {"bg": "rgba(11, 83, 100, 0.1)", "text": "#0B5364"},
        "success": {"bg": "rgba(34, 197, 94, 0.1)", "text": "#22C55E"},
        "warning": {"bg": "rgba(245, 158, 11, 0.1)", "text": "#F59E0B"},
        "danger": {"bg": "rgba(239, 68, 68, 0.1)", "text": "#EF4444"},
        "info": {"bg": "rgba(59, 130, 246, 0.1)", "text": "#3B82F6"},
    }
    
    size_map = {
        "sm": {"padding": "4px 8px", "font": "0.75rem"},
        "md": {"padding": "6px 12px", "font": "0.875rem"},
        "lg": {"padding": "8px 16px", "font": "1rem"},
    }
    
    colors = color_map.get(color, color_map["primary"])
    sizes = size_map.get(size, size_map["md"])
    
    st.markdown(f"""
    <span style="
        display: inline-block;
        background: {colors['bg']};
        color: {colors['text']};
        padding: {sizes['padding']};
        border-radius: 20px;
        font-weight: 600;
        font-size: {sizes['font']};
    ">{text}</span>
    """, unsafe_allow_html=True)


def show_loading_spinner(message="جاري التحميل..."):
    """عرض مؤشر التحميل"""
    st.markdown(f"""
    <div style="text-align: center; padding: 30px;">
        <div style="
            display: inline-block;
            width: 50px;
            height: 50px;
            border: 4px solid rgba(11, 83, 100, 0.2);
            border-top-color: #0B5364;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        "></div>
        <p style="
            margin-top: 16px;
            font-weight: 600;
            color: #0B5364;
            font-size: 1.1rem;
        ">{message}</p>
    </div>
    
    <style>
    @keyframes spin {{
        to {{ transform: rotate(360deg); }}
    }}
    </style>
    """, unsafe_allow_html=True)


def show_empty_state(title, description="", icon="📭", action_text="", action_url=""):
    """عرض حالة فارغة"""
    action_html = ""
    if action_text and action_url:
        action_html = f"""
        <a href="{action_url}" style="
            display: inline-block;
            background: linear-gradient(135deg, #0B5364 0%, #147A8F 100%);
            color: white;
            padding: 10px 24px;
            border-radius: 8px;
            text-decoration: none;
            font-weight: 600;
            margin-top: 16px;
            transition: all 0.3s ease;
        ">{action_text}</a>
        """
    
    st.markdown(f"""
    <div style="
        text-align: center;
        padding: 60px 20px;
        color: #999;
    ">
        <div style="font-size: 4rem; margin-bottom: 16px; opacity: 0.5;">{icon}</div>
        <h3 style="color: #666; margin-bottom: 12px; font-size: 1.3rem;">{title}</h3>
        <p style="margin-bottom: 24px; font-size: 1.05rem; color: #999;">{description}</p>
        {action_html}
    </div>
    """, unsafe_allow_html=True)
