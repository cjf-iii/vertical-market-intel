"""
Detailed vertical market profiles for 8 industry verticals.

Each vertical contains comprehensive intelligence data across multiple dimensions:
- overview: Market size, growth rate, key macro trends
- key_players: Top 10 companies with positioning descriptions
- buyer_behavior: Who buys, how they buy, decision timelines, personas
- budget_cycles: When budgets are set, fiscal year patterns, best times to approach
- technology_adoption: Current stack, emerging tools, AI readiness score (1-10)
- competitive_landscape: Major vendors, market share estimates, differentiation factors
- recommended_positioning: How to position your product for this vertical
- conversation_starters: 5 industry-specific opening questions for sales outreach

Data is representative and based on publicly available industry reports and
common knowledge from media and advertising sales contexts.
"""

# ---------------------------------------------------------------------------
# 1. MEDIA & ENTERTAINMENT
# ---------------------------------------------------------------------------
MEDIA_ENTERTAINMENT = {
    "name": "Media & Entertainment",
    "icon": "🎬",
    "overview": {
        "market_size": "$2.5 trillion globally (2025)",
        "growth_rate": "5.4% CAGR through 2028",
        "key_trends": [
            "Streaming fragmentation — 200+ services competing for attention; consumers averaging 4.5 subscriptions",
            "Ad-supported tiers surging — Netflix, Disney+, Max all launched ad tiers; AVOD projected to reach $70B by 2027",
            "First-party data becoming critical as cookie deprecation eliminates third-party targeting",
            "AI-powered content recommendation and ad personalization driving 15-25% engagement improvements",
            "Sports rights driving the next wave of streaming competition (NFL, NBA, FIFA deals)",
            "Creator economy blurring lines between UGC and premium content — $250B creator market by 2027",
        ],
    },
    "key_players": [
        {"name": "Netflix", "positioning": "Largest global streamer (280M+ subs), expanding into ad tier and live events"},
        {"name": "Disney (Disney+/Hulu/ESPN)", "positioning": "Content powerhouse combining streaming, linear, and sports rights"},
        {"name": "Comcast (Peacock/NBCU)", "positioning": "Linear-to-streaming transition leader with strong news and sports"},
        {"name": "Warner Bros Discovery (Max)", "positioning": "Premium content library; restructuring around profitability"},
        {"name": "Paramount Global", "positioning": "Legacy studio navigating merger/acquisition; strong IP catalog"},
        {"name": "Amazon (Prime Video/MGM)", "positioning": "Streaming as retail ecosystem driver; Thursday Night Football"},
        {"name": "Apple TV+", "positioning": "Premium original content strategy; device ecosystem integration"},
        {"name": "Fox Corporation", "positioning": "News and sports focused; linear-first strategy with Tubi for AVOD"},
        {"name": "Spotify", "positioning": "Audio streaming leader expanding into video podcasts and audiobooks"},
        {"name": "YouTube (Google)", "positioning": "Largest ad-supported video platform; YouTube TV growing in live TV"},
    ],
    "buyer_behavior": {
        "primary_buyers": [
            "Chief Marketing Officer (CMO) — Brand and audience strategy",
            "SVP/VP of Ad Sales — Revenue operations and monetization",
            "Head of Ad Tech / Programmatic — Platform and technology decisions",
            "VP of Content Strategy — Content investment and distribution",
        ],
        "buying_process": (
            "Typically committee-driven with 4-7 stakeholders. Technical evaluation "
            "(ad ops, engineering) precedes business approval (finance, legal). "
            "Proof-of-concept or pilot phase is common for deals over $500K. "
            "Procurement involvement increases at $1M+ deal sizes."
        ),
        "decision_timeline": "60-120 days for mid-market; 6-12 months for enterprise",
        "key_motivators": [
            "Audience monetization efficiency",
            "Cross-platform measurement and attribution",
            "First-party data activation",
            "Competitive differentiation in content delivery",
        ],
    },
    "budget_cycles": {
        "fiscal_year": "Majority operate on calendar year (Jan-Dec); some studios on Oct-Sep",
        "budget_setting": "Q3-Q4 planning for next calendar year; upfront season (May-June) drives ad commitments",
        "best_times_to_approach": [
            "January-February — New budgets allocated, teams ready to evaluate",
            "April-May — Pre-upfront season, ad sales teams need tools for presentation",
            "September-October — Planning for next year begins; RFP season opens",
        ],
        "worst_times": "July-August (industry slowdown, executives on vacation); December (budget freeze)",
        "budget_holders": "CMO office (marketing tech); CRO office (ad tech); CTO office (infrastructure)",
    },
    "technology_adoption": {
        "current_stack": [
            "Ad servers: Google Ad Manager, FreeWheel",
            "DSPs/SSPs: The Trade Desk, Magnite, PubMatic",
            "CRM: Salesforce, HubSpot",
            "Analytics: Nielsen, Comscore, Adobe Analytics",
            "CMS: WordPress VIP, Arc Publishing, Brightcove",
            "CDP: Segment, Treasure Data, mParticle",
        ],
        "emerging_tools": [
            "AI-powered content recommendation engines (Recombee, Amazon Personalize)",
            "Clean room solutions (InfoSum, Habu, LiveRamp)",
            "Attention metrics platforms (Adelaide, Lumen)",
            "Generative AI for ad creative (Pencil, Omneky)",
            "Server-side ad insertion (SSAI) for streaming",
        ],
        "ai_readiness_score": 7,
        "ai_readiness_detail": (
            "Media companies are early adopters of AI for content recommendations and "
            "ad targeting. However, many legacy broadcasters still rely on manual workflows "
            "for ad operations. Streaming-native companies score 8-9; legacy linear companies "
            "score 4-5. The gap is closing rapidly as ad-supported tiers force modernization."
        ),
    },
    "competitive_landscape": {
        "major_vendors": [
            {"name": "The Trade Desk", "share": "~18% of programmatic", "differentiator": "CTV/OTT leadership, UID 2.0"},
            {"name": "Google DV360", "share": "~35% of programmatic", "differentiator": "Scale and YouTube integration"},
            {"name": "Magnite", "share": "~12% of SSP market", "differentiator": "CTV-first supply-side platform"},
            {"name": "FreeWheel (Comcast)", "share": "Premium video ad serving", "differentiator": "Linear + digital unification"},
            {"name": "Nielsen", "share": "Legacy measurement leader", "differentiator": "Currency standard (under challenge)"},
        ],
        "market_dynamics": (
            "Measurement fragmentation is the biggest competitive battleground. Nielsen's "
            "monopoly is under assault from alternatives (iSpot, VideoAmp, Comscore). "
            "The shift to CTV/OTT is reshuffling vendor market share. Clean rooms and "
            "privacy-safe data collaboration are the next frontier."
        ),
    },
    "recommended_positioning": {
        "primary_angle": (
            "Position as enabling the 'unified audience strategy' across linear, digital, "
            "and streaming — the #1 pain point for media companies managing fragmented tech stacks."
        ),
        "value_props": [
            "Reduce audience overlap and wasted spend across platforms",
            "Activate first-party data at scale in a privacy-compliant way",
            "Provide cross-platform attribution that satisfies both advertisers and internal teams",
            "Accelerate the linear-to-streaming transition without losing ad revenue",
        ],
        "avoid": (
            "Don't lead with generic 'digital transformation' messaging — media companies "
            "are past that. Be specific about measurable outcomes: CPM lift, sell-through "
            "rate improvement, or time-to-report reduction."
        ),
    },
    "conversation_starters": [
        "With 200+ streaming services competing for attention, how are you differentiating your audience proposition to advertisers?",
        "The shift to ad-supported tiers is creating new inventory — how is your ad ops team scaling to manage that without adding headcount?",
        "First-party data is becoming the new currency — what's your strategy for activating subscriber data for ad targeting?",
        "Nielsen alternatives like iSpot and VideoAmp are gaining traction — are you evaluating new measurement currencies for your upfront deals?",
        "AI-powered ad personalization is showing 15-25% engagement lifts — is that something your product team is exploring for your ad-supported tier?",
    ],
}

