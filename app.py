
import pandas as pd
from pathlib import Path
from streamlit_option_menu import option_menu
import hashlib
import time
import streamlit as st
from ai_engine import analyze_complaint
from analytics import show_analytics
from database import (
    init_db,
    save_ticket,
    get_all_tickets,
    update_ticket_status
)

st.set_page_config(
    page_title="SupportAI",
    page_icon="🎧",
    layout="wide"
)
init_db()
# Custom styling
# Load custom CSS
def load_css():
    css_path = Path(__file__).parent / "assets" / "style.css"

    with open(css_path, encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# Session state
if "result" not in st.session_state:
    st.session_state.result = None

# Sidebar
with st.sidebar:
    st.title("🎧 SupportAI")
    st.caption("Intelligent Customer Support")

    page = option_menu(
        menu_title="WORKSPACE",

        options=[
            "Analyze Complaint",
            "Bulk Analysis",
            "Ticket History",
            "Analytics Dashboard"
        ],

        icons=[
            "chat-left-text",
            "files",
            "ticket-perforated",
            "bar-chart-line"
        ],

        menu_icon="grid",
        default_index=0,

        styles={
            "container": {
                "padding": "0!important",
                "background-color": "#E2E8F0"
            },

            "icon": {
                "font-size": "17px"
            },

            "nav-link": {
                "font-size": "14px",
                "text-align": "left",
                "margin": "4px 0px",
                "padding": "12px",
                "border-radius": "8px",
                "color": "#334155",
                "--hover-color": "#CBD5E1"
            },

            "nav-link-selected": {
                "background-color": "#2563EB",
                "color": "#FFFFFF",
                "font-weight": "600"
            },

            "menu-title": {
                "font-size": "13px",
                "font-weight": "600",
                "color": "#64748B"
            }
        }
    )

# Complaint analysis page
    st.divider()
    st.caption("Powered by Google Gemini AI")
    st.caption("Version 1.0")
if page == "Analyze Complaint":

    st.title("Customer Complaint Analysis")

    st.caption(
        "Automatically classify complaints, detect urgency "
        "and generate professional responses."
    )

    st.divider()

    complaint = st.text_area(
        "Customer Complaint",
        height=180,
        placeholder="Enter or paste a customer complaint..."
    )

    if st.button("Analyze with AI", type="primary"):

        if not complaint.strip():
            st.warning("Please enter a customer complaint.")

        else:
            st.session_state.result = None
            try:
                with st.spinner("AI is analyzing the complaint..."):
                    st.session_state.result = analyze_complaint(
                        complaint
                    )
                    st.session_state.analyzed_complaint = complaint
                    st.session_state.ticket_saved = False
                    st.session_state.edited_reply = st.session_state.result.get(
                       "suggested_reply", ""
                      )
                st.success("Complaint analyzed successfully!")

            except Exception as e:
                st.error(f"Analysis failed: {e}")

    result = st.session_state.result

    # Display features before complaint analysis
    if not result:

        st.divider()

        st.subheader("What SupportAI can do")

        st.caption(
            "AI-powered tools to simplify customer "
            "support operations."
        )

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("""
                <div class="feature-card">
                    <h4>📂 Smart Classification</h4>
                    <p>Automatically identify complaint
                    categories and organize customer issues.</p>
                </div>
            """, unsafe_allow_html=True)

            st.markdown("""
                <div class="feature-card">
                    <h4>💬 Sentiment Analysis</h4>
                    <p>Understand customer emotions and
                    identify negative feedback.</p>
                </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
                <div class="feature-card">
                    <h4>🚨 Urgency Detection</h4>
                    <p>Identify high-priority complaints
                    requiring immediate attention.</p>
                </div>
            """, unsafe_allow_html=True)

            st.markdown("""
                <div class="feature-card">
                    <h4>✨ AI-Generated Responses</h4>
                    <p>Generate professional replies
                    and recommend resolution actions.</p>
                </div>
            """, unsafe_allow_html=True)

    if result:
        st.divider()
        st.subheader("Analysis Results")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Category",
            result.get("category", "Unknown")
        )

        col2.metric(
            "Urgency",
            result.get("urgency", "Unknown")
        )

        col3.metric(
            "Sentiment",
            result.get("sentiment", "Unknown")
        )

        urgency = result.get("urgency", "").lower()

        if urgency == "critical":
            st.error("Critical complaint — immediate attention required.")

        elif urgency == "high":
            st.warning("High priority — prompt action recommended.")

        st.subheader("Complaint Summary")
        st.info(result.get("summary", ""))

        st.subheader("Recommended Action")
        st.write(result.get("recommended_action", ""))

        st.divider()

        st.subheader("AI Suggested Reply")

        if "edited_reply" not in st.session_state:
           st.session_state.edited_reply = result.get(
          "suggested_reply", ""
        )

        edited_reply = st.text_area(
         "Review and edit the response before sending",
          key="edited_reply",
          height=220
        )

        st.caption(
            "AI-generated responses should be reviewed "
            "by a human before being sent."
        )

        st.divider()

        if st.button(
            "Save as Ticket",
            disabled=st.session_state.get("ticket_saved", False)
        ):
            ticket_result = result.copy()
            ticket_result["suggested_reply"] = edited_reply

            ticket_id = save_ticket(
                st.session_state.analyzed_complaint,
                ticket_result
            )

            st.session_state.ticket_saved = True
            st.session_state.saved_ticket_id = ticket_id
            st.rerun()

        if st.session_state.get("ticket_saved", False):
            st.success(
                f"Ticket TK-{st.session_state.saved_ticket_id:04d} "
                "saved successfully!"
            )


