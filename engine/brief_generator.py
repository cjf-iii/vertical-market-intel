"""
Brief generator engine that combines vertical market data with a selected
focus area to produce structured Market Intelligence Briefs.

The generator takes a vertical profile (from data/verticals.py) and a focus area
(e.g., "Competitive Landscape", "Buyer Behavior") and produces a comprehensive
brief with all eight sections. The focus area controls which sections receive
expanded detail and which get summary treatment.

All output is returned as structured dictionaries that the Streamlit app
renders into formatted displays.
"""

from typing import Dict, List, Any


# ---------------------------------------------------------------------------
# Focus area weighting — controls which brief sections get expanded detail
# based on the user's selected focus area. A weight of 1.0 means full detail;
# lower weights mean summary treatment.
# ---------------------------------------------------------------------------
FOCUS_WEIGHTS = {
    "Competitive Landscape": {
        "industry_overview": 0.7,
        "key_players": 1.0,
        "buyer_behavior": 0.6,
        "budget_cycles": 0.5,
        "technology_adoption": 0.7,
        "competitive_landscape": 1.0,
        "recommended_positioning": 1.0,
        "conversation_starters": 0.8,
    },
    "Buyer Behavior": {
        "industry_overview": 0.6,
        "key_players": 0.7,
        "buyer_behavior": 1.0,
        "budget_cycles": 1.0,
        "technology_adoption": 0.6,
        "competitive_landscape": 0.7,
        "recommended_positioning": 1.0,
        "conversation_starters": 1.0,
    },
    "Budget Cycles": {
        "industry_overview": 0.5,
        "key_players": 0.6,
        "buyer_behavior": 0.8,
        "budget_cycles": 1.0,
        "technology_adoption": 0.5,
        "competitive_landscape": 0.6,
        "recommended_positioning": 0.8,
        "conversation_starters": 0.8,
    },
    "Technology Trends": {
        "industry_overview": 0.7,
        "key_players": 0.6,
        "buyer_behavior": 0.6,
        "budget_cycles": 0.5,
        "technology_adoption": 1.0,
        "competitive_landscape": 0.8,
        "recommended_positioning": 0.8,
        "conversation_starters": 0.7,
    },
    "Regulatory Environment": {
        "industry_overview": 0.8,
        "key_players": 0.6,
        "buyer_behavior": 0.7,
        "budget_cycles": 0.6,
        "technology_adoption": 0.7,
        "competitive_landscape": 0.7,
        "recommended_positioning": 1.0,
        "conversation_starters": 0.8,
    },
}


def generate_brief(vertical: Dict, focus_area: str) -> Dict[str, Any]:
    """
    Generate a complete Market Intelligence Brief for the given vertical
    and focus area.

    Args:
        vertical: A vertical profile dict from data/verticals.py
        focus_area: One of the FOCUS_AREAS strings (e.g., "Competitive Landscape")

    Returns:
        A dict with eight sections, each containing structured data ready for
        rendering. Sections with higher focus weights include expanded detail.
        Keys:
            - metadata: Brief metadata (vertical name, focus area, generated date)
            - industry_overview: Market size, growth, trends
            - key_players: Top companies with positioning
            - buyer_behavior: Buyer profiles, process, timeline
            - budget_cycles: Fiscal year, timing, best/worst periods
            - technology_adoption: Stack, emerging tools, AI readiness
            - competitive_landscape: Vendors, share, dynamics
            - recommended_positioning: Angle, value props, pitfalls
            - conversation_starters: Opening questions
    """
    # Retrieve the focus weights for this focus area — determines which
    # sections receive expanded vs. summary treatment
    weights = FOCUS_WEIGHTS.get(focus_area, {k: 0.7 for k in FOCUS_WEIGHTS["Competitive Landscape"]})

    brief = {}

    # --- Metadata Section ---
    # Provides context for the brief header and export
    brief["metadata"] = {
        "vertical_name": vertical["name"],
        "vertical_icon": vertical.get("icon", ""),
        "focus_area": focus_area,
        "sections_count": 8,
    }

    # --- Section 1: Industry Overview ---
    brief["industry_overview"] = _build_industry_overview(
        vertical["overview"],
        expanded=(weights["industry_overview"] >= 0.7),
    )

    # --- Section 2: Key Players ---
    brief["key_players"] = _build_key_players(
        vertical["key_players"],
        expanded=(weights["key_players"] >= 0.7),
    )

    # --- Section 3: Buyer Behavior Profile ---
    brief["buyer_behavior"] = _build_buyer_behavior(
        vertical["buyer_behavior"],
        expanded=(weights["buyer_behavior"] >= 0.7),
    )

    # --- Section 4: Budget Cycles ---
    brief["budget_cycles"] = _build_budget_cycles(
        vertical["budget_cycles"],
        expanded=(weights["budget_cycles"] >= 0.7),
    )

    # --- Section 5: Technology Adoption ---
    brief["technology_adoption"] = _build_technology_adoption(
        vertical["technology_adoption"],
        expanded=(weights["technology_adoption"] >= 0.7),
    )

    # --- Section 6: Competitive Landscape ---
    brief["competitive_landscape"] = _build_competitive_landscape(
        vertical["competitive_landscape"],
        expanded=(weights["competitive_landscape"] >= 0.7),
    )

    # --- Section 7: Recommended Positioning ---
    brief["recommended_positioning"] = _build_positioning(
        vertical["recommended_positioning"],
        expanded=(weights["recommended_positioning"] >= 0.7),
    )

    # --- Section 8: Conversation Starters ---
    brief["conversation_starters"] = _build_conversation_starters(
        vertical["conversation_starters"],
        expanded=(weights["conversation_starters"] >= 0.7),
    )

    return brief