# ---------------------------------------------------------------------------
# 2. SPORTS & FITNESS
# ---------------------------------------------------------------------------
SPORTS_FITNESS = {
    "name": "Sports & Fitness",
    "icon": "🏆",
    "overview": {
        "market_size": "$620 billion globally (2025)",
        "growth_rate": "6.2% CAGR through 2028",
        "key_trends": [
            "Sports media rights are the most valuable content asset — NFL, NBA, FIFA deals exceeding $100B total",
            "Sports betting integration is transforming the fan experience and creating new data monetization opportunities",
            "Direct-to-consumer streaming by leagues (NBA League Pass, MLS Season Pass via Apple TV)",
            "Real-time data and analytics becoming table stakes for both team operations and fan engagement",
            "Wearable technology and connected fitness creating massive first-party data sets",
            "NIL (Name, Image, Likeness) deals reshaping college sports marketing ($1.2B market)",
        ],
    },
    "key_players": [
        {"name": "ESPN (Disney)", "positioning": "Dominant sports media brand; launching standalone streaming 2025"},
        {"name": "NFL", "positioning": "Most valuable sports league globally; pioneering multi-platform distribution"},
        {"name": "NBA", "positioning": "Global expansion leader; innovative with DTC streaming and data partnerships"},
        {"name": "Peloton", "positioning": "Connected fitness leader; pivoting from hardware to content/platform"},
        {"name": "Nike", "positioning": "DTC transformation leader; massive data ecosystem across apps and retail"},
        {"name": "DraftKings / FanDuel", "positioning": "Sports betting duopoly; driving fan engagement and data monetization"},
        {"name": "Sportradar", "positioning": "B2B sports data and integrity solutions provider"},
        {"name": "Apple (MLS/Friday Night Baseball)", "positioning": "Using sports rights to drive Apple TV+ subscriptions"},
        {"name": "Amazon (Thursday Night Football)", "positioning": "Sports as Prime membership retention strategy"},
        {"name": "Fanatics", "positioning": "Sports merchandising monopoly expanding into betting and collectibles"},
    ],
    "buyer_behavior": {
        "primary_buyers": [
            "Chief Revenue Officer (CRO) — Sponsorship and advertising revenue",
            "VP of Marketing / Fan Engagement — Brand and fan experience",
            "Head of Data & Analytics — Data infrastructure and insights",
            "VP of Digital / DTC — Direct-to-consumer channel strategy",
        ],
        "buying_process": (
            "Relationship-heavy industry where personal connections matter. Decision cycles "
            "are often tied to season schedules — off-season is when tech decisions get made. "
            "League-level decisions (e.g., NBA league-wide) can take 12+ months. Team-level "
            "decisions are faster (30-90 days) but often require league approval."
        ),
        "decision_timeline": "30-90 days for team-level; 6-18 months for league-level",
        "key_motivators": [
            "Fan engagement and retention metrics",
            "Sponsorship revenue optimization",
            "Real-time data for in-game experiences",
            "DTC conversion and subscriber growth",
        ],
    },
    "budget_cycles": {
        "fiscal_year": "Varies by league: NFL (April-March), NBA (July-June), MLB (Nov-Oct), teams often calendar year",
        "budget_setting": "Off-season planning 2-3 months before season start; sponsorship renewals 6 months before season",
        "best_times_to_approach": [
            "February-March — NFL off-season, teams evaluating tech for next season",
            "June-July — NBA/NHL off-season, MLB all-star break reflection",
            "October-November — End of MLB/NFL regular season, planning for next year",
        ],
        "worst_times": "During playoffs (all focus on operations); Super Bowl week (chaos)",
        "budget_holders": "CRO office (revenue tech); CMO office (fan engagement); CTO office (data infrastructure)",
    },
    "technology_adoption": {
        "current_stack": [
            "Ticketing: Ticketmaster, SeatGeek, AXS",
            "CRM: Salesforce (dominant in sports), Microsoft Dynamics",
            "Analytics: Tableau, Power BI, custom dashboards",
            "Fan engagement: Vibes, Braze, Attentive",
            "Data platforms: AWS, Snowflake, Databricks",
            "Broadcast: EVS, Viz.ai, Hawk-Eye (for tracking)",
        ],
        "emerging_tools": [
            "Computer vision for player tracking and broadcast enhancement (Second Spectrum, Hawkeye)",
            "AI-powered dynamic pricing for tickets and concessions",
            "Augmented reality fan experiences (stadium and at-home)",
            "Sports betting data APIs and real-time odds integration",
            "Generative AI for personalized highlight reels and content",
        ],
        "ai_readiness_score": 6,
        "ai_readiness_detail": (
            "Top-tier leagues (NFL, NBA, Premier League) are highly data-driven with dedicated "
            "analytics departments. Mid-market teams and college programs lag significantly. "
            "Sports betting has accelerated real-time data infrastructure. Wearable data is "
            "abundant but underutilized for commercial purposes due to player privacy concerns."
        ),
    },
    "competitive_landscape": {
        "major_vendors": [
            {"name": "Sportradar", "share": "~40% of sports data B2B", "differentiator": "Official league data partnerships"},
            {"name": "Stats Perform", "share": "~25% of sports data", "differentiator": "AI-powered analytics and Opta data"},
            {"name": "Second Spectrum", "share": "NBA official tracking", "differentiator": "Computer vision player tracking"},
            {"name": "Salesforce (Sports Cloud)", "share": "CRM leader in sports", "differentiator": "Fan 360 platform"},
            {"name": "Genius Sports", "share": "NFL official data partner", "differentiator": "Betting and media data integration"},
        ],
        "market_dynamics": (
            "Sports data is consolidating around a few major providers with exclusive league "
            "partnerships. The convergence of media rights, betting data, and fan engagement "
            "is creating new platform opportunities. Teams are increasingly building in-house "
            "data science capabilities."
        ),
    },
    "recommended_positioning": {
        "primary_angle": (
            "Position around 'fan lifetime value optimization' — connecting ticketing, "
            "merchandise, media, and betting data into a single view of the fan that "
            "drives sponsorship revenue and DTC growth."
        ),
        "value_props": [
            "Unify fan data across touchpoints (stadium, app, streaming, betting)",
            "Quantify sponsorship ROI with attribution beyond logo placement",
            "Enable real-time personalization during live events",
            "Activate undermonetized fan segments (casual viewers, cord-cutters)",
        ],
        "avoid": (
            "Don't treat sports organizations like generic enterprises. Speak their language: "
            "fans (not users), sponsorship (not advertising), game day (not product launch). "
            "Respect the emotional, tribal nature of sports fandom in your positioning."
        ),
    },
    "conversation_starters": [
        "With sports betting now legal in 38 states, how are you thinking about integrating betting data into your fan engagement strategy?",
        "The NBA's new media deal is worth $76B — how is that shift in rights value changing your approach to audience data and monetization?",
        "We're seeing teams that unify ticketing, merch, and app data increase per-fan revenue by 30% — is fan data unification on your roadmap?",
        "NIL deals are creating a new class of sports influencers — how is your marketing team adapting to leverage athlete-driven content?",
        "Real-time AI highlights are increasing engagement 40% on social — is that something your content team is exploring for in-season?",
    ],
}

