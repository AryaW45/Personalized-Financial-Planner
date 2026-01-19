def generate_plan(age, work_type, currency, income, risk, goals):
    country = currency_to_country(currency)
    plan = []

    # Intro summary
    plan.append(f"<p><strong>Detected Profile:</strong> A {age}-year-old {work_type.lower()} from <strong>{country}</strong> earning approximately <strong>{currency} {income:,.0f}</strong> yearly with a <strong>{risk.lower()}</strong> risk tolerance.</p>")

    # Risk + Age + Work type = Strategy
    plan.append(get_risk_age_strategy(age, risk, work_type))

    # Suggested allocation breakdown
    plan.append(generate_allocation(age, risk, goals))

    # Goal-specific strategy
    plan.append(generate_goal_tips(goals))

    # Country-based smart advice
    plan.append(get_country_tip(country))

    # End note
    plan.append("<p><em>Note: This plan is dynamically generated based on your inputs. For evolving needs, return monthly or quarterly to re-calculate.</em></p>")

    return ''.join(plan)

# ----------------- SUPPORT FUNCTIONS ------------------

def currency_to_country(currency):
    mapping = {
        "USD": "United States", "EUR": "Eurozone", "INR": "India", "GBP": "United Kingdom",
        "JPY": "Japan", "AUD": "Australia", "CAD": "Canada", "CHF": "Switzerland",
        "CNY": "China", "SGD": "Singapore", "AED": "United Arab Emirates", "BRL": "Brazil",
        "ZAR": "South Africa", "SEK": "Sweden", "NOK": "Norway", "KRW": "South Korea",
        "HKD": "Hong Kong", "MXN": "Mexico", "NZD": "New Zealand", "TWD": "Taiwan",
        "THB": "Thailand", "RUB": "Russia", "PLN": "Poland", "DKK": "Denmark", "TRY": "Turkey"
    }
    return mapping.get(currency, "your region")

def get_risk_age_strategy(age, risk, work_type):
    lines = []

    # Risk-based philosophy
    if risk == "Low":
        lines.append("<p>You appear to be a cautious investor. Stability and safety should guide your choices. Focus on debt funds, government bonds, and long-term fixed-income options.</p>")
    elif risk == "Medium":
        lines.append("<p>With a balanced risk profile, you can safely diversify across growth and stability — a mix of equity, mutual funds, real estate, and fixed deposits will serve you well.</p>")
    elif risk == "High":
        lines.append("<p>You're open to taking risks. Growth-focused instruments like stocks, global ETFs, and high-return sectoral funds are suitable — but manage volatility smartly.</p>")

    # Age-based strategy overlay
    if age < 30:
        lines.append("<p>At this age, you're well-positioned to benefit from compounding. Maximize high-growth instruments and invest for the long-term horizon.</p>")
    elif 30 <= age <= 45:
        lines.append("<p>This is often the financial acceleration phase. Mix aggressive growth with protective components like real estate and hybrid funds.</p>")
    elif age > 45:
        lines.append("<p>Now's the time to start protecting capital while securing strategic growth. Prioritize retirement-ready instruments and liquidity.</p>")

    # Work-type hint
    if work_type.lower() in ["trader", "business"]:
        lines.append("<p>Since your income may fluctuate, prioritize a strong emergency fund and maintain portfolio liquidity to navigate uneven cash flow.</p>")
    elif work_type.lower() == "job":
        lines.append("<p>Stable income allows for predictable SIPs and long-term compounding in diversified funds.</p>")

    return ''.join(lines)

def generate_allocation(age, risk, goals):
    allocations = []

    if risk == "Low":
        allocations = [
            ("Government Bonds / National Saving Schemes", 30),
            ("Fixed Deposits / High-Grade Corporate Bonds", 25),
            ("Large Cap Mutual Funds or Index Funds", 20),
            ("REITs / Real Estate Trusts", 15),
            ("Cash / Emergency Reserve", 10)
        ]
    elif risk == "Medium":
        allocations = [
            ("Equity Mutual Funds (Large & Mid Cap)", 35),
            ("Debt Mutual Funds / PPF / Bonds", 20),
            ("REITs or Gold ETFs", 15),
            ("International Diversified ETFs", 15),
            ("Cash / Short-Term Debt", 15)
        ]
    elif risk == "High":
        allocations = [
            ("Direct Equities / Growth Sector Funds", 40),
            ("Global Thematic ETFs", 25),
            ("Crypto / Alternatives (Max 10%)", 10),
            ("REITs or Innovation Funds", 15),
            ("Cash / High-Yield Liquid Funds", 10)
        ]

    html = "<h3>💼 Suggested Asset Allocation</h3><ul>"
    for name, percent in allocations:
        html += f"<li><strong>{percent}%</strong> – {name}</li>"
    html += "</ul>"
    return html

def generate_goal_tips(goals):
    tips = {
        "Retirement": "<p>✔️ For retirement, use long-term tax-advantaged retirement plans like 401(k), PPF, NPS, or IRAs. Start early and increase contributions annually.</p>",
        "Passive Income": "<p>✔️ REITs, dividend-focused funds, and stable annuity plans are ideal for creating steady passive income streams.</p>",
        "Buy a House": "<p>✔️ Park funds in liquid or mid-term instruments like debt mutual funds or term deposits to stay ready for down payments within 3–5 years.</p>",
        "Wealth Growth": "<p>✔️ Focus on equity-heavy assets, SIPs in broad-based ETFs, and avoid overexposure to cash holdings.</p>",
        "Emergency Fund": "<p>✔️ Build an emergency fund worth at least 6–12 months of expenses using high-liquidity, low-risk instruments like liquid funds or bank savings.</p>",
        "Child's Education": "<p>✔️ Education goals are time-sensitive. Use goal-based mutual funds, child plans, or target-date funds aligned with your timeline.</p>"
    }

    html = "<h3>🎯 Goal-Based Guidance</h3>"
    for goal in goals:
        if goal in tips:
            html += tips[goal]
    return html

def get_country_tip(country):
    insights = {
        "India": "Consider PPF, ELSS for tax savings, and NPS for retirement. Diversify with Indian mutual funds and sovereign gold bonds.",
        "United States": "Max out your 401(k) and Roth IRA. Use low-fee index funds and maintain emergency savings in high-yield savings accounts.",
        "United Kingdom": "Use ISAs (Individual Savings Accounts) for tax efficiency. For home savings, a Lifetime ISA may provide bonus interest.",
        "Canada": "Explore RRSP and TFSA for retirement and flexible investing. Use robo-advisors or ETFs to lower fees.",
        "Australia": "Use superannuation funds aggressively if under 50. Consider diversified ETFs on the ASX.",
        "UAE": "No income tax helps — use global platforms for ETF investing. Maintain an emergency fund in AED and USD.",
        "Singapore": "Use CPF and SRS savings schemes. Consider REITs and global ETF diversification due to small domestic market.",
        "Japan": "Use NISA and iDeCo accounts to reduce taxes. Invest in global diversified funds due to low-yield domestic options.",
        "Switzerland": "Explore Pillar 3a accounts. Diversify outside the franc to hedge currency risks.",
        "Germany": "Consider ETFs under the steuerlich günstige Behandlung. Real estate and Eurozone index funds work well."
    }

    tip = insights.get(country)
    if tip:
        return f"<h3>🌍 Country-Specific Insight</h3><p>{tip}</p>"
    return ""
