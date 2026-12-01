import io
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

from src.schemas.branding import BrandPlaybookSchema
from src.schemas.recruitment import SquadAdviceSchema
from src.schemas.tactical import MatchAnalysisSchema


def export_markdown(
    tactical: MatchAnalysisSchema,
    squad: SquadAdviceSchema,
    brand: BrandPlaybookSchema,
) -> str:
    fm = tactical.factual_metrics
    lines = [
        f"# Executive Football Intelligence Briefing — {tactical.focus_team} vs {tactical.opponent_team} ({tactical.scoreline})",
        f"**Match Ref:** `{tactical.match_ref}` | **Citations:** {', '.join(tactical.data_citations)}",
        "",
        "## 1. Factual Match Metrics",
        f"- **xG:** {fm.home_xg.value} vs {fm.away_xg.value} (`{fm.home_xg.source_id}`)",
        f"- **PPDA:** {fm.home_ppda.value} vs {fm.away_ppda.value} (`{fm.home_ppda.source_id}`)",
        f"- **Total xT:** {fm.home_xt_total.value} vs {fm.away_xt_total.value} (`{fm.home_xt_total.source_id}`)",
        f"- **Defensive Line Height:** {fm.defensive_line_height_m.value} m | **Vertical Compactness:** {fm.vertical_compactness_m.value} m",
        "",
        "## 2. Tactical Interpretation & Manager Audit",
        f"- **Buildup Shape:** {tactical.tactical_interpretation.buildup_shape}",
        f"- **Out-of-Possession:** {tactical.tactical_interpretation.out_of_possession_shape}",
        f"- **Manager ({tactical.manager_audit.manager_name}):** Adherence {tactical.manager_audit.adherence_score}% — {tactical.manager_audit.tactical_verdict}",
        "",
        f"## 3. Next-Match Plan (vs {squad.next_match_plan.opponent}) & Transfer Shortlist",
        f"- **Formation:** {squad.next_match_plan.primary_formation} (Fallback: {squad.next_match_plan.fallback_formation})",
        *[
            f"- **{t.player_name}** ({t.position}, {t.current_club}) — Fit: {t.tactical_fit_score}/100 | Value: €{t.estimated_market_value_eur:,.0f} | Risk: {t.injury_adaptation_risk.value}"
            for t in squad.transfer_targets
        ],
        "",
        "## 4. Commercial & Brand Playbooks",
        *[
            f"- **[Club | {c.timing_sentiment_risk.value}] {c.title}:** {c.sponsorship_category} — {c.digital_matchday_activation}"
            for c in brand.club_campaigns
        ],
        *[
            f"- **[Player | {p.timing_sentiment_risk.value}] {p.player_name} ({p.brand_archetype}):** {', '.join(p.partnership_verticals)} — {p.risk_rationale}"
            for p in brand.player_playbooks
        ],
    ]
    return "\n".join(lines)


def export_pdf(
    tactical: MatchAnalysisSchema,
    squad: SquadAdviceSchema,
    brand: BrandPlaybookSchema,
) -> bytes:
    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    md_text = export_markdown(tactical, squad, brand)
    for line in md_text.splitlines():
        if line.startswith("# "):
            story.append(Paragraph(line[2:], styles["Title"]))
            story.append(Spacer(1, 8))
        elif line.startswith("## "):
            story.append(Paragraph(line[3:], styles["Heading2"]))
            story.append(Spacer(1, 6))
        elif line.strip():
            story.append(Paragraph(line.replace("**", ""), styles["BodyText"]))
            story.append(Spacer(1, 4))
    doc.build(story)
    return buf.getvalue()


def export_sponsor_deck_pptx(
    tactical: MatchAnalysisSchema,
    squad: SquadAdviceSchema,
    brand: BrandPlaybookSchema,
) -> bytes:
    """v2 Autonomous Sponsor Pitch Deck Generator (.pptx) with Tactical Obsidian branding."""
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    def _style_bg(slide):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(9, 13, 22)

    def _add_title(slide, title: str, subtitle: str):
        tb = slide.shapes.add_textbox(Inches(0.7), Inches(0.5), Inches(11.8), Inches(1.1))
        tf = tb.text_frame
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = RGBColor(248, 250, 252)

        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.size = Pt(14)
        p2.font.color.rgb = RGBColor(16, 185, 129)

    # Slide 1: Cover
    s1 = prs.slides.add_slide(prs.slide_layouts[6])
    _style_bg(s1)
    _add_title(
        s1,
        f"{tactical.focus_team} — Commercial & Tactical Sponsor Deck",
        f"Match Anchor: {tactical.focus_team} {tactical.scoreline} {tactical.opponent_team} ({tactical.match_ref})",
    )
    body1 = s1.shapes.add_textbox(Inches(0.7), Inches(2.2), Inches(11.8), Inches(4.0)).text_frame
    for line in [
        f"• Verified xG: {tactical.factual_metrics.home_xg.value} | PPDA: {tactical.factual_metrics.home_ppda.value} | Total xT: {tactical.factual_metrics.home_xt_total.value}",
        f"• Tactical Identity: {tactical.tactical_interpretation.buildup_shape}",
        f"• Upcoming Fixture Focus: {squad.next_match_plan.opponent} ({squad.next_match_plan.primary_formation})",
    ]:
        p = body1.add_paragraph()
        p.text = line
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(203, 213, 225)

    # Slide 2: Club Sponsorship Verticals
    s2 = prs.slides.add_slide(prs.slide_layouts[6])
    _style_bg(s2)
    _add_title(s2, "Club Sponsorship Verticals & Matchday Activations", "Grounded in On-Pitch Performance & Heritage")
    body2 = s2.shapes.add_textbox(Inches(0.7), Inches(2.0), Inches(11.8), Inches(4.5)).text_frame
    for c in brand.club_campaigns:
        p = body2.add_paragraph()
        p.text = f"[{c.timing_sentiment_risk.value} RISK] {c.title} ({c.sponsorship_category})"
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = RGBColor(56, 189, 248)
        p2 = body2.add_paragraph()
        p2.text = f"   Activation: {c.digital_matchday_activation}"
        p2.font.size = Pt(14)
        p2.font.color.rgb = RGBColor(226, 232, 240)

    # Slide 3: Player Archetypes & Risk-Cleared Partnerships
    s3 = prs.slides.add_slide(prs.slide_layouts[6])
    _style_bg(s3)
    _add_title(s3, "Player Brand Archetypes & Timing Risk Matrix", "Reputation-Filtered Commercial Pairings")
    body3 = s3.shapes.add_textbox(Inches(0.7), Inches(2.0), Inches(11.8), Inches(4.8)).text_frame
    for pl in brand.player_playbooks:
        p = body3.add_paragraph()
        p.text = f"[{pl.timing_sentiment_risk.value}] {pl.player_name} — {pl.brand_archetype} | {', '.join(pl.partnership_verticals)}"
        p.font.size = Pt(15)
        p.font.color.rgb = RGBColor(248, 250, 252)

    out = io.BytesIO()
    prs.save(out)
    return out.getvalue()