# ---------------------------------------------------------------------------
# 3. FINANCIAL SERVICES
# ---------------------------------------------------------------------------
FINANCIAL_SERVICES = {
    "name": "Financial Services",
    "icon": "🏦",
    "overview": {
        "market_size": "$28.5 trillion globally (2025)",
        "growth_rate": "6.0% CAGR through 2028",
        "key_trends": [
            "Embedded finance integrating financial services into non-financial platforms (BNPL, insurance APIs)",
            "AI/ML adoption for fraud detection, credit scoring, personalized advisory, and risk management",
            "Open banking and API-first architecture enabling new fintech partnerships",
            "Regulatory technology (RegTech) spending surging as compliance costs exceed $270B globally",
            "Digital wallet and payment ecosystem competition (Apple Pay, Google Pay, PayPal, crypto)",
            "Wealth management democratization through robo-advisors and fractional investing",
        ],
    },
    "key_players": [
        {"name": "JPMorgan Chase", "positioning": "Largest US bank; $15B+ annual tech spend; AI-first strategy"},
        {"name": "Goldman Sachs", "positioning": "Institutional powerhouse expanding into consumer (Marcus) and platforms"},
        {"name": "BlackRock", "positioning": "Largest asset manager ($10T+ AUM); Aladdin platform dominates risk analytics"},
        {"name": "Visa / Mastercard", "positioning": "Payment network duopoly; expanding into B2B payments and data services"},
        {"name": "PayPal / Venmo", "positioning": "Digital payments leader; 400M+ accounts; commerce platform ambitions"},
        {"name": "Stripe", "positioning": "Developer-first payments infrastructure; powering internet economy"},
        {"name": "Fidelity Investments", "positioning": "Retail brokerage leader; early mover in crypto and digital assets"},
        {"name": "Charles Schwab", "positioning": "Mass-market wealth management; TD Ameritrade integration complete"},
        {"name": "Block (Square/Cash App)", "positioning": "SMB payments + consumer finance; Bitcoin integration"},
        {"name": "Robinhood", "positioning": "Democratized investing for millennials/Gen Z; expanding product suite"},
    ],
    "buyer_behavior": {
        "primary_buyers": [
            "Chief Technology Officer (CTO) — Platform and infrastructure decisions",
            "Chief Risk Officer (CRO) — Risk management and compliance technology",
            "Chief Data Officer (CDO) — Data infrastructure, analytics, AI/ML",
            "Head of Digital / Digital Transformation — Customer experience technology",
        ],
        "buying_process": (
            "Highly regulated buying process. Vendor risk assessment, security audit, and "
            "compliance review are mandatory — often adding 3-6 months to the cycle. "
            "Procurement teams are powerful gatekeepers. Proof-of-concept with synthetic data "
            "is common. SOC 2 Type II and relevant financial certifications are table stakes."
        ),
        "decision_timeline": "90-180 days for mid-market fintech; 12-24 months for large banks",
        "key_motivators": [
            "Regulatory compliance and risk reduction",
            "Customer experience modernization",
            "Operational efficiency and cost reduction",
            "Competitive response to fintech disruptors",
        ],
    },
    "budget_cycles": {
        "fiscal_year": "Most banks: calendar year. Some (Goldman, Morgan Stanley) have different fiscal calendars",
        "budget_setting": "Q3-Q4 planning for next year; mid-year reviews in June-July for reallocation",
        "best_times_to_approach": [
            "January-March — New budgets live, transformation projects kicking off",
            "June-July — Mid-year budget review, opportunity to capture reallocated funds",
            "September-October — Planning season begins for next fiscal year",
        ],
        "worst_times": "Quarter-end (March, June, September, December) — teams focused on closing books",
        "budget_holders": "CTO office (platform); CRO office (risk/compliance); CDO office (data/AI)",
    },
    "technology_adoption": {
        "current_stack": [
            "Core banking: FIS, Fiserv, Temenos, Jack Henry",
            "CRM: Salesforce Financial Services Cloud",
            "Risk: SAS, Moody's Analytics, Palantir",
            "Cloud: AWS (dominant), Azure, Google Cloud",
            "Data: Snowflake, Databricks, Informatica",
            "Security: Splunk, CrowdStrike, Palo Alto Networks",
        ],
        "emerging_tools": [
            "Large language models for document processing and customer service (Bloomberg GPT, custom models)",
            "Real-time fraud detection with graph neural networks",
            "Blockchain/DLT for settlement and custody (DTCC, Paxos)",
            "Embedded finance APIs (Plaid, MX, Yodlee)",
            "Quantum computing research for portfolio optimization (IBM, Google partnerships)",
        ],
        "ai_readiness_score": 8,
        "ai_readiness_detail": (
            "Financial services is one of the most AI-advanced verticals. Top banks spend "
            "$1B+ annually on AI/ML. JPMorgan alone has 2,000+ AI/ML engineers. However, "
            "regulatory constraints slow deployment — models require explainability (no black "
            "boxes), bias audits, and ongoing monitoring. Community banks and credit unions "
            "score 3-4 on AI readiness."
        ),
    },
    "competitive_landscape": {
        "major_vendors": [
            {"name": "FIS", "share": "~25% core banking", "differentiator": "Scale and breadth across banking lifecycle"},
            {"name": "Fiserv", "share": "~20% core banking", "differentiator": "Clover POS + merchant acquiring integration"},
            {"name": "Temenos", "share": "Global core banking leader", "differentiator": "Cloud-native, composable banking"},
            {"name": "Plaid", "share": "Open banking leader", "differentiator": "12,000+ bank connections, developer-friendly"},
            {"name": "Palantir (Foundry)", "share": "Growing in banking AML/KYC", "differentiator": "Ontology-based data platform"},
        ],
        "market_dynamics": (
            "Core banking modernization is a $30B+ market but moves slowly due to regulatory "
            "risk. Fintech disruptors are forcing incumbents to modernize or partner. The "
            "biggest opportunity is in the 'composable banking' layer — APIs that let banks "
            "assemble best-of-breed capabilities without ripping out core systems."
        ),
    },
    "recommended_positioning": {
        "primary_angle": (
            "Position around 'compliance-first innovation' — the #1 concern for financial "
            "services buyers is that new technology won't create regulatory risk. Lead with "
            "security certifications, audit trails, and explainability before features."
        ),
        "value_props": [
            "Reduce compliance costs while improving detection accuracy",
            "Modernize customer experience without core system risk",
            "Activate data assets for personalization within regulatory guardrails",
            "Accelerate time-to-market for new products with API-first architecture",
        ],
        "avoid": (
            "Never lead with 'move fast and break things' messaging. Financial services buyers "
            "value stability, security, and compliance above speed. Always reference SOC 2, "
            "PCI DSS, GDPR, and relevant financial regulations in early conversations."
        ),
    },
    "conversation_starters": [
        "With embedded finance projected to reach $7T by 2030, how is your team evaluating API-first architecture to participate in that ecosystem?",
        "JPMorgan is spending $15B annually on technology — how does your tech investment strategy compare to peers, and where are you seeing the best ROI?",
        "Regulatory compliance costs now exceed $270B industry-wide — are you exploring RegTech solutions to automate compliance workflows?",
        "GenAI is transforming document processing in banking — is your team piloting LLMs for credit analysis or customer service, and how are you managing model risk?",
        "Open banking adoption is accelerating — what's your strategy for data sharing and partnership through APIs while maintaining customer trust?",
    ],
}