elif page == "Ticket History":

    st.title("Ticket History")
    st.caption("View and manage customer support tickets.")

    df = get_all_tickets()

    if df.empty:
        st.info("No tickets found. Analyze and save a complaint first.")

    else:
        # Overview metrics
        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Tickets", len(df))

        col2.metric(
            "Open",
            len(df[df["status"] == "Open"])
        )

        col3.metric(
            "In Progress",
            len(df[df["status"] == "In Progress"])
        )

        col4.metric(
            "Resolved",
            len(df[df["status"] == "Resolved"])
        )

        st.divider()

        # Search and filters
        st.subheader("Search and Filter")

        col1, col2, col3 = st.columns(3)

        with col1:
            search = st.text_input("Search complaints")

        with col2:
            urgency_filter = st.selectbox(
                "Urgency",
                ["All", "Low", "Medium", "High", "Critical"]
            )

        with col3:
            status_filter = st.selectbox(
                "Status",
                ["All", "Open", "In Progress", "Resolved"]
            )

        filtered_df = df.copy()

        if search:
            filtered_df = filtered_df[
                filtered_df["complaint"].str.contains(
                    search,
                    case=False,
                    na=False,
                    regex=False
                )
            ]

        if urgency_filter != "All":
            filtered_df = filtered_df[
                filtered_df["urgency"] == urgency_filter
            ]

        if status_filter != "All":
            filtered_df = filtered_df[
                filtered_df["status"] == status_filter
            ]

        # Display tickets
        display_df = filtered_df[
            [
                "id",
                "category",
                "urgency",
                "sentiment",
                "status",
                "created_at"
            ]
        ].copy()

        display_df["id"] = display_df["id"].apply(
            lambda x: f"TK-{x:04d}"
        )

        display_df.columns = [
            "Ticket ID",
            "Category",
            "Urgency",
            "Sentiment",
            "Status",
            "Created At"
        ]

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(f"Showing {len(filtered_df)} tickets")

        st.divider()

        # Ticket details
        st.subheader("Manage Ticket")

        if filtered_df.empty:
            st.info("No tickets match your filters.")

        else:
            selected_id = st.selectbox(
                "Select Ticket",
                filtered_df["id"].tolist(),
                format_func=lambda x: f"TK-{x:04d}"
            )

            ticket = filtered_df[
                filtered_df["id"] == selected_id
            ].iloc[0]

            st.markdown("**Original Complaint**")
            st.write(ticket["complaint"])

            st.markdown("**Complaint Summary**")
            st.info(ticket["summary"])

            st.markdown("**Recommended Action**")
            st.write(ticket["recommended_action"])

            st.markdown("**Saved Suggested Reply**")
            st.write(ticket["suggested_reply"])

            statuses = ["Open", "In Progress", "Resolved"]

            new_status = st.selectbox(
                "Update Ticket Status",
                statuses,
                index=statuses.index(ticket["status"]),
                key=f"status_{selected_id}"
            )

            if st.button("Update Status"):
                update_ticket_status(
                    int(selected_id),
                    new_status
                )
                st.rerun()

        st.divider()

        # Export tickets
        csv = filtered_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Ticket History",
            data=csv,
            file_name="supportai_tickets.csv",
            mime="text/csv"
        )

