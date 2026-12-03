
import streamlit as st
import pandas as pd
import plotly.express as px

from database import get_all_tickets
def style_chart(fig, height=280):

    fig.update_layout(
        height=height,
        margin=dict(
            l=20,
            r=20,
            t=45,
            b=50
        ),
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        font=dict(
            size=12,
            color="#1e293b"
        ),
        title_font_size=16,
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.15,
            xanchor="center",
            x=0.5
        )
    )

    return fig


def show_analytics():

    st.title("Customer Support Analytics")

    st.caption(
        "Monitor customer complaints, urgency levels "
        "and support performance."
    )

    df = get_all_tickets()

    if df.empty:
        st.info(
            "No tickets available. Analyze and save "
            "some complaints first."
        )
        return

    # Calculate statistics
    total = len(df)

    resolved = len(
        df[df["status"] == "Resolved"]
    )

    high_priority = len(
        df[df["urgency"].isin(["High", "Critical"])]
    )

    resolution_rate = (resolved / total) * 100

    # Overview metrics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Tickets", total)

    col2.metric("High Priority", high_priority)

    col3.metric("Resolved", resolved)

    col4.metric(
        "Resolution Rate",
        f"{resolution_rate:.1f}%"
    )

    st.divider()

    # Complaint category distribution
    category_counts = (
        df["category"]
        .value_counts()
        .reset_index()
    )

    category_counts.columns = [
        "Category", "Tickets"
    ]

   
    category_chart = px.bar(
        category_counts,
        x="Category",
        y="Tickets",
        title="Complaint Categories",
        color_discrete_sequence=["#2563EB"],
        text="Tickets"
    )

    category_chart.update_yaxes(dtick=1)

    # Ticket status distribution
    status_counts = (
        df["status"]
        .value_counts()
        .reset_index()
    )

    status_counts.columns = [
        "Status", "Tickets"
    ]

    status_chart = px.pie(
        status_counts,
        names="Status",
        values="Tickets",
        title="Ticket Status Distribution",
        hole=0.45,
        color="Status",
        color_discrete_map={
            "Open": "#F59E0B",
            "In Progress": "#2563EB",
            "Resolved": "#10B981"
        }
    )

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            style_chart(category_chart),
            use_container_width=True
        )

    with col2:
        st.plotly_chart(
            style_chart(status_chart),
            use_container_width=True
        )

    # Urgency distribution
    urgency_counts = (
        df["urgency"]
        .value_counts()
        .reset_index()
    )

    urgency_counts.columns = [
        "Urgency", "Tickets"
    ]

    urgency_chart = px.bar(
        urgency_counts,
        x="Urgency",
        y="Tickets",
        title="Urgency Distribution",
        color="Urgency",
        text="Tickets",
        category_orders={
            "Urgency": [
                "Low", "Medium", "High", "Critical"
            ]
        },
        color_discrete_map={
            "Low": "#10B981",
            "Medium": "#F59E0B",
            "High": "#F97316",
            "Critical": "#DC2626"
        }
    )

    urgency_chart.update_yaxes(dtick=1)
    urgency_chart.update_layout(showlegend=False)

    # Sentiment analysis
    sentiment_counts = (
        df["sentiment"]
        .value_counts()
        .reset_index()
    )

    sentiment_counts.columns = [
        "Sentiment", "Tickets"
    ]

    sentiment_chart = px.pie(
        sentiment_counts,
        names="Sentiment",
        values="Tickets",
        title="Customer Sentiment",
        hole=0.45,
        color="Sentiment",
        color_discrete_map={
            "Positive": "#10B981",
            "Neutral": "#94A3B8",
            "Negative": "#EF4444"
        }
    )

    col3, col4 = st.columns(2)

    with col3:
        st.plotly_chart(
            style_chart(urgency_chart),
            use_container_width=True
        )

    with col4:
        st.plotly_chart(
            style_chart(sentiment_chart),
            use_container_width=True
        )

    st.divider()

    # Daily complaint trends
    df["created_at"] = pd.to_datetime(
        df["created_at"],
        errors="coerce"
    )

    valid_dates = df.dropna(
        subset=["created_at"]
    ).copy()

    if not valid_dates.empty:

        daily_counts = (
            valid_dates
            .set_index("created_at")
            .resample("D")
            .size()
            .reset_index(name="Tickets")
        )

        trend_chart = px.line(
            daily_counts,
            x="created_at",
            y="Tickets",
            title="Daily Complaint Trends",
            markers=True,
            color_discrete_sequence=["#2563EB"],
            labels={
                "created_at": "Date"
            }
        )

        trend_chart.update_yaxes(dtick=1)

        trend_chart.update_xaxes(
            dtick=86400000,
            tickformat="%b %d"
        )

        st.plotly_chart(
            style_chart(trend_chart, height=250),
            use_container_width=True
        )


    # High priority tickets
    st.divider()

    st.subheader("Priority Tickets Requiring Attention")

    priority_df = df[
        (df["urgency"].isin(["High", "Critical"]))
        & (df["status"] != "Resolved")
    ]

    if priority_df.empty:
        st.success(
            "No unresolved high-priority tickets."
        )

    else:
        display_df = priority_df[
            [
                "id",
                "category",
                "urgency",
                "status",
                "summary"
            ]
        ].copy()

        display_df["id"] = display_df["id"].apply(
            lambda x: f"TK-{x:04d}"
        )

        display_df.columns = [
            "Ticket ID",
            "Category",
            "Urgency",
            "Status",
            "Summary"
        ]

        st.dataframe(
            display_df,
            hide_index=True,
            use_container_width=True
        )