def _build_industry_overview(overview: Dict, expanded: bool) -> Dict:
    """
    Build the Industry Overview section from the vertical's overview data.
    When expanded, includes all trends. When summarized, includes top 3 trends.
    """
    trends = overview["key_trends"]
    if not expanded:
        # In summary mode, show only the top 3 trends
        trends = trends[:3]

    return {
        "title": "Industry Overview",
        "market_size": overview["market_size"],
        "growth_rate": overview["growth_rate"],
        "key_trends": trends,
        "expanded": expanded,
        "trend_count_total": len(overview["key_trends"]),
    }


def _build_key_players(players: List[Dict], expanded: bool) -> Dict:
    """
    Build the Key Players section. When expanded, shows all 10 players with
    detailed positioning. When summarized, shows top 5 with brief positioning.
    """
    display_players = players if expanded else players[:5]

    return {
        "title": "Key Players",
        "players": display_players,
        "expanded": expanded,
        "total_count": len(players),
    }


def _build_buyer_behavior(behavior: Dict, expanded: bool) -> Dict:
    """
    Build the Buyer Behavior Profile section. When expanded, includes all
    buyer personas, full process description, and key motivators. When
    summarized, includes primary buyers and timeline only.
    """
    result = {
        "title": "Buyer Behavior Profile",
        "primary_buyers": behavior["primary_buyers"],
        "decision_timeline": behavior["decision_timeline"],
        "expanded": expanded,
    }

    if expanded:
        # Include the full buying process narrative and motivators
        result["buying_process"] = behavior["buying_process"]
        result["key_motivators"] = behavior["key_motivators"]

    return result


def _build_budget_cycles(cycles: Dict, expanded: bool) -> Dict:
    """
    Build the Budget Cycles section. When expanded, includes fiscal year details,
    all approach windows, worst times, and budget holder breakdown. When summarized,
    includes best times to approach and fiscal year only.
    """
    result = {
        "title": "Budget Cycles",
        "fiscal_year": cycles["fiscal_year"],
        "best_times_to_approach": cycles["best_times_to_approach"],
        "expanded": expanded,
    }

    if expanded:
        result["budget_setting"] = cycles["budget_setting"]
        result["worst_times"] = cycles["worst_times"]
        result["budget_holders"] = cycles["budget_holders"]

    return result


