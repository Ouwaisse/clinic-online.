"""
تحسينات الرسوم البيانية والمخططات
Charts and Graphs Enhancements
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta

def create_modern_gauge(value, max_value, title, color="#0B5364"):
    """إنشاء مقياس حديث"""
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': title, 'font': {'size': 20}},
        gauge={
            'axis': {'range': [0, max_value], 'tickwidth': 2, 'tickcolor': color},
            'bar': {'color': color},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': color,
            'steps': [
                {'range': [0, max_value * 0.25], 'color': "rgba(239, 68, 68, 0.1)"},
                {'range': [max_value * 0.25, max_value * 0.5], 'color': "rgba(245, 158, 11, 0.1)"},
                {'range': [max_value * 0.5, max_value * 0.75], 'color': "rgba(34, 197, 94, 0.1)"},
                {'range': [max_value * 0.75, max_value], 'color': "rgba(34, 197, 94, 0.2)"}
            ],
            'threshold': {
                'line': {'color': color, 'width': 4},
                'thickness': 0.75,
                'value': max_value
            }
        },
        number={'font': {'size': 32, 'color': color}}
    ))
    
    fig.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="Cairo, sans-serif", size=14),
        margin=dict(l=20, r=20, t=80, b=20),
        height=320
    )
    
    return fig


def create_progress_chart(data, title="التقدم"):
    """إنشاء مخطط التقدم"""
    fig = go.Figure()
    
    for item in data:
        fig.add_trace(go.Bar(
            y=[item['label']],
            x=[item['value']],
            orientation='h',
            marker=dict(
                color=item.get('color', '#0B5364'),
                line=dict(color='rgba(0,0,0,0)', width=0)
            ),
            text=f"{item['value']}%",
            textposition='auto',
            hovertemplate='<b>%{y}</b><br>%{x}%<extra></extra>',
            name=item['label']
        ))
    
    fig.update_layout(
        barmode='h',
        title=dict(text=title, font=dict(size=20)),
        xaxis_title="النسبة المئوية",
        yaxis_title="",
        template="plotly_white",
        height=len(data) * 60 + 100,
        font=dict(family="Cairo, sans-serif"),
        hovermode='closest',
        xaxis=dict(range=[0, 100]),
        showlegend=False,
        margin=dict(l=150, r=50, t=80, b=50)
    )
    
    return fig


def create_line_chart(df, x_col, y_col, title="", color="#0B5364"):
    """إنشاء مخطط خطي"""
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df[x_col],
        y=df[y_col],
        fill='tozeroy',
        fillcolor=f'rgba(11, 83, 100, 0.2)',
        line=dict(color=color, width=3),
        marker=dict(size=8, color=color),
        hovertemplate='<b>%{x}</b><br>القيمة: %{y}<extra></extra>'
    ))
    
    fig.update_layout(
        title=dict(text=title, font=dict(size=18)),
        xaxis_title="التاريخ",
        yaxis_title="القيمة",
        template="plotly_white",
        height=400,
        font=dict(family="Cairo, sans-serif"),
        hovermode='x unified',
        margin=dict(l=50, r=50, t=80, b=50)
    )
    
    return fig


def create_pie_chart(labels, values, title="", colors=None):
    """إنشاء مخطط بياني دائري"""
    if colors is None:
        colors = [
            '#0B5364', '#147A8F', '#22C55E',
            '#F59E0B', '#EF4444', '#3B82F6'
        ]
    
    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        marker=dict(colors=colors),
        hovertemplate='<b>%{label}</b><br>العدد: %{value}<br>النسبة: %{percent}<extra></extra>',
        textposition='inside',
        textinfo='percent+label'
    )])
    
    fig.update_layout(
        title=dict(text=title, font=dict(size=18)),
        template="plotly_white",
        height=400,
        font=dict(family="Cairo, sans-serif"),
        margin=dict(l=50, r=50, t=80, b=50)
    )
    
    return fig


def create_bar_chart(df, x_col, y_col, title="", color="#0B5364"):
    """إنشاء مخطط أعمدة"""
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=df[x_col],
        y=df[y_col],
        marker=dict(
            color=color,
            line=dict(color=color, width=2)
        ),
        hovertemplate='<b>%{x}</b><br>القيمة: %{y}<extra></extra>'
    ))
    
    fig.update_layout(
        title=dict(text=title, font=dict(size=18)),
        xaxis_title="",
        yaxis_title="القيمة",
        template="plotly_white",
        height=400,
        font=dict(family="Cairo, sans-serif"),
        hovermode='x unified',
        margin=dict(l=50, r=50, t=80, b=50)
    )
    
    return fig


def create_area_chart(df, x_col, y_col, title="", color="#0B5364"):
    """إنشاء مخطط مساحة"""
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df[x_col],
        y=df[y_col],
        fill='tozeroy',
        fillcolor=f'rgba(11, 83, 100, 0.3)',
        line=dict(color=color, width=2),
        marker=dict(size=0),
        hovertemplate='<b>%{x}</b><br>القيمة: %{y}<extra></extra>'
    ))
    
    fig.update_layout(
        title=dict(text=title, font=dict(size=18)),
        xaxis_title="",
        yaxis_title="القيمة",
        template="plotly_white",
        height=400,
        font=dict(family="Cairo, sans-serif"),
        hovermode='x unified',
        margin=dict(l=50, r=50, t=80, b=50)
    )
    
    return fig


def render_stat_box(label, value, icon, change=None, color="#0B5364"):
    """عرض صندوق إحصائي محسّن"""
    change_html = ""
    if change:
        arrow = "📈" if change > 0 else "📉"
        change_color = "#22C55E" if change > 0 else "#EF4444"
        change_html = f"<div style='color: {change_color}; font-size: 0.9rem; font-weight: 600;'>{arrow} {change:+.1f}%</div>"
    
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.95) 0%, rgba(248, 250, 251, 0.95) 100%);
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
        border-left: 4px solid {color};
        transition: all 0.3s ease;
    ">
        <div style="font-size: 2rem; margin-bottom: 8px;">{icon}</div>
        <div style="font-size: 1.3rem; font-weight: 800; color: {color}; margin-bottom: 4px;">{value}</div>
        <div style="font-size: 0.9rem; color: #666; font-weight: 600;">{label}</div>
        {change_html}
    </div>
    """, unsafe_allow_html=True)


def render_table(df, title=""):
    """عرض جدول محسّن"""
    if title:
        st.markdown(f"<h3 style='color: #0B5364; margin-bottom: 12px;'>{title}</h3>", unsafe_allow_html=True)
    
    st.markdown(f"""
    <div style="
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 2px 12px rgba(11, 83, 100, 0.1);
    ">
    """, unsafe_allow_html=True)
    
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