# ---------------------------------------------------------------------------
# 4. HEALTHCARE
# ---------------------------------------------------------------------------
HEALTHCARE = {
    "name": "Healthcare",
    "icon": "🏥",
    "overview": {
        "market_size": "$12.2 trillion globally (2025)",
        "growth_rate": "7.5% CAGR through 2028",
        "key_trends": [
            "Telehealth has plateaued but virtual-first care models are maturing (Teladoc, Amazon Clinic)",
            "AI diagnostics receiving FDA clearances at accelerating rates (600+ AI-enabled devices cleared)",
            "Value-based care transition shifting reimbursement from volume to outcomes",
            "Interoperability mandates (21st Century Cures Act) forcing data sharing between systems",
            "Drug discovery AI cutting development timelines by 30-50% in early trials",
            "Consumer health data from wearables creating new longitudinal health datasets",
        ],
    },
    "key_players": [
        {"name": "UnitedHealth Group (Optum)", "positioning": "Largest health company; payer + provider + tech integration"},
        {"name": "CVS Health (Aetna)", "positioning": "Retail health + insurance convergence; Oak Street Health acquisition"},
        {"name": "HCA Healthcare", "positioning": "Largest for-profit hospital system; data-driven operations leader"},
        {"name": "Epic Systems", "positioning": "Dominant EHR platform (~38% market share); ecosystem gatekeeper"},
        {"name": "Pfizer", "positioning": "Pharma giant leveraging mRNA platform and AI for drug discovery"},
        {"name": "Johnson & Johnson", "positioning": "Medical devices + pharma; MedTech innovation leader"},
        {"name": "Amazon Health", "positioning": "One Medical + pharmacy + clinic — disrupting primary care"},
        {"name": "Teladoc Health", "positioning": "Virtual care leader; integrating with health systems"},
        {"name": "Veeva Systems", "positioning": "Cloud platform for life sciences; CRM and regulatory dominance"},
        {"name": "Illumina", "positioning": "Genomics leader; precision medicine enabler"},
    ],
    "buyer_behavior": {
        "primary_buyers": [
            "Chief Information Officer (CIO) — IT infrastructure and EHR decisions",
            "Chief Medical Officer (CMO) — Clinical technology and AI diagnostics",
            "Chief Financial Officer (CFO) — Revenue cycle and cost management",
            "VP of Population Health — Value-based care technology",
        ],
        "buying_process": (
            "Extremely long sales cycles with heavy clinical validation requirements. "
            "Clinical champions are essential — physicians must advocate for adoption. "
            "EHR integration (typically Epic or Cerner/Oracle Health) is a non-negotiable "
            "requirement. HIPAA compliance, BAA agreements, and security audits are mandatory. "
            "Group Purchasing Organizations (GPOs) and value analysis committees add layers."
        ),
        "decision_timeline": "6-18 months for clinical tech; 12-36 months for enterprise infrastructure",
        "key_motivators": [
            "Clinical outcome improvement (quality metrics)",
            "Revenue cycle optimization and cost reduction",
            "Regulatory compliance (HIPAA, CMS, MACRA)",
            "Physician and staff satisfaction / burnout reduction",
        ],
    },
    "budget_cycles": {
        "fiscal_year": "Most health systems: calendar year or July-June. Pharma: varies widely",
        "budget_setting": "Capital budgets set Q3-Q4 for next year; operational budgets reviewed quarterly",
        "best_times_to_approach": [
            "January-March — New capital budgets available, CIOs evaluating priorities",
            "July-August — Mid-year for calendar FY or start of new FY for July-June systems",
            "October-November — Planning for next year; HIMSS conference season begins",
        ],
        "worst_times": "December (budget freeze); April-May (HIMSS hangover, decision fatigue)",
        "budget_holders": "CIO office (IT); CMO office (clinical tech); CFO office (revenue cycle)",
    },
    "technology_adoption": {
        "current_stack": [
            "EHR: Epic (dominant), Oracle Health (Cerner), MEDITECH",
            "Revenue cycle: Waystar, R1 RCM, Change Healthcare",
            "Imaging: Nuance (Microsoft), Sectra, Change Healthcare",
            "Telehealth: Teladoc, Amwell, built-in EHR modules",
            "Population health: Arcadia, Health Catalyst, Innovaccer",
            "Cloud: AWS (GovCloud), Azure (healthcare), Google Cloud (health)",
        ],
        "emerging_tools": [
            "Ambient AI clinical documentation (Nuance DAX, Abridge, Suki)",
            "AI-powered radiology and pathology diagnostics (Viz.ai, Paige AI)",
            "Predictive analytics for readmission risk and deterioration",
            "Digital therapeutics (FDA-cleared software as treatment)",
            "Generative AI for clinical trial matching and protocol design",
        ],
        "ai_readiness_score": 5,
        "ai_readiness_detail": (
            "Healthcare AI adoption is bifurcated: large academic medical centers and "
            "health systems (Mayo, Cleveland Clinic, Kaiser) are advanced (score 7-8), "
            "while community hospitals and rural facilities remain on legacy systems "
            "(score 2-3). Regulatory requirements for AI in clinical settings (FDA "
            "clearance, clinical validation) slow adoption. Ambient documentation AI "
            "is the current 'killer app' with rapid adoption."
        ),
    },
    "competitive_landscape": {
        "major_vendors": [
            {"name": "Epic Systems", "share": "~38% of US hospital EHR", "differentiator": "Ecosystem lock-in, integration breadth"},
            {"name": "Oracle Health (Cerner)", "share": "~22% of US hospital EHR", "differentiator": "Cloud migration, federal contracts"},
            {"name": "Nuance (Microsoft)", "share": "Clinical AI documentation leader", "differentiator": "DAX ambient listening, Dragon Medical"},
            {"name": "Veeva Systems", "share": "Dominant in life sciences CRM", "differentiator": "Industry cloud for pharma/biotech"},
            {"name": "Health Catalyst", "share": "Analytics leader for health systems", "differentiator": "DOS platform for value-based care"},
        ],
        "market_dynamics": (
            "Epic's dominance creates a 'walled garden' effect — vendors must integrate with "
            "Epic's App Orchard to access 60%+ of the market. Interoperability mandates "
            "(FHIR APIs) are slowly opening data access. The biggest emerging opportunity "
            "is AI-assisted clinical workflows — a $50B+ market by 2030."
        ),
    },
    "recommended_positioning": {
        "primary_angle": (
            "Position around 'clinical workflow enhancement' — not replacing clinicians, "
            "but giving them time back. Physician burnout is at 63% and is the #1 concern "
            "for health system executives. Any tool that reduces documentation burden wins."
        ),
        "value_props": [
            "Reduce physician documentation burden by X hours per week",
            "Improve clinical outcomes with evidence-based decision support",
            "Integrate seamlessly with Epic/Cerner (EHR compatibility is non-negotiable)",
            "Demonstrate ROI through reduced readmissions, shorter LOS, or improved quality scores",
        ],
        "avoid": (
            "Never position as 'replacing' clinicians or clinical judgment. Healthcare buyers "
            "are extremely sensitive to AI overreach claims. Always frame as 'augmenting' or "
            "'supporting' clinical decision-making. HIPAA compliance must be established in "
            "the first conversation, not buried in appendices."
        ),
    },
    "conversation_starters": [
        "Physician burnout is at 63% nationally — what is your organization doing to reduce documentation burden, and have you evaluated ambient AI documentation tools?",
        "With 600+ FDA-cleared AI devices now on the market, how is your clinical team evaluating AI-assisted diagnostics for radiology or pathology?",
        "The 21st Century Cures Act interoperability rules are in full effect — how is your team handling data sharing requirements, and is it creating new opportunities or mainly compliance headaches?",
        "Value-based care contracts now represent what percentage of your revenue? And how are you using technology to track quality metrics and manage population health?",
        "Amazon is aggressively entering healthcare with One Medical and pharmacy — how is that affecting your competitive strategy for patient acquisition and retention?",
    ],
}

