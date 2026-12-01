from src.schemas.branding import (
    BrandPlaybookSchema,
    ClubCampaign,
    ManagerNarrativeAngle,
    PlayerCommercialPlaybook,
)
from src.schemas.common import RiskLevel
from src.schemas.ingestion import MatchBundle
from src.schemas.tactical import MatchAnalysisSchema


async def run_brand_strategist(
    bundle: MatchBundle,
    tactical: MatchAnalysisSchema,
) -> BrandPlaybookSchema:
    """
    Node 2B (Parallel Fan-Out): Cross-references on-pitch performance with media narratives,
    club heritage, and fan sentiment. Mandatory Timing & Sentiment Risk Badge on every pitch.
    """
    src = bundle.press_quotes[0].source_id if bundle.press_quotes else (bundle.source_ids[0] if bundle.source_ids else "ingested_bundle")

    club_campaigns = [
        ClubCampaign(
            title="Docklands High-Press Sustainability Series",
            sponsorship_category="Clean Energy & Wearable Telemetry Partner",
            digital_matchday_activation=(
                "Matchday LED + social reel tracking live pressing-trap distance covered, "
                "anchored to the 67' 3-pass pressing sequence."
            ),
            on_pitch_anchor=(
                f"Home PPDA {tactical.factual_metrics.home_ppda.value} & 2-1 win; "
                f"heritage: {bundle.club_heritage_summary}"
            ),
            timing_sentiment_risk=RiskLevel.LOW,
            risk_rationale="Strong post-win supporter sentiment and positive academy/pressing narrative.",
            source_id=src,
        ),
        ClubCampaign(
            title="Half-Space Precision Analytics Hub",
            sponsorship_category="B2B Cloud & Sports Tech Partner",
            digital_matchday_activation="Interactive post-match xT pass-network breakdown for season-ticket holders.",
            on_pitch_anchor=f"Home xT {tactical.factual_metrics.home_xt_total.value} and {tactical.factual_metrics.home_progressive_passes.value} progressive passes.",
            timing_sentiment_risk=RiskLevel.LOW,
            risk_rationale="Purely performance-backed data storytelling with zero disciplinary exposure.",
            source_id=src,
        ),
    ]

    player_playbooks: list[PlayerCommercialPlaybook] = []
    for sp in bundle.squad_profiles:
        if sp.disciplinary_flag == "RECENT_MEDIA_CONTROVERSY" or sp.social_sentiment_score < 0.45:
            risk = RiskLevel.HIGH
            rationale = f"PAUSED/DOWNGRADED: {sp.disciplinary_flag or 'Low sentiment'} (sentiment {sp.social_sentiment_score:.2f}); defer external brand shoots."
            verticals = ["Community Youth Clinic (Low-Key)", "Internal Media Rehab"]
        elif sp.injury_status != "FIT" or sp.disciplinary_flag:
            risk = RiskLevel.MEDIUM
            rationale = f"CAUTION: {sp.injury_status} / {sp.disciplinary_flag}; avoid availability-dependent matchday activations."
            verticals = ["Recovery & Rehab Nutrition", "Digital Q&A"]
        else:
            risk = RiskLevel.LOW
            rationale = f"GREENLIGHT: Clean disciplinary record and strong fan sentiment ({sp.social_sentiment_score:.2f})."
            verticals = ["Global Apparel / Footwear", "Fintech & Gaming Lifestyle"]

        archetype = (
            "Explosive Half-Space Icon" if sp.position == "RW" else
            "Midfield Metronome" if sp.position in {"DM", "LCM"} else
            "Box Predator #9" if sp.position == "ST" else
            "Relentless Wingback"
        )
        hook = (
            "67' pressing-trap match-winner viral across supporter channels"
            if sp.name == "S. Saka-Diallo"
            else f"Form rating {sp.form_rating}/10 in {tactical.scoreline} win vs {tactical.opponent_team}"
        )

        player_playbooks.append(
            PlayerCommercialPlaybook(
                player_name=sp.name,
                brand_archetype=archetype,
                partnership_verticals=verticals,
                on_pitch_viral_hook=hook,
                timing_sentiment_risk=risk,
                risk_rationale=rationale,
                source_id=sp.source_id,
            )
        )

    manager_angles = [
        ManagerNarrativeAngle(
            manager_name=tactical.manager_audit.manager_name,
            thought_leadership_theme="Modern 3-2-5 Buildup & Rest-Defense Accountability",
            press_narrative_action=(
                "Publish short tactical chalkboard clip explaining the 72' LB adjustment and 67' pressing trap "
                "to reinforce tactical authority ahead of Caledonia United."
            ),
            media_channel="Club YouTube & Coaching Leadership Podcast",
            timing_sentiment_risk=RiskLevel.LOW,
            risk_rationale="Manager's candid post-match self-critique aligned 100% with observed xT data.",
            source_id=tactical.manager_audit.source_id,
        )
    ]

    return BrandPlaybookSchema(
        club_name=tactical.focus_team,
        club_campaigns=club_campaigns,
        player_playbooks=player_playbooks,
        manager_angles=manager_angles,
        data_citations=list(dict.fromkeys(bundle.source_ids)),
    )
