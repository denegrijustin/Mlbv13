
from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st


def render_schedule_chart(schedule_df: pd.DataFrame) -> None:
    if schedule_df.empty:
        st.info('No schedule data available for charting.')
        return
    df = schedule_df.copy()
    if 'officialDate' in df.columns:
        df['officialDate'] = pd.to_datetime(df['officialDate'], errors='coerce')
    df['matchup'] = df['away'] + ' at ' + df['home']
    fig = px.scatter(df, x='officialDate', y='matchup', color='status', title='Current Month Schedule')
    fig.update_layout(height=420, margin=dict(l=20, r=20, t=50, b=20), yaxis_title='Matchup', xaxis_title='Date')
    st.plotly_chart(fig, use_container_width=True)


def render_recent_trend_chart(recent_games_df: pd.DataFrame) -> None:
    if recent_games_df.empty:
        st.info('No completed recent games are available yet.')
        return
    df = recent_games_df.copy()
    fig = px.line(df, x='Date', y=['Team Runs', 'Opp Runs'], markers=True, title='Recent Runs Trend')
    fig.update_layout(height=400, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig, use_container_width=True)


def render_run_diff_chart(recent_games_df: pd.DataFrame) -> None:
    if recent_games_df.empty:
        return
    fig = px.bar(recent_games_df, x='Date', y='Run Diff', color='Result', title='Recent Game Run Differential')
    fig.update_layout(height=360, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig, use_container_width=True)


def render_rolling_chart(rolling_df: pd.DataFrame) -> None:
    if rolling_df.empty:
        st.info('Not enough completed games for rolling trend lines yet.')
        return
    fig = px.line(rolling_df, x='Date', y=['Runs 3', 'Runs 5', 'Diff 3', 'Diff 5'], markers=True, title='Rolling Team Trend Lines')
    fig.update_layout(height=420, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig, use_container_width=True)


def render_pitch_mix_chart(pitch_mix_df: pd.DataFrame) -> None:
    if pitch_mix_df.empty:
        st.info('Pitch-mix data is not available yet.')
        return
    xcol = 'Pitch Type' if 'Pitch Type' in pitch_mix_df.columns else pitch_mix_df.columns[0]
    ycol = 'Usage %' if 'Usage %' in pitch_mix_df.columns else pitch_mix_df.columns[1]
    color_col = 'Success' if 'Success' in pitch_mix_df.columns else None
    fig = px.bar(pitch_mix_df, x=xcol, y=ycol, color=color_col, title='Pitch Type Usage')
    fig.update_layout(height=380, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig, use_container_width=True)


def render_statcast_scatter(batter_df: pd.DataFrame) -> None:
    if batter_df.empty:
        st.info('Exit velocity data is not available yet.')
        return
    xcol = 'Avg EV' if 'Avg EV' in batter_df.columns else None
    ycol = 'Hard Hit %' if 'Hard Hit %' in batter_df.columns else None
    ncol = 'Batter' if 'Batter' in batter_df.columns else None
    if not xcol or not ycol or not ncol:
        st.info('Required Statcast scatter columns are missing.')
        return
    size_col = 'BIP' if 'BIP' in batter_df.columns else None
    color_col = 'Grade' if 'Grade' in batter_df.columns else None
    fig = px.scatter(batter_df, x=xcol, y=ycol, size=size_col, color=color_col, hover_name=ncol, title='Batter Quality of Contact')
    fig.update_layout(height=420, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig, use_container_width=True)


def render_zone_heatmap(df: pd.DataFrame, x_col: str, y_col: str, z_col: str, title: str, colorscale: str = 'Blues') -> None:
    if df.empty or x_col not in df.columns or y_col not in df.columns:
        st.info('Heat-map data is not available yet.')
        return
    clean = df.copy()
    clean = clean.dropna(subset=[x_col, y_col])
    if clean.empty:
        st.info('Heat-map data is not available yet.')
        return
    fig = px.density_heatmap(clean, x=x_col, y=y_col, z=z_col if z_col in clean.columns else None, histfunc='avg' if z_col in clean.columns else None, nbinsx=14, nbinsy=14, color_continuous_scale=colorscale, title=title)
    fig.update_layout(height=420, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig, use_container_width=True)


def render_pitching_trend_heatmap(df: pd.DataFrame) -> None:
    if df.empty or 'pitch_type' not in df.columns or 'date' not in df.columns:
        st.info('Pitching trend heat map is not available yet.')
        return
    clean = df.copy()
    if 'spin_rate' in clean.columns:
        clean['spin_rate'] = pd.to_numeric(clean['spin_rate'], errors='coerce')
    grp = clean.groupby(['date', 'pitch_type'], as_index=False)['spin_rate'].mean()
    if grp.empty:
        st.info('Pitching trend heat map is not available yet.')
        return
    fig = px.density_heatmap(grp, x='date', y='pitch_type', z='spin_rate', histfunc='avg', color_continuous_scale='RdBu', title='Pitching Trend Heat Map, Avg Spin by Pitch Type')
    fig.update_layout(height=420, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig, use_container_width=True)
