import streamlit as st
import pandas as pd
import plotly.express as px

def render_pivot_and_pie(filtered, t):
    """
    Render a Pivot Table of applications by role/response type and a Category distribution Pie Chart.

    Parameters:
    ----------
    filtered : pd.DataFrame
        The filtered application records dataset.
    t : dict
        Bilingual UI text dictionary for the active language.
    """
    margins_name = "Summe" if st.session_state.language == "DE" else "Total"
    count_name = "Anzahl" if st.session_state.language == "DE" else "Count"
    
    # Calculate counts aggregated by Category (Index) and Response status (Columns)
    pivot = pd.pivot_table(
        filtered,
        index="Category",
        columns="Response",
        values="Company Name",
        aggfunc="count",
        fill_value=0,
        margins=True,
        margins_name=margins_name
    )
    pivot = pivot.rename(columns={margins_name: count_name})
    
    col_table, col_pie = st.columns(2)
    
    with col_table:
        st.subheader(t["pivot_title"])
        st.dataframe(pivot, height=420)
        
    with col_pie:
        count = (
            filtered["Category"]
            .value_counts()
            .reset_index()
        )
        category_label = t["col_category"]
        count.columns = [category_label, count_name]
        
        fig = px.pie(
            count,
            names=category_label,
            values=count_name,
            title=t["pie_title"]
        )
        fig.update_layout(
            legend=dict(
                itemclick=False,
                itemdoubleclick=False
            )
        )
        st.plotly_chart(fig, config={'displayModeBar': False})


def render_rejections_by_category(filtered, t):
    """
    Render a Grouped Bar Chart showing application rejections categorized by role field and calendar year.

    Parameters:
    ----------
    filtered : pd.DataFrame
        The filtered application records dataset.
    t : dict
        Bilingual UI text dictionary for the active language.
    """
    st.subheader(t["rejection_by_cat_title"])
    # Extract only rejections using active language's rejection label mapping
    absagen = filtered[filtered["Response"].str.lower() == t["val_rejection"].lower()]
    
    if not absagen.empty:
        count_name = "Anzahl" if st.session_state.language == "DE" else "Count"
        year_label = t["filter_year"]
        category_label = t["col_category"]
        
        absagen_kategorie = (
            absagen.groupby(["Category", "Year"])
            .size()
            .reset_index(name=count_name)
        )
        absagen_kategorie["Year"] = absagen_kategorie["Year"].astype(str)
        absagen_kategorie = absagen_kategorie.rename(columns={"Category": category_label, "Year": year_label})
        
        fig = px.bar(
            absagen_kategorie,
            x=category_label,
            y=count_name,
            color=year_label,
            barmode="group",
            title=t["rejection_by_cat_chart_title"]
        )
        fig.update_layout(
            legend=dict(
                itemclick=False,
                itemdoubleclick=False
            )
        )
        st.plotly_chart(fig, config={'displayModeBar': False})
    else:
        st.info(t["no_rejections"])


