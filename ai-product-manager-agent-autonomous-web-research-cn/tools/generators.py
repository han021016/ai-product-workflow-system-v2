from utils.llm import call_llm

def summarize_research(state: dict) -> str:
    system = "You are a senior product research analyst."
    user = f"""
Analyze the following real web competitor research results.

Extract:
1. Product positioning
2. Core features
3. Pricing / monetization signals if available
4. Target users
5. Strengths
6. Weaknesses
7. Differentiation opportunities for our product
8. Implications for PRD and MVP

Product Idea:
{state.get('product_idea')}

Raw Web Research:
{state.get('workspace', {}).get('research_raw', '')}
"""
    return call_llm(system, user, temperature=0.25)

def generate_strategy(state: dict) -> str:
    system = "You are a senior AI product strategist."
    user = f"""
Generate 3 possible product strategies. Compare them briefly and recommend one.

Product Idea: {state.get('product_idea')}
Target Users: {state.get('target_users')}
Platform: {state.get('platform')}
Research Summary: {state.get('workspace', {}).get('research_summary', '')}
Memory: {state.get('memory', '')}
"""
    return call_llm(system, user, temperature=0.6)

def generate_persona(state: dict) -> str:
    system = "You are a user research expert."
    user = f"""
Generate detailed user personas based on current strategy and research.

Strategy:
{state.get('workspace', {}).get('strategy', '')}

Research Summary:
{state.get('workspace', {}).get('research_summary', '')}

Target Users:
{state.get('target_users')}
"""
    return call_llm(system, user)

def generate_prd(state: dict) -> str:
    system = "You are a senior product manager. Create a structured PRD."
    user = f"""
Create a PRD with:
1. Background
2. Goals
3. User Flow
4. Functional Requirements
5. Non-functional Requirements
6. MVP Scope
7. Edge Cases
8. Acceptance Criteria

Current Workspace:
{state.get('workspace', {})}
"""
    return call_llm(system, user, temperature=0.35)

def generate_roadmap(state: dict) -> str:
    system = "You are a roadmap planning expert."
    user = f"""
Generate MVP, V1, V2, and future roadmap based on PRD and research.

PRD:
{state.get('workspace', {}).get('prd', '')}

Research Summary:
{state.get('workspace', {}).get('research_summary', '')}
"""
    return call_llm(system, user)

def generate_final_report(state: dict) -> str:
    system = "You are a senior AI product manager. Compile a final polished product plan."
    user = f"""
Compile a final product plan using all workspace content.

Workspace:
{state.get('workspace', {})}

The final report should include:
1. Product Overview
2. Market / Competitor Research Insights
3. Target Persona
4. Product Strategy
5. PRD Summary
6. Roadmap
7. Metrics
8. Risks and Next Steps
"""
    return call_llm(system, user, temperature=0.3)
