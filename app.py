import streamlit as st
import plotly.graph_objects as go
import pandas as pd

st.set_page_config(
    page_title="LaunchLens AI",
    page_icon="🔍",
    layout="wide",
)

st.markdown(
    """
    <style>
    .main-title {
        font-size: 42px;
        font-weight: 800;
        color: #13243A;
        margin-bottom: 0;
    }

    .subtitle {
        color: #667085;
        font-size: 18px;
        margin-bottom: 25px;
    }

    .decision-box {
        padding: 24px;
        border-radius: 14px;
        background-color: #F3F6FA;
        border-left: 6px solid #356AE6;
    }

    .small-text {
        color: #667085;
        font-size: 14px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<p class="main-title">LaunchLens AI</p>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <p class="subtitle">
    Evidence-Based Product Launch Decision Agent for Cross-Border Sellers
    </p>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("Market Configuration")

    target_market = st.selectbox(
        "Target market",
        ["Japan", "China", "United States", "United Kingdom", "Germany"],
    )

    currency = st.selectbox(
        "Currency",
        ["JPY", "CNY", "USD", "GBP", "EUR"],
    )

    st.divider()

    st.info(
        "The first MVP focuses on Chinese sellers evaluating products "
        "for the Japanese market."
    )
    calculated_sentiment_score = 66
calculated_evidence_score = 70
detected_complaints = []
st.subheader("Market Evidence")

data_source = st.radio(
    "Select evidence source",
    ["Use sample dataset", "Upload CSV"],
    horizontal=True,
)

review_data = None

if data_source == "Use sample dataset":
    try:
        review_data = pd.read_csv("sample_reviews.csv")
        st.success(
            f"Sample evidence loaded successfully: "
            f"{len(review_data)} customer reviews"
        )
    except FileNotFoundError:
        st.error("sample_reviews.csv was not found.")

else:
    uploaded_file = st.file_uploader(
        "Upload customer review CSV",
        type=["csv"],
    )

    if uploaded_file is not None:
        review_data = pd.read_csv(uploaded_file)
        st.success(
            f"Uploaded evidence loaded successfully: "
            f"{len(review_data)} customer reviews"
        )

if review_data is not None:
    required_columns = {
        "review_id",
        "language",
        "review_text",
        "rating",
        "price_jpy",
    }

    missing_columns = required_columns - set(review_data.columns)

    if missing_columns:
        st.error(
            "Missing required columns: "
            + ", ".join(sorted(missing_columns))
        )
        review_data = None

    else:
        average_rating = review_data["rating"].mean()
        average_price = review_data["price_jpy"].mean()
        evidence_languages = review_data["language"].nunique()
        calculated_sentiment_score = round(
    (average_rating / 5) * 100
)

calculated_evidence_score = min(
    100,
    30 + len(review_data) * 3 + evidence_languages * 10,
)

complaint_topics = {
    "Noise": ["noisy", "noise", "音が少し大きい"],
    "Battery": ["battery", "バッテリー", "充電時間"],
    "Instructions": ["instructions", "説明書"],
    "Packaging": ["packaging", "damaged"],
}

combined_reviews = " ".join(
    review_data["review_text"]
    .fillna("")
    .astype(str)
    .str.lower()
    .tolist()
)

detected_complaints = []

for topic, keywords in complaint_topics.items():
    mention_count = sum(
        combined_reviews.count(keyword.lower())
        for keyword in keywords
    )

    if mention_count > 0:
        detected_complaints.append(
            {
                "topic": topic,
                "mentions": mention_count,
            }
        )

evidence_col1, evidence_col2, evidence_col3 = st.columns(3)

evidence_col1.metric(
    "Reviews",
    len(review_data),
)

evidence_col2.metric(
    "Average Rating",
    f"{average_rating:.2f}/5",
)

evidence_col3.metric(
    "Languages",
    evidence_languages,
)

with st.expander("Preview customer-review evidence"):
    st.dataframe(
        review_data,
        use_container_width=True,
        hide_index=True,
    )

st.divider()

if detected_complaints:
    st.subheader("Detected Customer Pain Points")

    complaint_columns = st.columns(
        len(detected_complaints)
    )

    for column, complaint in zip(
        complaint_columns,
        detected_complaints,
    ):
        column.warning(
            f"{complaint['topic']}: "
            f"{complaint['mentions']} mentions"
        )

with st.form("product_analysis_form"):
    st.subheader("Product Evaluation")

    col1, col2 = st.columns(2)

    with col1:
        product_name = st.text_input(
            "Product name",
            placeholder="Example: Portable neck fan",
        )

        expected_cost = st.number_input(
            f"Expected unit cost ({currency})",
            min_value=0.0,
            value=1200.0,
            step=100.0,
        )

        target_price = st.number_input(
            f"Proposed selling price ({currency})",
            min_value=0.0,
            value=3280.0,
            step=100.0,
        )

    with col2:
        demand_score = st.slider(
            "Demand signal",
            min_value=0,
            max_value=100,
            value=78,
        )

        sentiment_score = st.slider(
            "Customer review sentiment",
            min_value=0,
            max_value=100,
            value = calculated_sentiment_score,
        )

        competitor_gap_score = st.slider(
            "Competitor opportunity gap",
            min_value=0,
            max_value=100,
            value=81,
        )

        localization_score = st.slider(
            "Localization readiness",
            min_value=0,
            max_value=100,
            value=52,
        )

        evidence_score = st.slider(
            "Evidence confidence",
            min_value=0,
            max_value=100,
            value=calculated_evidence_score,
        )

    submitted = st.form_submit_button(
        "Analyze Product",
        use_container_width=True,
        type="primary",
    )

if submitted:
    if not product_name.strip():
        st.error("Please enter a product name.")

    elif target_price <= 0:
        st.error("The proposed selling price must be greater than zero.")

    else:
        gross_margin = (
            (target_price - expected_cost) / target_price
        ) * 100

        margin_score = max(
            0,
            min(100, gross_margin * 2),
        )

        opportunity_score = (
            demand_score * 0.25
            + sentiment_score * 0.20
            + competitor_gap_score * 0.15
            + margin_score * 0.20
            + localization_score * 0.10
            + evidence_score * 0.10
        )

        if evidence_score < 40:
            decision = "MORE EVIDENCE NEEDED"
            decision_color = "#F59E0B"
            explanation = (
                "The available evidence is not strong enough "
                "for a reliable launch decision."
            )

        elif opportunity_score >= 75 and localization_score >= 60:
            decision = "LAUNCH"
            decision_color = "#18A999"
            explanation = (
                "The product shows strong opportunity, acceptable readiness, "
                "and sufficient supporting evidence."
            )

        elif opportunity_score >= 55:
            decision = "IMPROVE"
            decision_color = "#F59E0B"
            explanation = (
                "The opportunity is promising, but product, pricing, "
                "localization, or evidence gaps should be addressed first."
            )

        else:
            decision = "AVOID"
            decision_color = "#E05260"
            explanation = (
                "Current market evidence does not support launching "
                "this product under the proposed conditions."
            )

        st.divider()
        st.subheader(f"Analysis Result: {product_name}")

        metric1, metric2, metric3, metric4 = st.columns(4)

        metric1.metric(
            "Opportunity Score",
            f"{opportunity_score:.1f}/100",
        )

        metric2.metric(
            "Decision",
            decision,
        )

        metric3.metric(
            "Gross Margin",
            f"{gross_margin:.1f}%",
        )

        metric4.metric(
            "Target Market",
            target_market,
        )

        st.markdown(
            f"""
            <div class="decision-box"
                 style="border-left-color: {decision_color};">
                <h3 style="color: {decision_color};">
                    {decision}
                </h3>
                <p>{explanation}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        chart_labels = [
            "Demand",
            "Sentiment",
            "Competitor Gap",
            "Margin",
            "Localization",
            "Evidence",
        ]

        chart_values = [
            demand_score,
            sentiment_score,
            competitor_gap_score,
            margin_score,
            localization_score,
            evidence_score,
        ]

        chart = go.Figure()

        chart.add_trace(
            go.Bar(
                x=chart_values,
                y=chart_labels,
                orientation="h",
                marker_color=[
                    "#356AE6",
                    "#18A999",
                    "#7C5CE7",
                    "#F59E0B",
                    "#E05260",
                    "#5B8DEF",
                ],
                text=[f"{value:.0f}" for value in chart_values],
                textposition="auto",
            )
        )

        chart.update_layout(
            title="Why This Decision",
            xaxis_title="Score",
            xaxis_range=[0, 100],
            height=420,
            margin=dict(l=20, r=20, t=60, b=20),
        )

        st.plotly_chart(
            chart,
            use_container_width=True,
        )

        st.subheader("Recommended Actions")

        if localization_score < 60:
            st.warning(
                "Improve Japanese localization, instructions, "
                "and market-specific product positioning."
            )

        if sentiment_score < 65:
            st.warning(
                "Investigate recurring customer complaints "
                "before committing inventory."
            )

        if margin_score < 60:
            st.warning(
                "Review the proposed price, unit cost, "
                "platform fees, and logistics expenses."
            )

        if evidence_score < 70:
            st.warning(
                "Collect more recent and diverse market evidence."
            )

        if (
            localization_score >= 60
            and sentiment_score >= 65
            and margin_score >= 60
            and evidence_score >= 70
        ):
            st.success(
                "The main indicators are acceptable. "
                "Proceed to a limited market validation."
            )

        st.caption(
            "This MVP provides decision support and does not replace "
            "legal, tax, customs, safety, or compliance advice."
        )

        complaint_summary = ", ".join(
            f"{item['topic']} ({item['mentions']} mentions)"
            for item in detected_complaints
        )

        report_text = f"""
LAUNCHLENS AI - MARKET ENTRY DECISION REPORT
=============================================

Product: {product_name}
Target Market: {target_market}
Currency: {currency}

DECISION SUMMARY
----------------
Decision: {decision}
Opportunity Score: {opportunity_score:.1f}/100
Gross Margin: {gross_margin:.1f}%
Evidence Confidence: {evidence_score}/100

COMPONENT SCORES
----------------
Demand Signal: {demand_score}/100
Customer Sentiment: {sentiment_score}/100
Competitor Opportunity Gap: {competitor_gap_score}/100
Margin Potential: {margin_score:.1f}/100
Localization Readiness: {localization_score}/100
Evidence Confidence: {evidence_score}/100

CUSTOMER PAIN POINTS
--------------------
{complaint_summary}

RECOMMENDATION
--------------
{explanation}

This report provides market decision support only. It does not replace
legal, tax, customs, safety, or regulatory advice.
"""

        safe_product_name = (
            product_name.strip()
            .replace(" ", "_")
            .replace("/", "_")
        )

        st.download_button(
            label="Download Market Entry Report",
            data=report_text,
            file_name=(
                f"LaunchLens_{safe_product_name}_Report.txt"
            ),
            mime="text/plain",
            use_container_width=True,
        )