def _build_technology_adoption(tech: Dict, expanded: bool) -> Dict:
    """
    Build the Technology Adoption section. Always includes AI readiness score.
    When expanded, shows full current stack, emerging tools, and detailed AI
    readiness commentary. When summarized, shows top tools and score only.
    """
    result = {
        "title": "Technology Adoption",
        "ai_readiness_score": tech["ai_readiness_score"],
        "expanded": expanded,
    }

    if expanded:
        result["current_stack"] = tech["current_stack"]
        result["emerging_tools"] = tech["emerging_tools"]
        result["ai_readiness_detail"] = tech["ai_readiness_detail"]
    else:
        # Show abbreviated versions of current and emerging tech
        result["current_stack"] = tech["current_stack"][:3]
        result["emerging_tools"] = tech["emerging_tools"][:3]

    return result


def _build_competitive_landscape(landscape: Dict, expanded: bool) -> Dict:
    """
    Build the Competitive Landscape section. When expanded, shows all vendors
    with market share, differentiators, and market dynamics narrative. When
    summarized, shows top 3 vendors and brief dynamics.
    """
    vendors = landscape["major_vendors"] if expanded else landscape["major_vendors"][:3]

    result = {
        "title": "Competitive Landscape",
        "major_vendors": vendors,
        "expanded": expanded,
        "total_vendor_count": len(landscape["major_vendors"]),
    }

    if expanded:
        result["market_dynamics"] = landscape["market_dynamics"]

    return result


def _build_positioning(positioning: Dict, expanded: bool) -> Dict:
    """
    Build the Recommended Positioning section. When expanded, includes full
    value props, avoid pitfalls, and primary angle. Always includes the
    primary angle as it's the most actionable element.
    """
    result = {
        "title": "Recommended Positioning",
        "primary_angle": positioning["primary_angle"],
        "value_props": positioning["value_props"],
        "expanded": expanded,
    }

    if expanded:
        result["avoid"] = positioning["avoid"]

    return result


def _build_conversation_starters(starters: List[str], expanded: bool) -> Dict:
    """
    Build the Conversation Starters section. When expanded, shows all 5
    starters. When summarized, shows 3.
    """
    display_starters = starters if expanded else starters[:3]

    return {
        "title": "Conversation Starters",
        "questions": display_starters,
        "expanded": expanded,
        "total_count": len(starters),
    }