def render_rejection_duration(filtered, t):
    """
    Render response time statistics (average, median, min, max days) 
    and a frequency distribution chart/table of rejection response times.

    Parameters:
    ----------
    filtered : pd.DataFrame
        The filtered application records dataset.
    t : dict
        Bilingual UI text dictionary for the active language.
    """
    st.subheader(t["rejection_duration_title"])
    
    # Filter rejections containing valid response duration values
    absagen_valid = filtered[
        (filtered["Response"].str.lower() == t["val_rejection"].lower()) & 
        filtered["Duration (Days)"].notna()
    ].copy()
    
    if not absagen_valid.empty:
        # Exclude invalid negative values (e.g. typos in data entry)
        absagen_valid = absagen_valid[absagen_valid["Duration (Days)"] >= 0]
        
        if not absagen_valid.empty:
            avg_days = absagen_valid["Duration (Days)"].mean()
            median_days = absagen_valid["Duration (Days)"].median()
            min_days = absagen_valid["Duration (Days)"].min()
            max_days = absagen_valid["Duration (Days)"].max()
            
            # Display metrics (KPIs)
            duration_suffix = " Tage" if st.session_state.language == "DE" else " Days"
            col_days1, col_days2, col_days3, col_days4 = st.columns(4)
            with col_days1:
                st.metric(t["avg_duration"], f"{avg_days:.1f}{duration_suffix}", border=True)
            with col_days2:
                st.metric(t["median_duration"], f"{int(median_days)}{duration_suffix}", border=True)
            with col_days3:
                st.metric(t["min_duration"], f"{int(min_days)}{duration_suffix}", border=True)
            with col_days4:
                st.metric(t["max_duration"], f"{int(max_days)}{duration_suffix}", border=True)
                
            # Group into intervals
            def bin_duration(days):
                if days <= 7:
                    return t["bin_1"]
                elif days <= 14:
                    return t["bin_2"]
                elif days <= 30:
                    return t["bin_3"]
                else:
                    return t["bin_4"]
                    
            absagen_valid["Kategorie_Dauer"] = absagen_valid["Duration (Days)"].apply(bin_duration)
            
            # Calculate frequencies and percentages
            dauer_df = absagen_valid["Kategorie_Dauer"].value_counts().reset_index()
            count_name = "Anzahl" if st.session_state.language == "DE" else "Count"
            dauer_df.columns = [t["col_duration"], count_name]
            
            # Establish logical sort order
            order_map = {
                t["bin_1"]: 1,
                t["bin_2"]: 2,
                t["bin_3"]: 3,
                t["bin_4"]: 4
            }
            dauer_df["order"] = dauer_df[t["col_duration"]].map(order_map)
            dauer_df = dauer_df.sort_values("order").drop(columns=["order"])
            
            # Calculate percentage
            total_rejections = dauer_df[count_name].sum()
            percentage_col = "Prozent" if st.session_state.language == "DE" else "Percentage"
            dauer_df[percentage_col] = (dauer_df[count_name] / total_rejections * 100).round(1)
            
            # Display table and chart side by side
            col_table_days, col_chart_days = st.columns(2)
            
            with col_table_days:
                st.write(f"**{t['distribution_table_title']}**")
                
                percentage_label = "Anteil (%)" if st.session_state.language == "DE" else "Share (%)"
                rejections_count_label = "Anzahl Absagen" if st.session_state.language == "DE" else "Number of Rejections"
                
                st.dataframe(
                    dauer_df,
                    column_config={
                        t["col_duration"]: st.column_config.TextColumn(t["col_duration"]),
                        count_name: st.column_config.NumberColumn(rejections_count_label),
                        percentage_col: st.column_config.NumberColumn(percentage_label, format="%.1f %%")
                    },
                    hide_index=True
                )
                
            with col_chart_days:
                fig_dauer = px.pie(
                    dauer_df,
                    names=t["col_duration"],
                    values=count_name,
                    title=t["distribution_chart_title"]
                )
                fig_dauer.update_layout(
                    legend=dict(
                        itemclick=False,
                        itemdoubleclick=False
                    )
                )
                st.plotly_chart(fig_dauer, config={'displayModeBar': False})
        else:
            st.info(t["insufficient_data"])
    else:
        st.info(t["insufficient_data"])