# ---------------------------------------------------------------------------
# 5. RETAIL & CPG
# ---------------------------------------------------------------------------
RETAIL_CPG = {
    "name": "Retail & CPG",
    "icon": "🛒",
    "overview": {
        "market_size": "$31.3 trillion globally (2025)",
        "growth_rate": "4.8% CAGR through 2028",
        "key_trends": [
            "Retail media networks (RMNs) are the fastest-growing ad channel — $60B in 2025, projected $100B by 2027",
            "Unified commerce replacing omnichannel — seamless inventory, pricing, and experience across all channels",
            "AI-powered demand forecasting and dynamic pricing becoming competitive necessities",
            "Social commerce through TikTok Shop, Instagram, and live shopping growing 30%+ annually",
            "Private label expansion squeezing national brands — now 20%+ of grocery sales",
            "Sustainability and supply chain transparency becoming purchasing criteria for 60%+ of consumers",
        ],
    },
    "key_players": [
        {"name": "Amazon", "positioning": "E-commerce dominant + largest retail media network ($46B ad revenue)"},
        {"name": "Walmart", "positioning": "Omnichannel leader; Walmart Connect RMN growing 25%+ annually"},
        {"name": "Procter & Gamble", "positioning": "Largest CPG advertiser ($8B+ annual ad spend); data-driven marketing leader"},
        {"name": "Unilever", "positioning": "Global CPG; pioneering AI for demand forecasting and sustainability"},
        {"name": "Target", "positioning": "Roundel RMN; loyalty program data driving personalization"},
        {"name": "Costco", "positioning": "Membership model with exceptional loyalty; launching ad business"},
        {"name": "Kroger", "positioning": "Grocery leader; 84.51 data science subsidiary for shopper insights"},
        {"name": "Shopify", "positioning": "Commerce platform for DTC brands; expanding enterprise upmarket"},
        {"name": "Instacart", "positioning": "Grocery delivery + Instacart Ads RMN; rich purchase intent data"},
        {"name": "Nestle", "positioning": "Global food/beverage; heavy investment in DTC and AI supply chain"},
    ],
    "buyer_behavior": {
        "primary_buyers": [
            "Chief Marketing Officer (CMO) — Brand strategy, advertising, retail media",
            "VP of E-Commerce / Digital — Online sales channel and marketplace strategy",
            "Chief Supply Chain Officer (CSCO) — Logistics, inventory, demand planning",
            "Head of Shopper Insights / Analytics — Consumer data and personalization",
        ],
        "buying_process": (
            "Speed matters in retail — decisions are faster than financial services or healthcare. "
            "Pilot-first culture: 'show me results in 30-60 days.' Heavy emphasis on measurable "
            "ROI, particularly ROAS (return on ad spend) and incremental lift. Joint Business "
            "Plans (JBPs) between retailers and CPG brands create co-investment opportunities."
        ),
        "decision_timeline": "30-90 days for mid-market; 3-6 months for enterprise",
        "key_motivators": [
            "Measurable ROAS and incremental sales lift",
            "First-party data monetization and activation",
            "Supply chain efficiency and cost reduction",
            "Customer acquisition cost (CAC) reduction",
        ],
    },
    "budget_cycles": {
        "fiscal_year": "Most retailers: calendar year or Feb-Jan (Walmart: Feb-Jan, Target: Feb-Jan). CPG: typically calendar year",
        "budget_setting": "Q3-Q4 planning; JBPs negotiated Aug-Oct for next year",
        "best_times_to_approach": [
            "January-February — Post-holiday analysis, new budget allocation",
            "May-June — Pre-back-to-school planning, mid-year budget review",
            "August-September — Holiday planning (biggest investment period of the year)",
        ],
        "worst_times": "November-December (all hands on deck for holiday); Week of NRF conference (January) is chaotic",
        "budget_holders": "CMO office (marketing/media); CSCO office (supply chain tech); CDO office (data/analytics)",
    },
    "technology_adoption": {
        "current_stack": [
            "Commerce: Shopify, Salesforce Commerce Cloud, Adobe Commerce",
            "Retail media: CitrusAd, Criteo, Epsilon (Publicis)",
            "CDP: Treasure Data, Tealium, Salesforce CDP",
            "Supply chain: Blue Yonder, Manhattan Associates, Oracle SCM",
            "POS: Square, Toast (food service), NCR Voyix",
            "Analytics: Dunnhumby, IRI (Circana), Nielsen IQ",
        ],
        "emerging_tools": [
            "Generative AI for product descriptions, creative, and personalization at scale",
            "Computer vision for shelf analytics and checkout-free stores (Trigo, Grabango)",
            "Clean room solutions for retailer-CPG data collaboration (LiveRamp, Snowflake)",
            "AI demand sensing replacing traditional forecasting (Relex, o9 Solutions)",
            "Retail media measurement and attribution (Incremental, LiveRamp)",
        ],
        "ai_readiness_score": 7,
        "ai_readiness_detail": (
            "Retail is ahead of most verticals in AI adoption for demand forecasting, "
            "personalization, and pricing. Amazon, Walmart, and Target have world-class "
            "data science teams. CPG companies are investing heavily in AI for marketing "
            "mix modeling and creative optimization. Mid-market retailers and DTC brands "
            "score 4-5 due to limited data infrastructure."
        ),
    },
    "competitive_landscape": {
        "major_vendors": [
            {"name": "Criteo", "share": "~20% retail media tech", "differentiator": "Commerce media platform at scale"},
            {"name": "CitrusAd (Epsilon)", "share": "White-label RMN leader", "differentiator": "Powering retailer-owned ad businesses"},
            {"name": "Shopify", "share": "~30% of US e-commerce (non-Amazon)", "differentiator": "Merchant ecosystem and simplicity"},
            {"name": "Blue Yonder", "share": "Supply chain planning leader", "differentiator": "AI-driven demand forecasting"},
            {"name": "Circana (IRI + NPD)", "share": "CPG analytics leader", "differentiator": "Point-of-sale data and market sizing"},
        ],
        "market_dynamics": (
            "Retail media is the biggest growth story — retailers are becoming media companies. "
            "Amazon's $46B ad business proves the model; every major retailer is building an RMN. "
            "The challenge: measurement standardization. CPG brands are demanding consistent "
            "metrics across RMNs (similar to digital ad industry's viewability standardization)."
        ),
    },
    "recommended_positioning": {
        "primary_angle": (
            "Position around 'retail media performance' — the hottest topic in retail. Every "
            "retailer wants to monetize their first-party data through an ad business, and "
            "every CPG brand wants to prove ROAS on retail media spend."
        ),
        "value_props": [
            "Enable retail media monetization with measurable closed-loop attribution",
            "Reduce customer acquisition cost through first-party data targeting",
            "Optimize supply chain with AI-driven demand sensing (reduce stockouts 30%+)",
            "Unify online and in-store customer data for true unified commerce",
        ],
        "avoid": (
            "Don't treat all retailers the same. A $50B omnichannel retailer has completely "
            "different needs than a DTC Shopify brand. Segment your messaging. Also avoid "
            "overpromising on AI — retail buyers are pragmatic and want proven ROI, not demos."
        ),
    },
    "conversation_starters": [
        "Retail media is projected to hit $100B by 2027 — where are you in building or scaling your retail media network, and what's the biggest bottleneck?",
        "Amazon's ad business generates more profit than AWS — how are you thinking about first-party data monetization as a revenue stream, not just a cost center?",
        "We're seeing AI demand sensing reduce stockouts by 30% for similar retailers — is your supply chain team evaluating next-gen forecasting, or are you still on traditional models?",
        "Social commerce through TikTok Shop is growing 30%+ annually — how is your marketing team allocating budget between retail media, social commerce, and traditional digital?",
        "Clean rooms are enabling CPG-retailer data collaboration without exposing raw data — are you using clean room technology for your Joint Business Plans with brand partners?",
    ],
}