def get_regulatory_context(vertical_name: str) -> Dict:
    """
    Generate regulatory environment context for a given vertical.

    This is used when the focus area is "Regulatory Environment" to provide
    additional context beyond the standard brief sections. Each vertical
    has specific regulatory bodies, key regulations, and compliance
    considerations that sales reps should understand.

    Args:
        vertical_name: The name of the vertical (e.g., "Media & Entertainment")

    Returns:
        Dict with regulatory bodies, key regulations, compliance tips,
        and impact on buying behavior.
    """
    # Regulatory context database — provides industry-specific regulatory
    # intelligence that sales reps need for credible conversations
    regulatory_data = {
        "Media & Entertainment": {
            "regulatory_bodies": ["FCC", "FTC", "EU Digital Services Act", "COPPA (children's content)"],
            "key_regulations": [
                "FCC media ownership rules — limit cross-ownership of TV, radio, newspapers",
                "COPPA — strict rules on data collection from children under 13 (impacts kids' content)",
                "EU Digital Services Act — content moderation requirements for streaming platforms",
                "GDPR/CCPA — data privacy impacts on targeted advertising and audience measurement",
                "Section 230 — liability protections for user-generated content platforms",
            ],
            "compliance_impact_on_buying": (
                "Data privacy regulations are the #1 factor reshaping media ad tech purchases. "
                "Cookie deprecation and consent requirements are driving investment in first-party "
                "data infrastructure and privacy-safe measurement solutions."
            ),
            "sales_tip": (
                "Position privacy compliance as a competitive advantage, not a cost. Show how your "
                "solution helps media companies monetize audiences in a post-cookie, consent-first world."
            ),
        },
        "Sports & Fitness": {
            "regulatory_bodies": ["State Gaming Commissions", "FTC", "NCAA (NIL rules)", "IOC/WADA"],
            "key_regulations": [
                "State-by-state sports betting regulations — 38+ states legal, each with unique rules",
                "NIL (Name, Image, Likeness) regulations — vary by state and NCAA evolving rules",
                "FTC endorsement guidelines — disclosure requirements for athlete partnerships",
                "Data privacy for wearable health/fitness data (FTC, emerging state laws)",
                "Title IX compliance — impacts university sports marketing and sponsorship",
            ],
            "compliance_impact_on_buying": (
                "Sports betting legalization is creating a regulatory patchwork that drives demand "
                "for compliance technology. NIL rule changes are creating new marketing opportunities "
                "but require careful legal navigation."
            ),
            "sales_tip": (
                "Understand which states your prospect operates in and the specific betting/NIL "
                "regulations in those markets. Show that your solution handles multi-state compliance."
            ),
        },
        "Financial Services": {
            "regulatory_bodies": ["SEC", "FDIC", "OCC", "CFPB", "FINRA", "FinCEN", "EU EBA"],
            "key_regulations": [
                "Dodd-Frank Act — systemic risk oversight, stress testing, Volcker Rule",
                "Bank Secrecy Act / AML — anti-money laundering compliance requirements",
                "GDPR / CCPA — data privacy impacting customer data usage and AI models",
                "SEC AI guidance — emerging rules on AI in trading, advisory, and credit decisions",
                "Basel III/IV — capital requirements affecting technology investment capacity",
                "Open Banking (PSD2 in EU, Section 1033 in US) — data sharing mandates",
            ],
            "compliance_impact_on_buying": (
                "Compliance is the single largest cost center in financial services ($270B+ globally). "
                "Every technology purchase must pass regulatory review. AI model risk management "
                "(SR 11-7 guidance) is adding new requirements for explainability and bias testing."
            ),
            "sales_tip": (
                "Lead with compliance credentials (SOC 2, PCI DSS, GDPR). Financial services buyers "
                "will not have a second meeting if you cannot demonstrate regulatory awareness in "
                "the first conversation."
            ),
        },
        "Healthcare": {
            "regulatory_bodies": ["FDA", "CMS", "HHS/OCR (HIPAA)", "ONC", "State medical boards"],
            "key_regulations": [
                "HIPAA — patient data privacy and security requirements (non-negotiable)",
                "FDA 21 CFR Part 11 — electronic records and digital signatures for clinical",
                "21st Century Cures Act — interoperability mandates, information blocking rules",
                "MACRA/MIPS — quality-based reimbursement tied to technology adoption metrics",
                "FDA AI/ML framework — pre-market review for AI-enabled medical devices",
                "Stark Law / Anti-Kickback — restrictions on referral relationships (impacts vendor deals)",
            ],
            "compliance_impact_on_buying": (
                "HIPAA compliance is table stakes — no healthcare organization will evaluate a vendor "
                "without BAA (Business Associate Agreement) capability. FDA clearance requirements "
                "for clinical AI tools add 12-24 months to product development cycles."
            ),
            "sales_tip": (
                "Have your HIPAA compliance documentation, BAA template, and SOC 2 report ready "
                "for the first call. Mention EHR integration (Epic/Cerner) within the first 5 minutes. "
                "Clinical validation data beats feature lists."
            ),
        },
        "Retail & CPG": {
            "regulatory_bodies": ["FTC", "FDA (food/cosmetics)", "CPSC", "State AGs", "EU Digital Markets Act"],
            "key_regulations": [
                "FTC guidelines on endorsements and reviews — impacts influencer marketing",
                "CCPA/CPRA — California privacy law affecting customer data and loyalty programs",
                "EU Digital Markets Act — impacts how brands sell through gatekeeper platforms",
                "FDA food labeling requirements — impacts DTC food and supplement marketing",
                "Supply chain transparency laws (Uyghur Forced Labor Prevention Act, EU due diligence)",
            ],
            "compliance_impact_on_buying": (
                "Privacy regulations are reshaping retail data strategies. CCPA/CPRA and state "
                "privacy laws are driving investment in consent management and first-party data. "
                "Supply chain transparency requirements are increasing demand for traceability technology."
            ),
            "sales_tip": (
                "Position data compliance as a revenue enabler, not a cost. Retailers with strong "
                "privacy practices build more consumer trust, which drives loyalty program signups "
                "and first-party data collection."
            ),
        },
        "Technology / SaaS": {
            "regulatory_bodies": ["FTC", "EU Commission (DMA/DSA)", "NIST", "State AGs", "SEC (for public cos)"],
            "key_regulations": [
                "EU AI Act — first comprehensive AI regulation; risk-based classification system",
                "GDPR — data privacy impacting product design, data processing, and AI training",
                "SOC 2 Type II — de facto security standard for SaaS vendor evaluation",
                "EU Digital Markets Act — impacts platform companies (Apple, Google, Meta)",
                "SEC cybersecurity disclosure rules — public companies must report breaches within 4 days",
                "Executive Order on AI Safety — federal AI standards and evaluation requirements",
            ],
            "compliance_impact_on_buying": (
                "Security certifications (SOC 2, ISO 27001) are now table stakes for enterprise SaaS "
                "purchases. The EU AI Act is creating new compliance requirements for AI-powered products. "
                "GDPR and data residency requirements affect cloud architecture decisions."
            ),
            "sales_tip": (
                "Lead with your security certifications and data handling practices. Tech buyers "
                "increasingly require SOC 2 Type II before they will even schedule a demo. "
                "If selling AI-powered products, be prepared to discuss EU AI Act classification."
            ),
        },
        "Automotive": {
            "regulatory_bodies": ["NHTSA", "EPA", "EU Commission", "CARB (California)", "UNECE"],
            "key_regulations": [
                "NHTSA autonomous vehicle guidelines — evolving framework for ADAS and self-driving",
                "EPA emissions standards — driving EV transition timeline and compliance costs",
                "EU CO2 fleet emission targets — fines for exceeding fleet average emissions",
                "UNECE WP.29 — cybersecurity requirements for connected vehicles (mandatory in EU)",
                "California Advanced Clean Cars II — 100% ZEV sales mandate by 2035",
                "Right-to-repair legislation — impacts dealer service model and data access",
            ],
            "compliance_impact_on_buying": (
                "Emissions regulations are the primary driver of EV investment — OEMs face billions "
                "in fines for non-compliance. Connected vehicle cybersecurity regulations (UNECE) "
                "are creating new requirements for software security in vehicles. Right-to-repair "
                "laws threaten the dealer service revenue model."
            ),
            "sales_tip": (
                "Understand the regulatory timeline for your prospect's primary markets. European "
                "OEMs face stricter emission rules than US counterparts. Position technology that "
                "helps meet regulatory deadlines rather than technology for technology's sake."
            ),
        },
        "Telecommunications": {
            "regulatory_bodies": ["FCC", "NTIA", "EU BEREC", "ITU", "State PUCs"],
            "key_regulations": [
                "FCC spectrum allocation — 5G spectrum auctions and sharing frameworks",
                "Universal Service Fund — rural broadband subsidy programs (BEAD, ACP successor)",
                "Net neutrality — regulatory uncertainty affecting network management practices",
                "CPNI (Customer Proprietary Network Information) — telecom-specific privacy rules",
                "EU European Electronic Communications Code — framework for telecom regulation",
                "STIR/SHAKEN — caller ID authentication mandates to combat robocalls",
            ],
            "compliance_impact_on_buying": (
                "Spectrum policy and broadband subsidies directly impact capital allocation decisions. "
                "Net neutrality regulatory uncertainty affects how telcos manage network traffic and "
                "invest in quality-of-service technology. CPNI rules constrain how subscriber data "
                "can be used for advertising and monetization."
            ),
            "sales_tip": (
                "Telco executives track FCC proceedings closely. Demonstrating awareness of current "
                "regulatory proceedings (spectrum auctions, broadband funding programs) establishes "
                "credibility. Position solutions that work within CPNI constraints for data monetization."
            ),
        },
    }

    return regulatory_data.get(vertical_name, {
        "regulatory_bodies": ["Contact vertical specialist for details"],
        "key_regulations": ["Industry-specific regulations apply — research required"],
        "compliance_impact_on_buying": "Regulatory environment impacts purchasing decisions in this vertical.",
        "sales_tip": "Research the specific regulatory bodies and compliance requirements before outreach.",
    })
