import streamlit as st
import pandas as pd
import requests
import plotly.graph_objects as go
import plotly.express as px

# Page setup
st.set_page_config(page_title="Sustainability Dashboard", layout="wide", page_icon="🌱")

# Custom CSS for better styling
st.markdown("""
<style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
    }
    .trend-up {
        color: #00cc00;
    }
    .trend-down {
        color: #ff3333;
    }
    .trend-stable {
        color: #ffaa00;
    }
</style>
""", unsafe_allow_html=True)

st.title("🌱 Sustainability Trend Dashboard")
st.markdown("**Track sustainability trends and eco-scores across multiple brands**")
st.markdown("---")

# API configuration
API_BASE = "http://127.0.0.1:8000"

# Fetch available keywords and brands
try:
    keywords_response = requests.get(f"{API_BASE}/keywords", timeout=5)
    brands_response = requests.get(f"{API_BASE}/brands", timeout=5)
    
    if keywords_response.ok and brands_response.ok:
        keywords = keywords_response.json()["keywords"]
        brands = brands_response.json()["brands"]
    else:
        st.error("⚠️ Failed to fetch keywords/brands from backend")
        st.stop()
except requests.exceptions.ConnectionError:
    st.error("🔴 Cannot connect to backend API. Please ensure the backend is running on http://127.0.0.1:8000")
    st.info("💡 Run: `python backend/main.py` or `uvicorn backend.main:app --reload`")
    st.stop()
except Exception as e:
    st.error(f"Error: {e}")
    st.stop()

# Sidebar for configuration
st.sidebar.header("📊 Dashboard Configuration")
selected_keyword = st.sidebar.selectbox("🔍 Select Keyword", keywords)
view_mode = st.sidebar.radio("📈 View Mode", ["Single Brand", "Multi-Brand Comparison", "All Trends"])