# ---------------------------------------------------------------------------
# 6. TECHNOLOGY / SaaS
# ---------------------------------------------------------------------------
TECHNOLOGY_SAAS = {
    "name": "Technology / SaaS",
    "icon": "💻",
    "overview": {
        "market_size": "$5.7 trillion (global IT spend, 2025); $300B SaaS specifically",
        "growth_rate": "8.2% CAGR for SaaS through 2028",
        "key_trends": [
            "AI copilots and agents becoming embedded in every SaaS product (GitHub Copilot, Salesforce Einstein)",
            "Platform consolidation — buyers reducing vendor count by 20-30% to cut SaaS sprawl",
            "Usage-based pricing models replacing traditional per-seat subscriptions",
            "Vertical SaaS (industry-specific) outgrowing horizontal SaaS in growth rate",
            "Security and compliance becoming the #1 purchase criterion (zero trust, SOC 2)",
            "Product-led growth (PLG) maturing — bottom-up adoption complementing enterprise sales",
        ],
    },
    "key_players": [
        {"name": "Microsoft", "positioning": "Enterprise platform dominant (Azure, M365, Copilot); AI-first transformation"},
        {"name": "Salesforce", "positioning": "CRM category owner; AI + data cloud strategy; aggressive acquisition"},
        {"name": "Amazon (AWS)", "positioning": "Cloud infrastructure leader (~32% share); Bedrock for AI services"},
        {"name": "Google Cloud", "positioning": "AI/ML leader (Gemini, Vertex); gaining enterprise traction"},
        {"name": "Snowflake", "positioning": "Data cloud leader; consumption-based model; marketplace ecosystem"},
        {"name": "ServiceNow", "positioning": "Enterprise workflow automation; expanding beyond ITSM to all departments"},
        {"name": "Datadog", "positioning": "Observability platform leader; unified monitoring and security"},
        {"name": "HubSpot", "positioning": "Mid-market CRM + marketing; PLG model success story"},
        {"name": "Atlassian", "positioning": "Developer collaboration (Jira, Confluence); PLG-first"},
        {"name": "Anthropic / OpenAI", "positioning": "Foundation model providers; platform layer for AI applications"},
    ],
    "buyer_behavior": {
        "primary_buyers": [
            "Chief Information Officer (CIO) — Enterprise IT strategy and vendor management",
            "Chief Technology Officer (CTO) — Engineering tools and infrastructure",
            "VP of Engineering — Developer tools, platforms, and productivity",
            "Chief Information Security Officer (CISO) — Security and compliance tools",
        ],
        "buying_process": (
            "Two entry points: top-down (CIO/CTO mandate, formal RFP) or bottom-up "
            "(developer adoption, PLG expansion). Bottom-up deals start small (<$10K) "
            "and expand through usage. Top-down enterprise deals involve formal evaluation "
            "with POC, security review, and procurement. SaaS sprawl fatigue means consolidation "
            "and platform plays are favored over point solutions."
        ),
        "decision_timeline": "30-60 days for PLG expansion; 3-9 months for enterprise platform",
        "key_motivators": [
            "Developer productivity and experience",
            "Platform consolidation (reduce vendor count)",
            "Security posture improvement",
            "AI enablement and competitive advantage",
        ],
    },
    "budget_cycles": {
        "fiscal_year": "Most tech: calendar year. Some exceptions (Microsoft: July-June, Oracle: June-May)",
        "budget_setting": "Q4 planning for next year; quarterly reforecasting common in SaaS",
        "best_times_to_approach": [
            "January — Fresh budgets, new initiatives kicking off",
            "April-May — Post-Q1 review, adjustments and new project approvals",
            "September-October — Planning for next year; evaluate-and-commit before year end",
        ],
        "worst_times": "Late December (holiday); Late June (mid-year crunch for July-start FYs)",
        "budget_holders": "CIO office (enterprise IT); CTO office (engineering); CISO (security)",
    },
    "technology_adoption": {
        "current_stack": [
            "Cloud: AWS, Azure, GCP (multi-cloud increasingly common)",
            "DevOps: GitHub, GitLab, Terraform, Docker/Kubernetes",
            "Observability: Datadog, Splunk, New Relic, Grafana",
            "Security: CrowdStrike, Palo Alto, Wiz, Snyk",
            "Communication: Slack, Teams, Zoom",
            "Project management: Jira, Linear, Asana, Notion",
        ],
        "emerging_tools": [
            "AI coding assistants (GitHub Copilot, Cursor, Amazon CodeWhisperer)",
            "AI-powered testing and QA automation (Testim, Mabl)",
            "Platform engineering (Backstage, Port, Cortex)",
            "AI security (Protect AI, Robust Intelligence, CalypsoAI)",
            "FinOps platforms for cloud cost optimization (Apptio, CloudHealth)",
        ],
        "ai_readiness_score": 9,
        "ai_readiness_detail": (
            "Technology companies are the highest AI-readiness vertical. Engineering teams "
            "are early adopters by nature. AI coding assistants have 40%+ adoption among "
            "professional developers. The challenge is not willingness but governance — "
            "companies are rushing to establish AI policies, data handling rules, and "
            "security frameworks for AI tool adoption."
        ),
    },
    "competitive_landscape": {
        "major_vendors": [
            {"name": "AWS", "share": "~32% cloud infrastructure", "differentiator": "Breadth of services, market maturity"},
            {"name": "Microsoft Azure", "share": "~23% cloud", "differentiator": "Enterprise integration, Copilot ecosystem"},
            {"name": "Salesforce", "share": "~23% CRM", "differentiator": "Platform ecosystem, AppExchange, AI Cloud"},
            {"name": "Datadog", "share": "Observability leader", "differentiator": "Unified platform (APM, logs, security)"},
            {"name": "CrowdStrike", "share": "~18% endpoint security", "differentiator": "AI-native, cloud-native architecture"},
        ],
        "market_dynamics": (
            "The AI wave is reshaping every software category. Incumbent vendors are embedding "
            "AI features at breakneck speed to prevent disruption by AI-native startups. "
            "Platform consolidation favors large vendors (Microsoft, Salesforce) who can offer "
            "integrated suites. But best-of-breed still wins when the product is 10x better."
        ),
    },
    "recommended_positioning": {
        "primary_angle": (
            "Position around 'platform consolidation with AI advantage' — tech buyers are "
            "simultaneously trying to reduce vendor sprawl AND adopt AI. If your product "
            "can replace 2-3 existing tools while adding AI capabilities, that's the winning pitch."
        ),
        "value_props": [
            "Consolidate multiple point solutions into a unified platform (reduce SaaS spend)",
            "Embed AI natively to accelerate developer/team productivity",
            "Improve security posture with built-in compliance and governance",
            "Scale with usage-based pricing that aligns cost with value",
        ],
        "avoid": (
            "Don't position as 'just another tool' — tech buyers have vendor fatigue. Lead with "
            "the consolidation story. Also, don't over-hype AI — this audience is technically "
            "sophisticated and will see through vaporware. Show working demos, not slideware."
        ),
    },
    "conversation_starters": [
        "We're hearing that engineering teams have 15-20 SaaS tools on average — how are you approaching vendor consolidation without sacrificing developer experience?",
        "AI coding assistants like Copilot have 40%+ adoption — what's your AI tool governance strategy, and how are you balancing productivity gains with security concerns?",
        "Usage-based pricing is displacing per-seat models across SaaS — how is that shift affecting your vendor evaluation criteria and budget predictability?",
        "Platform engineering is a top priority for DevOps teams in 2025 — are you investing in an internal developer platform, or evaluating commercial solutions?",
        "With cloud costs growing 20%+ annually for most companies, how is your FinOps practice evolving, and are you using AI-driven optimization tools?",
    ],
}