elif page == "Bulk Analysis":

    st.title("Bulk Complaint Analysis")
    st.caption(
        "Analyze multiple customer complaints "
        "automatically using artificial intelligence."
    )

    st.divider()

    # Initialize session state
    if "bulk_results" not in st.session_state:
        st.session_state.bulk_results = []

    if "bulk_file_id" not in st.session_state:
        st.session_state.bulk_file_id = None

    # Upload CSV
    uploaded_file = st.file_uploader(
        "Upload Customer Complaints",
        type=["csv"]
    )

    st.caption(
        "The CSV file must contain a column named 'complaint'."
    )

    if uploaded_file is not None:

        file_id = hashlib.sha256(
            uploaded_file.getvalue()
        ).hexdigest()

        # Reset results when a different file is uploaded
        if st.session_state.bulk_file_id != file_id:
            st.session_state.bulk_file_id = file_id
            st.session_state.bulk_results = []

        try:
            df = pd.read_csv(uploaded_file)

            if "complaint" not in df.columns:
                st.error(
                    "Your CSV must contain a 'complaint' column."
                )

            else:
                complaints = (
                    df["complaint"]
                    .dropna()
                    .astype(str)
                    .str.strip()
                )

                complaints = complaints[
                    complaints != ""
                ].tolist()

                st.subheader("Uploaded Complaints")

                st.dataframe(
                    df,
                    hide_index=True,
                    use_container_width=True
                )

                st.metric(
                    "Total Complaints",
                    len(complaints)
                )

                if not complaints:
                    st.warning("No valid complaints found.")

                if st.button(
                    "Analyze All Complaints",
                    type="primary",
                    disabled=not complaints
                ):

                    st.session_state.bulk_results = []

                    progress = st.progress(0)
                    status_text = st.empty()

                    for i, complaint in enumerate(complaints):

                        status_text.info(
                            f"Analyzing complaint "
                            f"{i + 1} of {len(complaints)}..."
                        )

                        try:
                            result = analyze_complaint(
                                complaint
                            )

                            st.session_state.bulk_results.append({
                                **result,
                                "complaint": complaint,
                                "analysis_status": "Success",
                                "saved": False
                            })

                        except Exception as e:

                            st.session_state.bulk_results.append({
                                "complaint": complaint,
                                "analysis_status": "Failed",
                                "error": str(e),
                                "saved": False
                            })

                        progress.progress(
                            (i + 1) / len(complaints)
                        )

                        if i < len(complaints) - 1:
                            time.sleep(2)

                    status_text.success(
                        "Bulk analysis finished!"
                    )

        except Exception as e:
            st.error(f"Unable to process CSV: {e}")

        # Display results
        if st.session_state.bulk_results:

            results_df = pd.DataFrame(
                st.session_state.bulk_results
            )

            successful = results_df[
                results_df["analysis_status"] == "Success"
            ]

            failed = results_df[
                results_df["analysis_status"] == "Failed"
            ]

            st.divider()
            st.subheader("Analysis Results")

            col1, col2, col3 = st.columns(3)

            col1.metric("Total", len(results_df))
            col2.metric("Successful", len(successful))
            col3.metric("Failed", len(failed))

            st.dataframe(
                results_df,
                hide_index=True,
                use_container_width=True
            )

            # Save successful complaints
            unsaved = [
                item
                for item in st.session_state.bulk_results
                if item["analysis_status"] == "Success"
                and not item["saved"]
            ]

            if st.button(
                "Save All Successful Tickets",
                disabled=not unsaved
            ):

                saved_count = 0

                for item in unsaved:
                    try:
                        ticket_id = save_ticket(
                            item["complaint"],
                            item
                        )

                        item["saved"] = True
                        item["ticket_id"] = ticket_id
                        saved_count += 1

                    except Exception as e:
                        st.error(f"Ticket saving failed: {e}")

                st.success(
                    f"{saved_count} tickets saved successfully!"
                )

            saved_total = sum(
                item["saved"]
                for item in st.session_state.bulk_results
            )

            st.caption(
                f"{saved_total} tickets saved to the database."
            )

            # Export results
            export_df = pd.DataFrame(
                st.session_state.bulk_results
            )

            st.download_button(
                "Download Analysis Results",
                data=export_df.to_csv(
                    index=False
                ).encode("utf-8"),
                file_name="bulk_analysis_results.csv",
                mime="text/csv"
            )

elif page == "Analytics Dashboard":
    show_analytics()