# Single brand view
if view_mode == "Single Brand":
    selected_brand = st.sidebar.selectbox("🏢 Select Brand", brands)
    
    # Fetch data for selected keyword and brand
    response = requests.get(f"{API_BASE}/trends?keyword={selected_keyword}&brand={selected_brand}")
    
    if response.ok:
        data = response.json()
        df = pd.DataFrame(data)
        df['date'] = pd.to_datetime(df['date'])
        
        # Calculate rolling averages
        df['trend_rolling_7'] = df['trend_score'].rolling(7, min_periods=1).mean()
        df['eco_rolling_7'] = df['eco_score'].rolling(7, min_periods=1).mean()
        
        # Determine trend direction
        trend_change = df['trend_score'].iloc[-1] - df['trend_score'].iloc[0]
        if trend_change > 5:
            trend_dir = "📈 Trending Up"
            trend_color = "trend-up"
        elif trend_change < -5:
            trend_dir = "📉 Trending Down"
            trend_color = "trend-down"
        else:
            trend_dir = "➡️ Stable"
            trend_color = "trend-stable"
        
        # Key Metrics Row
        st.subheader(f"📊 Metrics: {selected_keyword} - {selected_brand}")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                "Current Trend Score", 
                df['trend_score'].iloc[-1],
                delta=f"{trend_change:+.0f} from start"
            )
        
        with col2:
            st.metric(
                "Current Eco Score", 
                df['eco_score'].iloc[-1],
                delta=f"{df['eco_score'].iloc[-1] - df['eco_score'].iloc[0]:+.0f} from start"
            )
        
        with col3:
            st.metric(
                "Avg Trend Score (90d)",
                f"{df['trend_score'].mean():.1f}"
            )
        
        with col4:
            st.markdown(f"<h3 class='{trend_color}'>{trend_dir}</h3>", unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Trend Score Chart
        st.subheader(f"📈 Trend Score - Last 90 Days")
        fig_trend = go.Figure()
        
        fig_trend.add_trace(go.Scatter(
            x=df['date'],
            y=df['trend_score'],
            mode='lines',
            name='Trend Score',
            line=dict(color='#1f77b4', width=2)
        ))
        
        fig_trend.add_trace(go.Scatter(
            x=df['date'],
            y=df['trend_rolling_7'],
            mode='lines',
            name='7-Day Rolling Avg',
            line=dict(color='#ff7f0e', width=2, dash='dash')
        ))
        
        fig_trend.update_layout(
            xaxis_title="Date",
            yaxis_title="Score",
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig_trend, use_container_width=True)
        
        # Eco Score Chart
        st.subheader(f"♻️ Eco Score - Last 90 Days")
        fig_eco = go.Figure()
        
        fig_eco.add_trace(go.Scatter(
            x=df['date'],
            y=df['eco_score'],
            mode='lines',
            name='Eco Score',
            line=dict(color='#2ca02c', width=2),
            fill='tozeroy',
            fillcolor='rgba(44, 160, 44, 0.2)'
        ))
        
        fig_eco.add_trace(go.Scatter(
            x=df['date'],
            y=df['eco_rolling_7'],
            mode='lines',
            name='7-Day Rolling Avg',
            line=dict(color='#d62728', width=2, dash='dash')
        ))
        
        fig_eco.update_layout(
            xaxis_title="Date",
            yaxis_title="Score",
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig_eco, use_container_width=True)
        
        # Combined view
        with st.expander("📊 Combined Trend & Eco Score View"):
            fig_combined = go.Figure()
            
            fig_combined.add_trace(go.Scatter(
                x=df['date'],
                y=df['trend_score'],
                mode='lines',
                name='Trend Score',
                line=dict(color='#1f77b4', width=2)
            ))
            
            fig_combined.add_trace(go.Scatter(
                x=df['date'],
                y=df['eco_score'],
                mode='lines',
                name='Eco Score',
                line=dict(color='#2ca02c', width=2)
            ))
            
            fig_combined.update_layout(
                xaxis_title="Date",
                yaxis_title="Score",
                hovermode='x unified',
                height=400
            )
            
            st.plotly_chart(fig_combined, use_container_width=True)
        
        # Raw data
        with st.expander("📋 Show Raw Data"):
            st.dataframe(df, use_container_width=True)
    
    else:
        st.error("❌ Failed to fetch data from backend")

# Multi-brand comparison view
elif view_mode == "Multi-Brand Comparison":
    st.subheader(f"🔍 Multi-Brand Comparison: {selected_keyword}")
    
    # Fetch data for all brands
    all_data = []
    for brand in brands:
        response = requests.get(f"{API_BASE}/trends?keyword={selected_keyword}&brand={brand}")
        if response.ok:
            all_data.extend(response.json())
    
    if all_data:
        df_all = pd.DataFrame(all_data)
        df_all['date'] = pd.to_datetime(df_all['date'])
        
        # Trend Score Comparison
        st.markdown("### 📈 Trend Score Comparison")
        fig_multi_trend = go.Figure()
        
        colors = ['#1f77b4', '#ff7f0e', '#2ca02c']
        for i, brand in enumerate(brands):
            brand_df = df_all[df_all['brand'] == brand]
            fig_multi_trend.add_trace(go.Scatter(
                x=brand_df['date'],
                y=brand_df['trend_score'],
                mode='lines',
                name=brand,
                line=dict(color=colors[i], width=2)
            ))
        
        fig_multi_trend.update_layout(
            xaxis_title="Date",
            yaxis_title="Trend Score",
            hovermode='x unified',
            height=500
        )
        
        st.plotly_chart(fig_multi_trend, use_container_width=True)
        
        # Eco Score Comparison
        st.markdown("### ♻️ Eco Score Comparison")
        fig_multi_eco = go.Figure()
        
        for i, brand in enumerate(brands):
            brand_df = df_all[df_all['brand'] == brand]
            fig_multi_eco.add_trace(go.Scatter(
                x=brand_df['date'],
                y=brand_df['eco_score'],
                mode='lines',
                name=brand,
                line=dict(color=colors[i], width=2)
            ))
        
        fig_multi_eco.update_layout(
            xaxis_title="Date",
            yaxis_title="Eco Score",
            hovermode='x unified',
            height=500
        )
        
        st.plotly_chart(fig_multi_eco, use_container_width=True)
        
        # Summary metrics
        st.markdown("### 📊 Summary Metrics by Brand")
        summary_data = []
        for brand in brands:
            brand_df = df_all[df_all['brand'] == brand]
            trend_change = brand_df['trend_score'].iloc[-1] - brand_df['trend_score'].iloc[0]
            
            if trend_change > 5:
                direction = "📈 Up"
            elif trend_change < -5:
                direction = "📉 Down"
            else:
                direction = "➡️ Stable"
            
            summary_data.append({
                "Brand": brand,
                "Current Trend": brand_df['trend_score'].iloc[-1],
                "Avg Trend": f"{brand_df['trend_score'].mean():.1f}",
                "Current Eco": brand_df['eco_score'].iloc[-1],
                "Avg Eco": f"{brand_df['eco_score'].mean():.1f}",
                "Direction": direction
            })
        
        summary_df = pd.DataFrame(summary_data)
        st.dataframe(summary_df, use_container_width=True, hide_index=True)
    
    else:
        st.error("❌ Failed to fetch comparison data")

# All trends overview
else:
    st.subheader("🌐 All Trends Overview")
    
    # Fetch summary data
    summary_response = requests.get(f"{API_BASE}/trends/summary")
    
    if summary_response.ok:
        summary = summary_response.json()
        
        # Top performers
        st.markdown("### 🏆 Top Performers")
        col1, col2 = st.columns(2)
        
        # Find highest trend scores
        top_trends = []
        top_eco = []
        
        for keyword in keywords:
            for brand in brands:
                data = summary[keyword][brand]
                top_trends.append({
                    "Keyword": keyword,
                    "Brand": brand,
                    "Score": data['current_trend']
                })
                top_eco.append({
                    "Keyword": keyword,
                    "Brand": brand,
                    "Score": data['current_eco']
                })
        
        top_trends_df = pd.DataFrame(top_trends).sort_values("Score", ascending=False).head(5)
        top_eco_df = pd.DataFrame(top_eco).sort_values("Score", ascending=False).head(5)
        
        with col1:
            st.markdown("**🔥 Top 5 Trend Scores**")
            st.dataframe(top_trends_df, use_container_width=True, hide_index=True)
        
        with col2:
            st.markdown("**♻️ Top 5 Eco Scores**")
            st.dataframe(top_eco_df, use_container_width=True, hide_index=True)
        
        st.markdown("---")
        
        # Heatmap of trends
        st.markdown("### 🗺️ Trend Direction Heatmap")
        
        heatmap_data = []
        for keyword in keywords:
            row = []
            for brand in brands:
                direction = summary[keyword][brand]['trend_direction']
                if direction == "up":
                    row.append(1)
                elif direction == "down":
                    row.append(-1)
                else:
                    row.append(0)
            heatmap_data.append(row)
        
        fig_heatmap = go.Figure(data=go.Heatmap(
            z=heatmap_data,
            x=brands,
            y=keywords,
            colorscale=[[0, '#ff3333'], [0.5, '#ffaa00'], [1, '#00cc00']],
            text=heatmap_data,
            texttemplate='%{text}',
            colorbar=dict(
                title="Direction",
                tickvals=[-1, 0, 1],
                ticktext=['Down', 'Stable', 'Up']
            )
        ))
        
        fig_heatmap.update_layout(
            xaxis_title="Brand",
            yaxis_title="Keyword",
            height=400
        )
        
        st.plotly_chart(fig_heatmap, use_container_width=True)
        
        # Detailed summary table
        with st.expander("📋 Detailed Summary - All Keywords & Brands"):
            detailed_data = []
            for keyword in keywords:
                for brand in brands:
                    data = summary[keyword][brand]
                    direction_icon = "📈" if data['trend_direction'] == "up" else "📉" if data['trend_direction'] == "down" else "➡️"
                    
                    detailed_data.append({
                        "Keyword": keyword,
                        "Brand": brand,
                        "Avg Trend": f"{data['average_trend']:.1f}",
                        "Current Trend": data['current_trend'],
                        "Avg Eco": f"{data['average_eco']:.1f}",
                        "Current Eco": data['current_eco'],
                        "Direction": f"{direction_icon} {data['trend_direction'].title()}"
                    })
            
            detailed_df = pd.DataFrame(detailed_data)
            st.dataframe(detailed_df, use_container_width=True, hide_index=True)
    
    else:
        st.error("❌ Failed to fetch summary data")

# Footer
st.markdown("---")
st.markdown("**🌱 Sustainability Trend Dashboard** | Demo system with mock data | Ready for real Google Trends integration")