def render_timelines(filtered, t):
    """
    Render timeline trend charts for monthly application volume and average days to respond.

    Parameters:
    ----------
    filtered : pd.DataFrame
        The filtered application records dataset.
    t : dict
        Bilingual UI text dictionary for the active language.
    """
    st.subheader(t["trends_title"])
    
    # Tab navigation to switch between count timeline and duration trends
    tab_timeline, tab_compare = st.tabs([t["tab_monthly_count"], t["tab_monthly_avg_dur"]])
    
    # 1. Timeline of application counts
    MONTH_MAP_DE = {
        1: "Jan", 2: "Feb", 3: "Mär", 4: "Apr",
        5: "Mai", 6: "Jun", 7: "Jul", 8: "Aug",
        9: "Sep", 10: "Okt", 11: "Nov", 12: "Dez"
    }
    MONTH_MAP_EN = {
        1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr",
        5: "May", 6: "Jun", 7: "Jul", 8: "Aug",
        9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec"
    }
    month_map = MONTH_MAP_DE if st.session_state.language == "DE" else MONTH_MAP_EN
    
    def format_period(p):
        return f"{month_map[p.month]} {p.year}"
        
    df_timeline = filtered.copy()
    if not df_timeline.empty and "Date" in df_timeline.columns:
        min_date = df_timeline["Date"].min()
        max_date = df_timeline["Date"].max()
        
        if pd.notna(min_date) and pd.notna(max_date):
            all_months = pd.period_range(start=min_date, end=max_date, freq="M")
            timeline_data = (
                df_timeline.groupby(df_timeline["Date"].dt.to_period("M"))
                .size()
                .reindex(all_months, fill_value=0)
                .reset_index(name="Count")
            )
            timeline_data = timeline_data.rename(columns={"index": "Datum_Period"})
            timeline_data["Year_Str"] = timeline_data["Datum_Period"].dt.year.astype(str)
            timeline_data["Date"] = timeline_data["Datum_Period"].apply(format_period)
            
            # Draw line chart (solid grey line)
            fig_timeline = px.line(
                timeline_data,
                x="Date",
                y="Count",
                title=t["chart_monthly_count_title"]
            )
            fig_timeline.update_traces(mode="lines", line=dict(color="#64748b", width=2))
            
            # Add scatter markers colored by year
            fig_scatter = px.scatter(
                timeline_data,
                x="Date",
                y="Count",
                color="Year_Str"
            )
            for trace in fig_scatter.data:
                trace.update(mode="markers", marker=dict(size=8))
                fig_timeline.add_trace(trace)
                
            fig_timeline.update_xaxes(type='category')
            fig_timeline.update_layout(
                legend_title_text=t["filter_year"],
                xaxis_title=t["axis_month_year"],
                yaxis_title=t["axis_app_count"]
            )
        else:
            fig_timeline = None
    else:
        fig_timeline = None
        
    with tab_timeline:
        if fig_timeline is not None:
            st.plotly_chart(fig_timeline, config={'displayModeBar': False})
        else:
            st.info(t["insufficient_timeline_data"])
            
    # Filter rejections with valid duration for timeline (case-insensitive)
    absagen_valid = filtered[
        (filtered["Response"].str.lower() == t["val_rejection"].lower()) & 
        filtered["Duration (Days)"].notna()
    ].copy()
    
    if not absagen_valid.empty:
        # Exclude invalid negative values
        absagen_valid = absagen_valid[absagen_valid["Duration (Days)"] >= 0]
        
        min_date = absagen_valid["Date"].min()
        max_date = absagen_valid["Date"].max()
        
        if pd.notna(min_date) and pd.notna(max_date):
            all_months = pd.period_range(start=min_date, end=max_date, freq="M")
            
            timeline_duration = (
                absagen_valid.groupby(absagen_valid["Date"].dt.to_period("M"))["Duration (Days)"]
                .mean()
                .reindex(all_months)
                .reset_index(name="Duration (Days)")
            )
            timeline_duration = timeline_duration.rename(columns={"index": "Datum_Period"})
            timeline_duration["Year_Str"] = timeline_duration["Datum_Period"].dt.year.astype(str)
            timeline_duration["Date"] = timeline_duration["Datum_Period"].apply(format_period)
            
            fig_compare = px.line(
                timeline_duration,
                x="Date",
                y="Duration (Days)",
                title=t["chart_monthly_avg_dur_title"]
            )
            fig_compare.update_traces(mode="lines", line=dict(color="#64748b", width=2))
            
            # Scatter for points (exclude NaNs for missing months)
            df_scatter = timeline_duration[timeline_duration["Duration (Days)"].notna()]
            fig_scatter_dur = px.scatter(
                df_scatter,
                x="Date",
                y="Duration (Days)",
                color="Year_Str"
            )
            for trace in fig_scatter_dur.data:
                trace.update(mode="markers", marker=dict(size=8))
                fig_compare.add_trace(trace)
                
            fig_compare.update_xaxes(type='category')
            fig_compare.update_yaxes(rangemode="tozero")
            fig_compare.update_layout(
                legend_title_text=t["filter_year"],
                xaxis_title=t["axis_month_year"],
                yaxis_title=t["axis_avg_duration"]
            )
        else:
            fig_compare = None
    else:
        fig_compare = None
        
    with tab_compare:
        if fig_compare is not None:
            st.plotly_chart(fig_compare, config={'displayModeBar': False})
        else:
            st.info(t["insufficient_timeline_dates"])
