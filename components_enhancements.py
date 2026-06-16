"""
تحسينات المكونات والحاويات
Components and Containers Enhancements
"""

import streamlit as st


def render_info_card(title, value, subtitle="", icon="📊", color="#0B5364"):
    """عرض بطاقة معلومات"""
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, white 0%, rgba(248, 250, 251, 0.5) 100%);
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 2px 12px rgba(11, 83, 100, 0.08);
        border-left: 4px solid {color};
        transition: all 0.3s ease;
    ">
        <div style="display: flex; align-items: flex-start; gap: 12px;">
            <div style="font-size: 2rem;">{icon}</div>
            <div style="flex: 1;">
                <div style="font-size: 0.9rem; color: #999; font-weight: 600; margin-bottom: 4px;">{title}</div>
                <div style="font-size: 1.8rem; font-weight: 800; color: {color};">{value}</div>
                {f'<div style="font-size: 0.85rem; color: #666; margin-top: 6px;">{subtitle}</div>' if subtitle else ''}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_section_header(title, description="", icon=""):
    """عرض رأس القسم"""
    st.markdown(f"""
    <div style="margin-bottom: 24px;">
        <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 8px;">
            {f'<span style="font-size: 2rem;">{icon}</span>' if icon else ''}
            <h2 style="margin: 0; color: #0B5364; font-size: 1.8rem; font-weight: 800;">{title}</h2>
        </div>
        {f'<p style="margin: 0; color: #666; font-size: 1rem;">{description}</p>' if description else ''}
        <div style="height: 3px; background: linear-gradient(90deg, #0B5364 0%, #147A8F 50%, transparent 100%); border-radius: 2px; margin-top: 12px;"></div>
    </div>
    """, unsafe_allow_html=True)


def render_two_column_layout():
    """إنشاء تخطيط عمودين"""
    col1, col2 = st.columns(2)
    return col1, col2


def render_three_column_layout():
    """إنشاء تخطيط ثلاثة أعمدة"""
    col1, col2, col3 = st.columns(3)
    return col1, col2, col3


def render_content_box(content, title="", background_color="#ffffff", border_color="#D0ECF4"):
    """عرض صندوق محتوى"""
    st.markdown(f"""
    <div style="
        background: {background_color};
        border-radius: 12px;
        border: 1px solid {border_color};
        padding: 20px;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.05);
    ">
        {f'<h3 style="margin: 0 0 16px 0; color: #0B5364; font-weight: 700;">{title}</h3>' if title else ''}
        <div style="color: #333; line-height: 1.6;">
            {content}
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_success_box(title, description, icon="✅"):
    """عرض صندوق نجاح"""
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, rgba(34, 197, 94, 0.05) 0%, rgba(34, 197, 94, 0.02) 100%);
        border-radius: 12px;
        border-left: 4px solid #22C55E;
        padding: 20px;
        box-shadow: 0 2px 12px rgba(34, 197, 94, 0.1);
    ">
        <div style="display: flex; gap: 12px;">
            <div style="font-size: 1.5rem; flex-shrink: 0;">{icon}</div>
            <div>
                <h4 style="margin: 0 0 6px 0; color: #22C55E; font-weight: 700;">{title}</h4>
                <p style="margin: 0; color: #666; font-size: 0.95rem; line-height: 1.5;">{description}</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_error_box(title, description, icon="❌"):
    """عرض صندوق خطأ"""
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.05) 0%, rgba(239, 68, 68, 0.02) 100%);
        border-radius: 12px;
        border-left: 4px solid #EF4444;
        padding: 20px;
        box-shadow: 0 2px 12px rgba(239, 68, 68, 0.1);
    ">
        <div style="display: flex; gap: 12px;">
            <div style="font-size: 1.5rem; flex-shrink: 0;">{icon}</div>
            <div>
                <h4 style="margin: 0 0 6px 0; color: #EF4444; font-weight: 700;">{title}</h4>
                <p style="margin: 0; color: #666; font-size: 0.95rem; line-height: 1.5;">{description}</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_warning_box(title, description, icon="⚠️"):
    """عرض صندوق تحذير"""
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.05) 0%, rgba(245, 158, 11, 0.02) 100%);
        border-radius: 12px;
        border-left: 4px solid #F59E0B;
        padding: 20px;
        box-shadow: 0 2px 12px rgba(245, 158, 11, 0.1);
    ">
        <div style="display: flex; gap: 12px;">
            <div style="font-size: 1.5rem; flex-shrink: 0;">{icon}</div>
            <div>
                <h4 style="margin: 0 0 6px 0; color: #F59E0B; font-weight: 700;">{title}</h4>
                <p style="margin: 0; color: #666; font-size: 0.95rem; line-height: 1.5;">{description}</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_divider(style="solid"):
    """عرض فاصل"""
    if style == "gradient":
        st.markdown("""
        <div style="
            height: 2px;
            background: linear-gradient(90deg, transparent, #0B5364, transparent);
            margin: 24px 0;
            border-radius: 1px;
        "></div>
        """, unsafe_allow_html=True)
    elif style == "dashed":
        st.markdown("""
        <div style="
            height: 1px;
            border-top: 2px dashed #D0ECF4;
            margin: 24px 0;
        "></div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="
            height: 1px;
            background: #D0ECF4;
            margin: 24px 0;
        "></div>
        """, unsafe_allow_html=True)


def render_feature_list(features):
    """عرض قائمة الميزات"""
    html_content = '<div style="display: flex; flex-direction: column; gap: 12px;">'
    
    for feature in features:
        icon = feature.get('icon', '✓')
        title = feature.get('title', '')
        description = feature.get('description', '')
        
        html_content += f"""
        <div style="
            display: flex;
            gap: 12px;
            padding: 12px;
            background: rgba(11, 83, 100, 0.03);
            border-radius: 8px;
            border-left: 3px solid #0B5364;
        ">
            <div style="font-size: 1.2rem; flex-shrink: 0;">{icon}</div>
            <div>
                <div style="font-weight: 700; color: #0B5364; margin-bottom: 2px;">{title}</div>
                {f'<div style="font-size: 0.9rem; color: #666;">{description}</div>' if description else ''}
            </div>
        </div>
        """
    
    html_content += '</div>'
    st.markdown(html_content, unsafe_allow_html=True)


def render_button_group(buttons):
    """عرض مجموعة أزرار"""
    col1, col2, col3 = st.columns(len(buttons))
    
    for idx, button in enumerate(buttons):
        with [col1, col2, col3][idx % 3]:
            if st.button(button['label'], key=button.get('key', idx)):
                if 'callback' in button:
                    button['callback']()


def render_stats_row(stats):
    """عرض صف الإحصائيات"""
    cols = st.columns(len(stats))
    
    for col, stat in zip(cols, stats):
        with col:
            render_info_card(
                title=stat['title'],
                value=stat['value'],
                subtitle=stat.get('subtitle', ''),
                icon=stat.get('icon', '📊'),
                color=stat.get('color', '#0B5364')
            )
