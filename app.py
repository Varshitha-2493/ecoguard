import streamlit as st
import os
from dotenv import load_dotenv
from mock_data import MOCK_RESULTS

load_dotenv()

# ---- PAGE SETUP ----
st.set_page_config(
    page_title="EcoGuard - Nutrition Guardian",
    page_icon="🌿",
    layout="wide"
)

st.title("🌿 EcoGuard — AI Nutrition & Eco Guardian")
st.caption("4 AI Agents | Ingredient Scanner · Eco Scorer · Health Guard · Smart Swapper")

# ---- SIDEBAR ----
st.sidebar.title("👤 Your Health Profile")
st.sidebar.markdown("*Personalizes Agent C's analysis just for you*")

health_goals = st.sidebar.multiselect(
    "Select your dietary goals:",
    ["Low Sodium", "Palm Oil Free", "Gluten Free", "No MSG",
     "Vegan", "Diabetic Friendly", "Low Sugar", "Organic Only", "Clean Eating"],
    default=["Palm Oil Free", "Low Sodium"]
)

st.sidebar.markdown("---")
USE_LIVE = st.sidebar.toggle("🔴 Live AI Analysis", value=False)
st.sidebar.markdown("---")
st.sidebar.markdown("### 🤖 How the Agents Work")
st.sidebar.markdown("""
**Agent A** → Scans ingredients from Open Food Facts database

**Agent B** → Researches brand sustainability and greenwashing

**Agent C** → Personalizes flags to YOUR health goals

**Agent D** → Finds better alternative with buy link
""")

# ---- MAIN INPUT ----
st.markdown("### 🛒 Enter Your Grocery List")
grocery_input = st.text_area(
    "",
    placeholder="Type one product per line:\nMaggi noodles\nBritannia biscuits\nAmul butter",
    height=120,
    label_visibility="collapsed"
)

col1, col2 = st.columns([1, 3])
with col1:
    analyze_btn = st.button("🚀 Analyse Groceries", type="primary", use_container_width=True)
with col2:
    demo_btn = st.button("▶️ Run Demo", use_container_width=True)

if demo_btn:
    grocery_input = "maggi noodles\nbritannia biscuits\namul butter"
    analyze_btn = True

