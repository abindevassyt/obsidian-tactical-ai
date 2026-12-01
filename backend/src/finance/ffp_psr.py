from src.schemas.common import RiskLevel
from src.schemas.v2 import FFPComplianceResult, FFPScenarioInput


def evaluate_ffp_psr(
    player_name: str,
    scenario: FFPScenarioInput,
) -> FFPComplianceResult:
    """
    Calculate UEFA Squad Cost Ratio & PSR annual amortization impact
    (transfer fee / contract years + annual wage + amortized agent fee).
    """
    annual_amortization = scenario.transfer_fee_eur / scenario.contract_years
    agent_fee = scenario.transfer_fee_eur * scenario.agent_fee_pct
    annual_agent_amort = agent_fee / scenario.contract_years
    total_annual_cost = annual_amortization + scenario.annual_wage_eur + annual_agent_amort

    projected_total_squad_cost = scenario.current_squad_cost_eur + total_annual_cost
    ratio = (projected_total_squad_cost / scenario.club_annual_revenue_eur) * 100.0
    compliant = ratio <= 70.0
    status = RiskLevel.LOW if ratio <= 65.0 else (RiskLevel.MEDIUM if compliant else RiskLevel.HIGH)

    brief = (
        f"EXECUTIVE AGENT OUTREACH BRIEF — {player_name}: "
        f"Proposed €{scenario.transfer_fee_eur / 1_000_000:.1f}M fee amortized over {scenario.contract_years} yrs "
        f"(€{annual_amortization / 1_000_000:.2f}M/yr) + €{scenario.annual_wage_eur / 1_000_000:.2f}M/yr wage. "
        f"Projected Squad Cost Ratio: {ratio:.1f}% ({'UEFA 70% COMPLIANT' if compliant else 'EXCEEDS 70% CAP'})."
    )

    return FFPComplianceResult(
        annual_amortization_eur=round(annual_amortization, 2),
        agent_fee_eur=round(agent_fee, 2),
        total_annual_psr_cost_eur=round(total_annual_cost, 2),
        projected_squad_cost_ratio=round(ratio, 2),
        uefa_70pct_compliant=compliant,
        psr_status=status,
        agent_outreach_brief=brief,
    )