# ---------------------------------------------------------------------------
# 7. AUTOMOTIVE
# ---------------------------------------------------------------------------
AUTOMOTIVE = {
    "name": "Automotive",
    "icon": "🚗",
    "overview": {
        "market_size": "$3.8 trillion globally (2025)",
        "growth_rate": "3.7% CAGR through 2028 (EV segment: 18% CAGR)",
        "key_trends": [
            "Electric vehicle transition accelerating — EVs projected to reach 40% of new car sales by 2030",
            "Software-defined vehicles (SDVs) transforming cars into connected platforms with OTA updates",
            "Autonomous driving advancing through ADAS levels — Level 2+ now standard in most new models",
            "Subscription and recurring revenue models for vehicle features (heated seats, autonomous driving)",
            "Connected vehicle data creating new monetization opportunities ($800B projected by 2030)",
            "Chinese EV manufacturers (BYD, NIO, Xpeng) disrupting global competitive landscape",
        ],
    },
    "key_players": [
        {"name": "Tesla", "positioning": "EV market leader; software-defined vehicle pioneer; FSD autonomous driving"},
        {"name": "Toyota", "positioning": "Global volume leader; hybrid strategy; cautious but accelerating EV transition"},
        {"name": "Volkswagen Group", "positioning": "Largest European auto group; massive EV investment ($180B through 2028)"},
        {"name": "BYD", "positioning": "Chinese EV leader; surpassed Tesla in total EV sales; vertical integration"},
        {"name": "General Motors", "positioning": "Ultium platform; aggressive EV transition; Cruise autonomous division"},
        {"name": "Ford", "positioning": "F-150 Lightning, Mustang Mach-E; split into Ford Blue (ICE) and Model e (EV)"},
        {"name": "BMW", "positioning": "Premium EV leader in Europe; Neue Klasse platform launching 2025"},
        {"name": "Rivian", "positioning": "Adventure EV brand; Amazon delivery van fleet contract; technology licensing"},
        {"name": "Waymo (Alphabet)", "positioning": "Autonomous ride-hailing leader; live in multiple US cities"},
        {"name": "Qualcomm / NVIDIA", "positioning": "Chips powering SDVs — Snapdragon Digital Chassis / DRIVE platform"},
    ],
    "buyer_behavior": {
        "primary_buyers": [
            "Chief Digital Officer (CDO) — Connected vehicle strategy and data monetization",
            "VP of Marketing — Brand, advertising, and customer experience",
            "Head of Connected Services — In-vehicle software and subscriptions",
            "VP of Dealer Operations / DTC — Distribution channel strategy",
        ],
        "buying_process": (
            "Extremely slow and risk-averse for tier-1 OEM partnerships (12-36 months). "
            "Supplier qualification processes are rigorous. Automotive SPICE and IATF 16949 "
            "quality certifications often required. For marketing/advertising technology, "
            "decisions are faster (3-6 months) but still involve multiple regional approvals. "
            "Dealership network adds complexity — OEM vs. dealer decision-making varies by region."
        ),
        "decision_timeline": "3-6 months for marketing tech; 12-36 months for vehicle platform tech",
        "key_motivators": [
            "EV transition execution (launch support, consumer education)",
            "Connected vehicle data monetization",
            "Customer experience across ownership lifecycle",
            "Dealer network modernization and DTC strategy",
        ],
    },
    "budget_cycles": {
        "fiscal_year": "Most OEMs: calendar year. Toyota: April-March. Some variance by region",
        "budget_setting": "Q3-Q4 planning; model year launch cycles drive technology timelines",
        "best_times_to_approach": [
            "January — Post-CES momentum, new year budgets, auto show season",
            "March-April — Post-Geneva/NY auto show, Q1 sales data informing strategy",
            "September — Post-summer, planning for next model year and budget cycle",
        ],
        "worst_times": "November-December (year-end dealer push); August (European vacation)",
        "budget_holders": "CDO office (connected services); CMO office (marketing); CSCO (supply chain tech)",
    },
    "technology_adoption": {
        "current_stack": [
            "CRM/DMS: CDK Global, Reynolds & Reynolds, Tekion",
            "Marketing: Salesforce, Adobe, Dealer.com (Cox Automotive)",
            "Connected vehicle: AWS IoT, Azure IoT, Harman (Samsung)",
            "ADAS/Autonomous: Mobileye, NVIDIA DRIVE, Waymo",
            "ERP: SAP (dominant in manufacturing), Oracle",
            "PLM: Siemens Teamcenter, PTC Windchill, Dassault",
        ],
        "emerging_tools": [
            "Software-defined vehicle platforms (AUTOSAR Adaptive, Sonatus, ETAS)",
            "Digital twin technology for manufacturing and vehicle design",
            "AI-powered predictive maintenance for fleet and consumer vehicles",
            "In-vehicle commerce and connected services platforms",
            "Generative AI for design, marketing content, and customer support",
        ],
        "ai_readiness_score": 6,
        "ai_readiness_detail": (
            "Automotive AI is bifurcated: autonomous driving and ADAS are cutting-edge "
            "(score 9), while back-office operations and marketing remain legacy (score 4). "
            "OEMs are investing billions in SDV platforms but face talent shortages in software "
            "engineering. Dealership technology is 10+ years behind — a massive modernization "
            "opportunity."
        ),
    },
    "competitive_landscape": {
        "major_vendors": [
            {"name": "CDK Global", "share": "~40% US dealer management", "differentiator": "DMS + digital marketing bundle"},
            {"name": "Cox Automotive", "share": "Largest auto marketplace ecosystem", "differentiator": "Autotrader + Dealer.com + Kelley Blue Book"},
            {"name": "NVIDIA", "share": "ADAS/autonomous chip leader", "differentiator": "DRIVE platform, simulation, full-stack"},
            {"name": "Qualcomm", "share": "In-vehicle computing leader", "differentiator": "Snapdragon Digital Chassis, connectivity"},
            {"name": "Tekion", "share": "Next-gen cloud DMS", "differentiator": "Cloud-native, AI-first dealer platform"},
        ],
        "market_dynamics": (
            "The automotive industry is undergoing its biggest transformation since the assembly "
            "line. The shift from hardware to software is creating new vendor categories. "
            "Tesla's direct-to-consumer model threatens the dealership ecosystem. Chinese EVs "
            "are forcing cost and quality competition. Connected vehicle data is the next "
            "monetization frontier."
        ),
    },
    "recommended_positioning": {
        "primary_angle": (
            "Position around 'the software-defined vehicle ecosystem' — automotive is transforming "
            "from a hardware to a software business. Any tool that helps OEMs become software "
            "companies (connected services, data monetization, subscription models) has a massive TAM."
        ),
        "value_props": [
            "Enable connected vehicle data monetization and recurring revenue",
            "Modernize the dealer experience to match DTC consumer expectations",
            "Support EV launch marketing with targeted consumer education campaigns",
            "Provide lifecycle customer engagement from consideration through ownership",
        ],
        "avoid": (
            "Don't assume automotive executives think like tech executives. This industry values "
            "safety, reliability, and quality above speed. 'Move fast and break things' will "
            "lose the room. Also, never underestimate dealer network politics — in many markets, "
            "dealers have more power than the OEM."
        ),
    },
    "conversation_starters": [
        "Tesla generates $1B+ annually from software subscriptions — how is your connected services team thinking about recurring revenue from the vehicle platform?",
        "BYD surpassed Tesla in total EV sales last year — how is the competitive pressure from Chinese manufacturers affecting your go-to-market and pricing strategy?",
        "Connected vehicle data is projected to be an $800B market by 2030 — what's your data monetization strategy, and are you partnering with ad tech or insurance companies?",
        "The dealer experience is increasingly mismatched with DTC expectations — how are you modernizing your dealership technology without disrupting the franchise relationship?",
        "OTA updates are becoming table stakes — how is your engineering team approaching the SDV transition, and what's your software update cadence for consumer vehicles?",
    ],
}