# ---- ANALYSIS ----
if analyze_btn and grocery_input:
    products = [p.strip().lower() for p in grocery_input.strip().split('\n') if p.strip()]
    st.markdown("---")
    st.subheader(f"📊 Analysis for {len(products)} product(s)")

    for product_name in products:
        st.markdown(f"### 🔍 {product_name.title()}")

        if USE_LIVE:
            try:
                from agents.scanner import scan_product
                from agents.eco_scorer import score_brand
                from agents.health_guard import check_health
                from agents.swapper import find_swap

                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    with st.spinner("Agent A..."):
                        agent_a = scan_product(product_name)
                    st.success("Agent A done")
                with col2:
                    with st.spinner("Agent B..."):
                        agent_b = score_brand(agent_a.get("brand", "Unknown"), agent_a)
                    st.success("Agent B done")
                with col3:
                    with st.spinner("Agent C..."):
                        agent_c = check_health(agent_a, agent_b, health_goals)
                    st.success("Agent C done")
                with col4:
                    with st.spinner("Agent D..."):
                        agent_d = find_swap(agent_a, agent_b, agent_c, health_goals)
                    st.success("Agent D done")

            except Exception as e:
                st.warning(f"Live analysis failed ({e}) — switching to demo data")
                USE_LIVE = False

        if not USE_LIVE:
            data = MOCK_RESULTS.get(product_name)
            if not data:
                st.warning(f"No demo data for '{product_name}'. Try: maggi noodles, britannia biscuits, amul butter")
                continue
            agent_a = data["agent_a"]
            agent_b = data["agent_b"]
            agent_c = data["agent_c"]
            agent_d = data["agent_d"]

        # ---- DISPLAY RESULTS ----
        tab1, tab2, tab3, tab4 = st.tabs([
            "🔬 Agent A: Ingredients",
            "🌍 Agent B: Eco Score",
            "💊 Agent C: Health Flags",
            "🔄 Agent D: Better Swap"
        ])

        with tab1:
            severity = agent_a.get("severity", "medium")
            icon = "🔴" if severity == "high" else "🟡" if severity == "medium" else "🟢"
            st.write(f"{icon} **Processing Level:** {agent_a.get('processing_level', 'Unknown')}")
            st.write(f"**Ingredients analyzed:** {agent_a.get('ingredient_count', '?')}")
            st.markdown("**Harmful Ingredients Found:**")
            for item in agent_a.get("harmful_found", []):
                st.error(f"⚠️ {item}")
            st.info(f"📋 {agent_a.get('summary', '')}")

            # ── NEW: Nutrition Table ──────────────────────────
            nutrition = agent_a.get("nutrition", {})
            if nutrition:
                st.markdown("---")
                st.markdown("### 🥗 Nutritional Information (per 100g)")
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("🥩 Protein", f"{nutrition.get('protein_g', 'N/A')}g")
                col2.metric("🍞 Carbs", f"{nutrition.get('carbs_g', 'N/A')}g")
                col3.metric("🧈 Fat", f"{nutrition.get('fat_g', 'N/A')}g")
                col4.metric("🔥 Calories", f"{nutrition.get('calories_kcal', 'N/A')} kcal")

                col5, col6, col7 = st.columns(3)
                col5.metric("🧂 Sodium", f"{nutrition.get('sodium_g', 'N/A')}g")
                col6.metric("🍬 Sugar", f"{nutrition.get('sugar_g', 'N/A')}g")
                col7.metric("🌾 Fiber", f"{nutrition.get('fiber_g', 'N/A')}g")

        with tab2:
            eco = agent_b.get("eco_score", 50)
            icon = "🟢" if eco > 70 else "🟡" if eco > 45 else "🔴"
            bar = "█" * (eco // 10) + "░" * (10 - eco // 10)
            m1, m2 = st.columns(2)
            m1.metric("Eco Score", f"{eco}/100")
            m2.metric("Brand Rating", agent_b.get("brand_rating", "Unknown"))
            st.write(f"{icon} {bar} {eco}/100")
            st.warning(f"📰 {agent_b.get('greenwashing_news', 'No data')}")
            st.caption(agent_b.get("sustainability_summary", ""))

        with tab3:
            verdict = agent_c.get("verdict", "Unknown")
            colors = {"Avoid": "🔴", "Limit": "🟠", "Occasional": "🟡", "Safe": "🟢"}
            st.markdown(f"### {colors.get(verdict, '⚪')} Verdict: **{verdict}**")
            st.markdown("**Your Personal Flags:**")
            for flag in agent_c.get("personal_flags", []):
                st.error(f"🚨 {flag}")
            conflicts = agent_c.get("goal_conflicts", [])
            if conflicts:
                st.warning(f"⚡ Conflicts with your goals: {', '.join(conflicts)}")
            st.markdown("**Hidden Concerns:**")
            for concern in agent_c.get("hidden_concerns", []):
                st.info(f"💡 {concern}")
            st.markdown(f"*{agent_c.get('personal_message', '')}*")

        with tab4:
            st.success(f"✅ **Recommended Swap:** {agent_d.get('swap_product', 'N/A')} by {agent_d.get('swap_brand', '')}")
            st.write(f"**Why it's better:** {agent_d.get('swap_reason', '')}")
            st.markdown("**Improvements:**")
            for imp in agent_d.get("improvements", []):
                st.write(f"  ✓ {imp}")
            c1, c2, c3 = st.columns(3)
            c1.metric("Est. Price", agent_d.get("estimated_price", "N/A"))
            c2.metric("Eco Improvement", agent_d.get("eco_score_improvement", "N/A"))
            c3.metric("Buy At", agent_d.get("where_to_buy", "N/A"))
            search = agent_d.get("search_query", "")
            if search:
                amazon_url = f"https://www.amazon.in/s?k={search.replace(' ', '+')}"
                bigbasket_url = f"https://www.bigbasket.com/ps/?q={search.replace(' ', '+')}"
                b1, b2 = st.columns(2)
                with b1:
                    st.link_button("🛒 Search Amazon", amazon_url, use_container_width=True)
                with b2:
                    st.link_button("🛒 Search BigBasket", bigbasket_url, use_container_width=True)

        st.markdown("---")

        # Summary
        st.subheader("📊 Session Summary")
        s1, s2, s3 = st.columns(3)
        s1.metric("Products Analyzed", len(products))
        s2.metric("Health Goals Applied", len(health_goals))
        s3.metric("AI Agents Used", 4)