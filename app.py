"""
Vertical Market Intelligence Scanner — Generates industry-specific market
intelligence briefs for sales professionals.

Built by CJ Fleming to demonstrate deep vertical market knowledge combined
with interactive tooling. Select an industry vertical and focus area to generate
a comprehensive Market Intelligence Brief covering market size, key players,
buyer behavior, budget cycles, technology adoption, competitive landscape,
recommended positioning, and conversation starters.

Usage:
    streamlit run app.py
"""

import streamlit as st

from data.verticals import ALL_VERTICALS, VERTICAL_NAMES, FOCUS_AREAS
from engine.brief_generator import generate_brief, get_regulatory_context


# ---------------------------------------------------------------------------
# Page Configuration — must be the first Streamlit command
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Vertical Market Intelligence Scanner",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Custom CSS for consistent styling across the application
# ---------------------------------------------------------------------------
st.markdown("""
<style>
    /* Section header styling for each brief section */
    .section-header {
        background: linear-gradient(90deg, #2c3e50, #3498db);
        color: white;
        padding: 8px 16px;
        border-radius: 6px;
        margin: 16px 0 8px 0;
        font-size: 1.1em;
    }

    /* AI readiness score gauge visualization */
    .ai-gauge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 16px;
        font-weight: bold;
        color: white;
        font-size: 1.1em;
    }
    .ai-low { background: #e74c3c; }
    .ai-mid { background: #f39c12; }
    .ai-high { background: #2ecc71; }

    /* Player card styling in the Key Players section */
    .player-card {
        background: #f8f9fa;
        border-left: 3px solid #3498db;
        padding: 8px 12px;
        margin: 4px 0;
        border-radius: 0 6px 6px 0;
        font-size: 0.95em;
    }

    /* Conversation starter card styling */
    .starter-card {
        background: #e8f6e8;
        border-left: 3px solid #2ecc71;
        padding: 10px 14px;
        margin: 6px 0;
        border-radius: 0 6px 6px 0;
    }

    /* Header accent bar for visual separation */
    .accent-bar {
        height: 4px;
        background: linear-gradient(90deg, #3498db, #2ecc71, #f39c12);
        border-radius: 2px;
        margin: 8px 0 16px 0;
    }

    /* Vendor card in competitive landscape */
    .vendor-card {
        background: #fff3e0;
        border-left: 3px solid #f39c12;
        padding: 8px 12px;
        margin: 4px 0;
        border-radius: 0 6px 6px 0;
    }
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Sidebar — App info, inputs, and navigation context
# ---------------------------------------------------------------------------
with st.sidebar:
    st.title("🔍 Market Intelligence Scanner")
    st.markdown('<div class="accent-bar"></div>', unsafe_allow_html=True)
    st.markdown(
        "Generate industry-specific market intelligence briefs to prepare "
        "for sales conversations with confidence."
    )
    st.markdown("---")

    # --- Primary Input: Industry Vertical Selection ---
    st.markdown("#### Select Industry Vertical")
    selected_vertical = st.selectbox(
        "Industry:",
        VERTICAL_NAMES,
        key="vertical_selector",
        label_visibility="collapsed",
    )

    # --- Secondary Input: Focus Area Selection ---
    st.markdown("#### Select Focus Area")
    selected_focus = st.selectbox(
        "Focus:",
        FOCUS_AREAS,
        key="focus_selector",
        label_visibility="collapsed",
    )

    st.markdown("---")

    # --- Generate Button ---
    generate_clicked = st.button(
        "🔍 Generate Intelligence Brief",
        key="generate_brief",
        use_container_width=True,
        type="primary",
    )

    st.markdown("---")
    st.markdown("#### Brief Sections")
    st.markdown(
        "1. Industry Overview\n"
        "2. Key Players\n"
        "3. Buyer Behavior Profile\n"
        "4. Budget Cycles\n"
        "5. Technology Adoption\n"
        "6. Competitive Landscape\n"
        "7. Recommended Positioning\n"
        "8. Conversation Starters"
    )
    st.markdown("---")
    st.markdown(
        "Built by **CJ Fleming** — 15+ years in media sales leadership. "
        "Columbia University AI certification."
    )


# ---------------------------------------------------------------------------
# Main Content Area — Brief Display
# ---------------------------------------------------------------------------
st.title("Vertical Market Intelligence Scanner")
st.markdown(
    "Select an industry vertical and focus area from the sidebar, then click "
    "**Generate Intelligence Brief** to produce a comprehensive market intelligence report."
)
st.markdown('<div class="accent-bar"></div>', unsafe_allow_html=True)

# Store the brief in session state so it persists across reruns
if "current_brief" not in st.session_state:
    st.session_state.current_brief = None
if "current_vertical" not in st.session_state:
    st.session_state.current_vertical = None
if "current_focus" not in st.session_state:
    st.session_state.current_focus = None

# Generate the brief when the button is clicked
if generate_clicked:
    vertical_data = ALL_VERTICALS[selected_vertical]
    brief = generate_brief(vertical_data, selected_focus)
    st.session_state.current_brief = brief
    st.session_state.current_vertical = selected_vertical
    st.session_state.current_focus = selected_focus

# Display the brief if one has been generated
if st.session_state.current_brief is not None:
    brief = st.session_state.current_brief
    meta = brief["metadata"]

    # --- Brief Header ---
    st.markdown(
        f"## {meta['vertical_icon']} {meta['vertical_name']} — Market Intelligence Brief"
    )
    st.markdown(f"**Focus Area:** {meta['focus_area']} | **Sections:** {meta['sections_count']}")
    st.markdown('<div class="accent-bar"></div>', unsafe_allow_html=True)

    # ===================================================================
    # SECTION 1: Industry Overview
    # ===================================================================
    overview = brief["industry_overview"]
    st.markdown(
        '<div class="section-header">1. Industry Overview</div>',
        unsafe_allow_html=True,
    )

    # Market size and growth rate displayed as prominent metrics
    col_size, col_growth = st.columns(2)
    col_size.metric("Market Size", overview["market_size"])
    col_growth.metric("Growth Rate", overview["growth_rate"])

    # Key trends as a bulleted list
    st.markdown("**Key Trends:**")
    for trend in overview["key_trends"]:
        st.markdown(f"- {trend}")

    # If summarized, note how many trends were omitted
    if not overview["expanded"] and overview["trend_count_total"] > len(overview["key_trends"]):
        omitted = overview["trend_count_total"] - len(overview["key_trends"])
        st.caption(f"Showing top {len(overview['key_trends'])} of {overview['trend_count_total']} trends. Change focus area for full detail.")

    st.markdown("---")

    # ===================================================================
    # SECTION 2: Key Players
    # ===================================================================
    players = brief["key_players"]
    st.markdown(
        '<div class="section-header">2. Key Players</div>',
        unsafe_allow_html=True,
    )

    # Display players in a two-column layout for better use of space
    col_left, col_right = st.columns(2)
    for i, player in enumerate(players["players"]):
        target_col = col_left if i % 2 == 0 else col_right
        with target_col:
            st.markdown(
                f'<div class="player-card">'
                f'<strong>{i+1}. {player["name"]}</strong><br/>'
                f'{player["positioning"]}'
                f'</div>',
                unsafe_allow_html=True,
            )

    if not players["expanded"]:
        st.caption(f"Showing top {len(players['players'])} of {players['total_count']} players.")

    st.markdown("---")

    # ===================================================================
    # SECTION 3: Buyer Behavior Profile
    # ===================================================================
    behavior = brief["buyer_behavior"]
    st.markdown(
        '<div class="section-header">3. Buyer Behavior Profile</div>',
        unsafe_allow_html=True,
    )

    # Primary buyers displayed as an expandable list
    st.markdown("**Primary Buyers:**")
    for buyer in behavior["primary_buyers"]:
        st.markdown(f"- {buyer}")

    # Decision timeline as a prominent metric
    st.metric("Decision Timeline", behavior["decision_timeline"])

    # Expanded details: buying process narrative and key motivators
    if behavior.get("buying_process"):
        st.markdown("**Buying Process:**")
        st.markdown(behavior["buying_process"])

    if behavior.get("key_motivators"):
        st.markdown("**Key Purchase Motivators:**")
        for motivator in behavior["key_motivators"]:
            st.markdown(f"- {motivator}")

    st.markdown("---")

    # ===================================================================
    # SECTION 4: Budget Cycles
    # ===================================================================
    budget = brief["budget_cycles"]
    st.markdown(
        '<div class="section-header">4. Budget Cycles</div>',
        unsafe_allow_html=True,
    )

    st.markdown(f"**Fiscal Year:** {budget['fiscal_year']}")

    # Best times to approach — the most actionable piece of budget cycle intel
    st.markdown("**Best Times to Approach:**")
    for time_window in budget["best_times_to_approach"]:
        st.success(f"✅ {time_window}")

    # Expanded details: budget setting process, worst times, budget holders
    if budget.get("budget_setting"):
        st.markdown(f"**Budget Setting:** {budget['budget_setting']}")

    if budget.get("worst_times"):
        st.warning(f"⚠️ **Worst Times:** {budget['worst_times']}")

    if budget.get("budget_holders"):
        st.markdown(f"**Budget Holders:** {budget['budget_holders']}")

    st.markdown("---")

    # ===================================================================
    # SECTION 5: Technology Adoption
    # ===================================================================
    tech = brief["technology_adoption"]
    st.markdown(
        '<div class="section-header">5. Technology Adoption</div>',
        unsafe_allow_html=True,
    )

    # AI Readiness Score — color-coded gauge visualization
    ai_score = tech["ai_readiness_score"]
    if ai_score >= 7:
        gauge_class = "ai-high"
        gauge_label = "High"
    elif ai_score >= 5:
        gauge_class = "ai-mid"
        gauge_label = "Moderate"
    else:
        gauge_class = "ai-low"
        gauge_label = "Low"

    st.markdown(
        f'**AI Readiness Score:** '
        f'<span class="ai-gauge {gauge_class}">{ai_score}/10 — {gauge_label}</span>',
        unsafe_allow_html=True,
    )

    # AI readiness detail (expanded only)
    if tech.get("ai_readiness_detail"):
        st.markdown(f"*{tech['ai_readiness_detail']}*")

    # Current stack and emerging tools in two columns
    col_current, col_emerging = st.columns(2)

    with col_current:
        st.markdown("**Current Technology Stack:**")
        for tool in tech.get("current_stack", []):
            st.markdown(f"- {tool}")

    with col_emerging:
        st.markdown("**Emerging Tools & Trends:**")
        for tool in tech.get("emerging_tools", []):
            st.markdown(f"- 🔮 {tool}")

    st.markdown("---")

    # ===================================================================
    # SECTION 6: Competitive Landscape
    # ===================================================================
    competitive = brief["competitive_landscape"]
    st.markdown(
        '<div class="section-header">6. Competitive Landscape</div>',
        unsafe_allow_html=True,
    )

    # Vendor cards with market share and differentiator
    for vendor in competitive["major_vendors"]:
        st.markdown(
            f'<div class="vendor-card">'
            f'<strong>{vendor["name"]}</strong> — {vendor["share"]}<br/>'
            f'<em>Differentiator: {vendor["differentiator"]}</em>'
            f'</div>',
            unsafe_allow_html=True,
        )

    # Market dynamics narrative (expanded only)
    if competitive.get("market_dynamics"):
        st.markdown("**Market Dynamics:**")
        st.markdown(competitive["market_dynamics"])

    st.markdown("---")

    # ===================================================================
    # SECTION 7: Recommended Positioning
    # ===================================================================
    positioning = brief["recommended_positioning"]
    st.markdown(
        '<div class="section-header">7. Recommended Positioning</div>',
        unsafe_allow_html=True,
    )

    # Primary positioning angle — the single most important takeaway
    st.info(f"**Primary Angle:** {positioning['primary_angle']}")

    # Value propositions as actionable bullets
    st.markdown("**Key Value Propositions:**")
    for vp in positioning["value_props"]:
        st.markdown(f"- ✅ {vp}")

    # Pitfalls to avoid (expanded only)
    if positioning.get("avoid"):
        st.warning(f"**Avoid:** {positioning['avoid']}")

    st.markdown("---")

    # ===================================================================
    # SECTION 8: Conversation Starters
    # ===================================================================
    starters = brief["conversation_starters"]
    st.markdown(
        '<div class="section-header">8. Conversation Starters</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        "Use these industry-specific opening questions to demonstrate credibility "
        "and spark meaningful discovery conversations."
    )

    for i, question in enumerate(starters["questions"], 1):
        st.markdown(
            f'<div class="starter-card">'
            f'<strong>Q{i}:</strong> {question}'
            f'</div>',
            unsafe_allow_html=True,
        )

    if not starters["expanded"]:
        st.caption(f"Showing {len(starters['questions'])} of {starters['total_count']} conversation starters.")

    # ===================================================================
    # BONUS: Regulatory Environment (when focus area is Regulatory)
    # ===================================================================
    if st.session_state.current_focus == "Regulatory Environment":
        st.markdown("---")
        st.markdown(
            '<div class="section-header">Bonus: Regulatory Environment Deep Dive</div>',
            unsafe_allow_html=True,
        )

        reg_context = get_regulatory_context(st.session_state.current_vertical)

        # Regulatory bodies
        st.markdown("**Key Regulatory Bodies:**")
        for body in reg_context.get("regulatory_bodies", []):
            st.markdown(f"- 🏛️ {body}")

        # Key regulations
        st.markdown("**Key Regulations:**")
        for reg in reg_context.get("key_regulations", []):
            st.markdown(f"- 📜 {reg}")

        # Impact on buying behavior
        if reg_context.get("compliance_impact_on_buying"):
            st.markdown("**Impact on Buying Behavior:**")
            st.markdown(reg_context["compliance_impact_on_buying"])

        # Sales tip
        if reg_context.get("sales_tip"):
            st.success(f"**Sales Tip:** {reg_context['sales_tip']}")

else:
    # --- Empty State: show a helpful prompt when no brief has been generated ---
    st.markdown("### 👈 Select a vertical and focus area to get started")
    st.markdown(
        "This tool generates comprehensive market intelligence briefs covering "
        "8 dimensions of vertical market knowledge. Each brief is tailored to "
        "your selected focus area, giving expanded detail on the topics that "
        "matter most for your sales conversation."
    )

    # Show available verticals as a visual grid
    st.markdown("#### Available Verticals")
    vert_cols = st.columns(4)
    for i, (name, data) in enumerate(ALL_VERTICALS.items()):
        with vert_cols[i % 4]:
            st.markdown(f"**{data['icon']} {name}**")

    st.markdown("#### Focus Areas")
    focus_cols = st.columns(5)
    focus_icons = ["🏢", "👤", "💰", "💻", "📋"]
    for i, (focus, icon) in enumerate(zip(FOCUS_AREAS, focus_icons)):
        with focus_cols[i]:
            st.markdown(f"**{icon} {focus}**")