# ---------------------------------------------------------------------------
# 8. TELECOMMUNICATIONS
# ---------------------------------------------------------------------------
TELECOMMUNICATIONS = {
    "name": "Telecommunications",
    "icon": "📡",
    "overview": {
        "market_size": "$1.8 trillion globally (2025)",
        "growth_rate": "3.2% CAGR through 2028",
        "key_trends": [
            "5G monetization beyond consumer — enterprise private networks, edge computing, IoT",
            "Fixed wireless access (FWA) disrupting home broadband with 5G-based alternatives",
            "Network-as-a-Service (NaaS) and cloud-native architectures replacing legacy infrastructure",
            "AI for network optimization, predictive maintenance, and customer experience automation",
            "Telco-as-platform strategy — carriers becoming digital services platforms (advertising, fintech, health)",
            "Fiber buildout race — $100B+ investment in fiber infrastructure across US and Europe",
        ],
    },
    "key_players": [
        {"name": "AT&T", "positioning": "Largest US wireline + wireless; fiber expansion; HBO Max divested to focus on connectivity"},
        {"name": "Verizon", "positioning": "Network quality leader; aggressive 5G/FWA expansion; TracFone for value segment"},
        {"name": "T-Mobile", "positioning": "Fastest-growing US carrier; 5G coverage leader; FWA disruptor"},
        {"name": "Comcast (Xfinity)", "positioning": "Largest US cable/broadband; Xfinity Mobile growing; converged services"},
        {"name": "Deutsche Telekom (T-Mobile parent)", "positioning": "Largest European telco; T-Mobile US is primary growth driver"},
        {"name": "Vodafone", "positioning": "Global footprint across 20+ markets; enterprise focus; tower spin-off"},
        {"name": "Charter (Spectrum)", "positioning": "#2 US cable; Spectrum Mobile via MVNO; rural broadband expansion"},
        {"name": "Ericsson", "positioning": "Network infrastructure leader; RAN market share ~35%; enterprise 5G"},
        {"name": "Nokia", "positioning": "Network infrastructure #2; enterprise private networks; submarine cables"},
        {"name": "Cisco", "positioning": "Enterprise networking dominant; SD-WAN, security, Webex collaboration"},
    ],
    "buyer_behavior": {
        "primary_buyers": [
            "Chief Technology Officer (CTO) — Network infrastructure and platform decisions",
            "Chief Marketing Officer (CMO) — Brand, customer acquisition, churn reduction",
            "VP of Enterprise Sales — B2B services, private networks, managed services",
            "Chief Data Officer (CDO) — Subscriber data monetization, analytics, AI/ML",
        ],
        "buying_process": (
            "Telcos are notoriously slow buyers with deep vendor relationships. Incumbent vendors "
            "have massive advantages. RFP processes are formal and lengthy. Proof of concept must "
            "demonstrate scale — telcos operate at hundreds of millions of subscribers. "
            "Network-side decisions are the slowest (18-36 months); marketing/CX tech is faster "
            "(3-9 months). Carrier-grade reliability is non-negotiable."
        ),
        "decision_timeline": "3-9 months for marketing/CX; 12-36 months for network infrastructure",
        "key_motivators": [
            "Subscriber acquisition and churn reduction",
            "ARPU (average revenue per user) growth",
            "Network cost optimization and automation",
            "New revenue streams beyond connectivity",
        ],
    },
    "budget_cycles": {
        "fiscal_year": "Most telcos: calendar year. Some exceptions (AT&T has internal quarterly cadences)",
        "budget_setting": "Q3-Q4 planning for next year; capital allocation reviews in Q1",
        "best_times_to_approach": [
            "January-February — New budgets, technology roadmap finalization",
            "April-May — Post-MWC (Mobile World Congress in February/March), inspired by industry trends",
            "September — Planning season for next year; RFP issuance period",
        ],
        "worst_times": "Holiday season (consumer sales push); Quarter-end (subscriber number focus)",
        "budget_holders": "CTO office (network); CMO office (acquisition/retention); CDO office (data/AI)",
    },
    "technology_adoption": {
        "current_stack": [
            "BSS/OSS: Amdocs, Ericsson, Nokia NetAct, Netcracker",
            "CRM: Salesforce, Pega (telco-specific)",
            "Network: Ericsson, Nokia, Samsung, Huawei (outside US)",
            "Cloud: AWS, Azure, Google Cloud (increasingly for core network)",
            "Analytics: Teradata (legacy), Cloudera, Snowflake (emerging)",
            "Customer experience: Qualtrics, Medallia, Sprinklr",
        ],
        "emerging_tools": [
            "AI-powered network optimization and self-healing (Ericsson, NVIDIA Aerial)",
            "Network digital twins for planning and simulation",
            "Generative AI for customer service and technical support",
            "Private 5G network management platforms (Celona, Betacom)",
            "Subscriber data platforms for advertising monetization",
        ],
        "ai_readiness_score": 6,
        "ai_readiness_detail": (
            "Telcos have massive datasets (network logs, subscriber behavior, location data) "
            "but legacy infrastructure makes AI deployment challenging. Network AI for optimization "
            "is advancing quickly (score 7-8). Customer-facing AI (chatbots, personalization) is "
            "moderate (score 5-6). Many telcos still run on mainframe-era BSS/OSS systems that "
            "resist modern data architectures."
        ),
    },
    "competitive_landscape": {
        "major_vendors": [
            {"name": "Ericsson", "share": "~35% RAN market", "differentiator": "Open RAN, cloud-native 5G, enterprise"},
            {"name": "Nokia", "share": "~25% RAN market", "differentiator": "End-to-end network, private 5G, submarine cables"},
            {"name": "Amdocs", "share": "BSS/OSS leader", "differentiator": "Telco-specific CX and monetization platform"},
            {"name": "Salesforce (Communications Cloud)", "share": "Growing in telco CRM", "differentiator": "Industry-specific CRM modules"},
            {"name": "Huawei", "share": "~30% global RAN (outside US)", "differentiator": "Cost advantage, end-to-end"},
        ],
        "market_dynamics": (
            "Telco is at an inflection point: the traditional connectivity business is commoditizing "
            "(ARPU flat or declining), forcing carriers to find new revenue streams. The 'telco-as-platform' "
            "strategy — where carriers leverage their subscriber relationships and data for advertising, "
            "fintech, and enterprise services — is the big strategic bet. Open RAN is reshuffling "
            "the network vendor landscape."
        ),
    },
    "recommended_positioning": {
        "primary_angle": (
            "Position around 'ARPU growth beyond connectivity' — the existential challenge for "
            "every telco. Any solution that helps carriers monetize subscriber data, reduce churn, "
            "or create new revenue streams (advertising, enterprise services, fintech) addresses "
            "the CEO-level priority."
        ),
        "value_props": [
            "Unlock new revenue streams from subscriber data monetization",
            "Reduce churn with AI-powered predictive retention",
            "Automate network operations to cut OPEX by 20-30%",
            "Enable 5G enterprise services (private networks, edge computing, IoT)",
        ],
        "avoid": (
            "Don't underestimate how slowly telcos move or how entrenched incumbent vendors are. "
            "'Rip and replace' pitches fail — position as complementary to existing BSS/OSS stack. "
            "Also, carrier-grade reliability (99.999% uptime) is not optional — if your platform "
            "can't guarantee it, don't sell to telcos."
        ),
    },
    "conversation_starters": [
        "T-Mobile's FWA business is adding 1M+ subscribers per quarter — how is that competitive pressure affecting your broadband strategy and customer retention?",
        "5G enterprise private networks are projected to be a $30B market by 2028 — how is your enterprise sales team positioning private 5G, and what verticals are you targeting?",
        "AT&T and Verizon are both investing in subscriber data platforms for advertising — is data monetization a strategic priority for your executive team, and how far along is the initiative?",
        "AI-powered network optimization is showing 15-20% OPEX savings for early adopters — is your network team piloting AI for predictive maintenance or capacity planning?",
        "The average telco customer service call costs $6-8 — how are you using AI to deflect calls and improve first-contact resolution without degrading the customer experience?",
    ],
}

# ---------------------------------------------------------------------------
# Convenience: all verticals in a dict keyed by display name
# ---------------------------------------------------------------------------
ALL_VERTICALS = {
    "Media & Entertainment": MEDIA_ENTERTAINMENT,
    "Sports & Fitness": SPORTS_FITNESS,
    "Financial Services": FINANCIAL_SERVICES,
    "Healthcare": HEALTHCARE,
    "Retail & CPG": RETAIL_CPG,
    "Technology / SaaS": TECHNOLOGY_SAAS,
    "Automotive": AUTOMOTIVE,
    "Telecommunications": TELECOMMUNICATIONS,
}

# Ordered list of vertical names for dropdown menus
VERTICAL_NAMES = list(ALL_VERTICALS.keys())

# Focus areas available for each vertical
FOCUS_AREAS = [
    "Competitive Landscape",
    "Buyer Behavior",
    "Budget Cycles",
    "Technology Trends",
    "Regulatory Environment",
]
