# 🔍 Vertical Market Intelligence Scanner

[![Python](https://img.shields.io/badge/Python-3.9+-3776ab?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-ff4b4b?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Verticals](https://img.shields.io/badge/Verticals-8%20Industries-blue?style=flat-square)]()

**Generate industry-specific market intelligence briefs for sales preparation.** Select a vertical and focus area to get a comprehensive brief covering market size, key players, buyer behavior, budget cycles, technology adoption, competitive landscape, positioning guidance, and conversation starters.

---

## Vertical Coverage

```mermaid
graph TD
    A[Vertical Market Intel Scanner] --> B[Media & Entertainment]
    A --> C[Sports & Fitness]
    A --> D[Financial Services]
    A --> E[Healthcare]
    A --> F[Retail & CPG]
    A --> G[Technology / SaaS]
    A --> H[Automotive]
    A --> I[Telecommunications]

    B --> J[Focus Areas]
    C --> J
    D --> J
    E --> J
    F --> J
    G --> J
    H --> J
    I --> J

    J --> K[Competitive Landscape]
    J --> L[Buyer Behavior]
    J --> M[Budget Cycles]
    J --> N[Technology Trends]
    J --> O[Regulatory Environment]

    K --> P[Market Intelligence Brief]
    L --> P
    M --> P
    N --> P
    O --> P
```

---

## Sample Brief Excerpt

**Vertical:** Media & Entertainment | **Focus:** Competitive Landscape

```
┌─────────────────────────────────────────────────────────────────┐
│  🎬 MEDIA & ENTERTAINMENT — MARKET INTELLIGENCE BRIEF          │
│  Focus: Competitive Landscape                                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. INDUSTRY OVERVIEW                                           │
│  ├── Market Size:  $2.5 trillion globally (2025)                │
│  ├── Growth Rate:  5.4% CAGR through 2028                      │
│  └── Key Trends:   Streaming fragmentation, ad-supported tiers, │
│                    first-party data, AI personalization          │
│                                                                  │
│  2. KEY PLAYERS (Top 10)                                        │
│  ├── Netflix — 280M+ subs, ad tier + live events                │
│  ├── Disney — Content powerhouse, streaming + sports            │
│  ├── Comcast — Linear-to-streaming transition                   │
│  └── ... 7 more                                                 │
│                                                                  │
│  3. BUYER BEHAVIOR                                              │
│  ├── Primary: CMO, SVP Ad Sales, Head of Ad Tech               │
│  ├── Timeline: 60-120 days mid-market; 6-12 mo enterprise      │
│  └── Process: Committee-driven, 4-7 stakeholders                │
│                                                                  │
│  4. BUDGET CYCLES                                               │
│  ├── FY: Calendar year (most); Oct-Sep (some studios)           │
│  ├── Best: Jan-Feb (new budgets), Apr-May (pre-upfront)         │
│  └── Avoid: Jul-Aug (slowdown), Dec (freeze)                    │
│                                                                  │
│  5. TECHNOLOGY ADOPTION                                         │
│  ├── AI Readiness: 7/10 (High)                                  │
│  ├── Stack: Google Ad Manager, The Trade Desk, Salesforce       │
│  └── Emerging: Clean rooms, attention metrics, GenAI creative   │
│                                                                  │
│  6. COMPETITIVE LANDSCAPE                                       │
│  ├── The Trade Desk — ~18% programmatic, CTV/OTT leader        │
│  ├── Google DV360 — ~35% programmatic, YouTube integration      │
│  └── Nielsen — Under challenge from iSpot, VideoAmp             │
│                                                                  │
│  7. RECOMMENDED POSITIONING                                     │
│  └── "Unified audience strategy across linear, digital,         │
│       and streaming"                                             │
│                                                                  │
│  8. CONVERSATION STARTERS                                       │
│  └── "With 200+ streaming services competing, how are you       │
│       differentiating your audience proposition?"                │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## Brief Sections

| # | Section | What It Covers |
|---|---------|---------------|
| 1 | **Industry Overview** | Market size, growth rate, key macro trends |
| 2 | **Key Players** | Top 10 companies with competitive positioning |
| 3 | **Buyer Behavior Profile** | Who buys, how they buy, decision timelines |
| 4 | **Budget Cycles** | Fiscal years, budget setting, best/worst approach windows |
| 5 | **Technology Adoption** | Current stack, emerging tools, AI readiness score (1-10) |
| 6 | **Competitive Landscape** | Major vendors, market share, differentiation |
| 7 | **Recommended Positioning** | Primary angle, value props, pitfalls to avoid |
| 8 | **Conversation Starters** | 5 industry-specific opening questions |

---

## Quick Start

```bash
# Clone the repository
git clone https://github.com/cjf-iii/vertical-market-intel.git
cd vertical-market-intel

# Run the app (creates venv, installs deps, launches Streamlit)
chmod +x run.sh
./run.sh
```

Or manually:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

---

## Project Structure

```
vertical-market-intel/
├── app.py                        # Streamlit app — input selection + brief rendering
├── data/
│   └── verticals.py              # 8 detailed vertical profiles with all data points
├── engine/
│   └── brief_generator.py        # Combines vertical data + focus area into brief
├── requirements.txt              # streamlit only
├── run.sh                        # One-command launcher
└── README.md
```

---

## About the Author

**CJ Fleming** — Media sales leader with 15+ years of experience across enterprise ad tech, sports media, and digital advertising. Columbia University AI certification. This tool reflects deep vertical market knowledge built from selling across Media, Sports, Financial Services, Healthcare, Retail, Technology, Automotive, and Telecommunications verticals.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-CJ%20Fleming-0077b5?style=flat-square&logo=linkedin)](https://linkedin.com/in/cjfleming)
[![GitHub](https://img.shields.io/badge/GitHub-cjf--iii-181717?style=flat-square&logo=github)](https://github.com/cjf-iii)
