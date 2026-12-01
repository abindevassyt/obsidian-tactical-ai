import { AuditResponse } from "@/types/intelligence";

export function buildStaticDemoAudit(focusTeam = "Northbridge FC", budgetEur = 85_000_000): AuditResponse {
  return {
    audit_id: "demo-obsidian-014",
    status: "completed",
    progress: [
      { audit_id: "demo-obsidian-014", node: "ingestion", status: "done", detail: "Loaded offline_deterministic_fixture" },
      { audit_id: "demo-obsidian-014", node: "tactical_analyst", status: "done", detail: "Completed MatchAnalysisSchema (2-1)" },
      { audit_id: "demo-obsidian-014", node: "squad_advisor", status: "done", detail: "Ranked 4 transfer targets" },
      { audit_id: "demo-obsidian-014", node: "brand_strategist", status: "done", detail: "Generated 5 player playbooks" },
      { audit_id: "demo-obsidian-014", node: "completed", status: "done", detail: "Full tactical, recruitment & commercial audit ready" },
    ],
    match_analysis: {
      match_ref: "PL-2026-NBFC-ALB-014",
      focus_team: focusTeam,
      opponent_team: "Albion Athletic",
      scoreline: "2-1",
      factual_metrics: {
        home_xg: { label: "Home xG", value: 1.18, unit: "xG", source_id: "understat_xg_014" },
        away_xg: { label: "Away xG", value: 0.36, unit: "xG", source_id: "understat_xg_014" },
        home_xgot: { label: "Home xGOT", value: 1.57, unit: "xGOT", source_id: "understat_xg_014" },
        away_xgot: { label: "Away xGOT", value: 0.35, unit: "xGOT", source_id: "understat_xg_014" },
        home_ppda: { label: "Home PPDA", value: 9.0, unit: "PPDA", source_id: "opta_feed_pl_014" },
        away_ppda: { label: "Away PPDA", value: 14.0, unit: "PPDA", source_id: "opta_feed_pl_014" },
        home_progressive_passes: { label: "Home Progressive Passes", value: 4, unit: "passes", source_id: "opta_feed_pl_014" },
        away_progressive_passes: { label: "Away Progressive Passes", value: 1, unit: "passes", source_id: "opta_feed_pl_014" },
        home_progressive_carries: { label: "Home Progressive Carries", value: 3, unit: "carries", source_id: "opta_feed_pl_014" },
        away_progressive_carries: { label: "Away Progressive Carries", value: 0, unit: "carries", source_id: "opta_feed_pl_014" },
        home_xt_total: { label: "Home Total xT", value: 0.961, unit: "xT", source_id: "opta_feed_pl_014" },
        away_xt_total: { label: "Away Total xT", value: 0.158, unit: "xT", source_id: "opta_feed_pl_014" },
        defensive_line_height_m: { label: "Defensive Line Height", value: 42.38, unit: "m", source_id: "opta_feed_pl_014" },
        vertical_compactness_m: { label: "Vertical Compactness", value: 46.5, unit: "m", source_id: "opta_feed_pl_014" },
      },
      tactical_interpretation: {
        buildup_shape: "3-2-5 asymmetric buildup with LB pushing high and DM anchoring central progression",
        out_of_possession_shape: "4-4-2 mid-to-high block shifting to compact 4-1-4-1 in own half",
        pressing_triggers: [
          "Opponent fullback receiving back-to-touchline in wide channel",
          "Backward pass to RCB forcing striker curved press into right half-space",
        ],
        half_space_dominance: "Right half-space yielded highest progressive carries and xT via Saka-Diallo and Gallagher; left half-space relied on Okafor's between-the-lines reception.",
        rest_defense_assessment: "2+1 rest defense (Saliba-Kone, Lindstrom, Mendoza) held central lanes well, but left-side recovery space opened after 65' when LB pushed high.",
        transition_efficiency_summary: "High counter-pressing efficiency: 3-pass pressing trap in minute 67 directly produced the 0.42 xG winning goal.",
      },
      player_evaluations: [
        { player_name: "D. Kovacic", position: "GK", tactical_role: "Sweeper Keeper", role_execution_score: 7.0, off_ball_movement_grade: "B+", positional_discipline_grade: "A-", progressive_actions: 0, xt_added: 0.0, key_strengths: ["Maintained positional spacing in buildup shape"], tactical_errors: [], source_id: "opta_feed_pl_014" },
        { player_name: "J. Sterling-Cole", position: "RB", tactical_role: "Inverted Support Fullback", role_execution_score: 7.0, off_ball_movement_grade: "B+", positional_discipline_grade: "A-", progressive_actions: 0, xt_added: 0.0, key_strengths: ["Maintained positional spacing in buildup shape"], tactical_errors: [], source_id: "opta_feed_pl_014" },
        { player_name: "M. Saliba-Kone", position: "RCB", tactical_role: "Ball-Playing Stopper", role_execution_score: 7.8, off_ball_movement_grade: "B+", positional_discipline_grade: "A-", progressive_actions: 1, xt_added: 0.039, key_strengths: ["Generated 0.039 xT across 1 high-value actions"], tactical_errors: [], source_id: "opta_feed_pl_014" },
        { player_name: "L. Lindstrom", position: "LCB", tactical_role: "Cover Center-Back", role_execution_score: 7.0, off_ball_movement_grade: "B+", positional_discipline_grade: "A-", progressive_actions: 0, xt_added: 0.0, key_strengths: ["Maintained positional spacing in buildup shape"], tactical_errors: [], source_id: "opta_feed_pl_014" },
        { player_name: "T. Navarro", position: "LB", tactical_role: "Overlapping Wingback", role_execution_score: 6.5, off_ball_movement_grade: "B+", positional_discipline_grade: "B", progressive_actions: 0, xt_added: 0.0, key_strengths: ["Maintained positional spacing in buildup shape"], tactical_errors: ["Dropped rest-defense recovery line after 65'"], source_id: "opta_feed_pl_014" },
        { player_name: "R. Mendoza", position: "DM", tactical_role: "Single Pivot #6", role_execution_score: 7.9, off_ball_movement_grade: "B+", positional_discipline_grade: "A-", progressive_actions: 1, xt_added: 0.067, key_strengths: ["Generated 0.067 xT across 2 high-value actions"], tactical_errors: [], source_id: "opta_feed_pl_014" },
        { player_name: "E. Gallagher", position: "RCM", tactical_role: "Right Half-Space Mezzala", role_execution_score: 7.8, off_ball_movement_grade: "B+", positional_discipline_grade: "A-", progressive_actions: 1, xt_added: 0.051, key_strengths: ["Generated 0.051 xT across 1 high-value actions"], tactical_errors: [], source_id: "opta_feed_pl_014" },
        { player_name: "K. Okafor", position: "LCM", tactical_role: "Left Half-Space Creator", role_execution_score: 8.2, off_ball_movement_grade: "A", positional_discipline_grade: "A-", progressive_actions: 1, xt_added: 0.128, key_strengths: ["Generated 0.128 xT across 2 high-value actions"], tactical_errors: [], source_id: "opta_feed_pl_014" },
        { player_name: "S. Saka-Diallo", position: "RW", tactical_role: "Inverted Right Winger", role_execution_score: 8.9, off_ball_movement_grade: "A", positional_discipline_grade: "A-", progressive_actions: 1, xt_added: 0.285, key_strengths: ["Generated 0.285 xT across 2 high-value actions"], tactical_errors: [], source_id: "opta_feed_pl_014" },
        { player_name: "V. Larsen", position: "ST", tactical_role: "Channel-Running #9", role_execution_score: 8.0, off_ball_movement_grade: "A", positional_discipline_grade: "A-", progressive_actions: 0, xt_added: 0.23, key_strengths: ["Generated 0.230 xT across 2 high-value actions"], tactical_errors: [], source_id: "opta_feed_pl_014" },
        { player_name: "A. Ribeiro", position: "LW", tactical_role: "Touchline Isolation Winger", role_execution_score: 8.0, off_ball_movement_grade: "A", positional_discipline_grade: "A-", progressive_actions: 1, xt_added: 0.084, key_strengths: ["Generated 0.084 xT across 1 high-value actions"], tactical_errors: [], source_id: "opta_feed_pl_014" },
      ],
      manager_audit: {
        manager_name: "Mateo Alvarez",
        planned_formation: "4-3-3",
        observed_avg_shape: "3-2-5 in possession / 4-1-4-1 mid-block",
        adherence_score: 87.5,
        substitution_impact_summary: "Introduced C. Vance (72'), H. Tanaka (81'); Tanaka delivered a key progressive pass into Zone 14 at 85'.",
        tactical_verdict: "Effective half-space overload execution; late-game left-flank rest defense fatigue was mitigated by 72' LB substitution.",
        press_quote_alignment: "Aligned with post-match presser: 'Our 3-2-5 buildup created clean overloads in the right half-space, though our rest defense on the left side dropped too deep after minute 65.'",
        source_id: "postmatch_presser_014",
      },
      avg_positions: [
        { player_name: "D. Kovacic", position: "GK", shirt_number: 1, team_side: "home", x_m: 11.5, y_m: 34.0 },
        { player_name: "J. Sterling-Cole", position: "RB", shirt_number: 2, team_side: "home", x_m: 46.0, y_m: 56.5 },
        { player_name: "M. Saliba-Kone", position: "RCB", shirt_number: 4, team_side: "home", x_m: 38.0, y_m: 42.5 },
        { player_name: "L. Lindstrom", position: "LCB", shirt_number: 5, team_side: "home", x_m: 36.5, y_m: 25.5 },
        { player_name: "T. Navarro", position: "LB", shirt_number: 3, team_side: "home", x_m: 49.0, y_m: 11.5 },
        { player_name: "R. Mendoza", position: "DM", shirt_number: 6, team_side: "home", x_m: 51.5, y_m: 34.0 },
        { player_name: "E. Gallagher", position: "RCM", shirt_number: 8, team_side: "home", x_m: 64.0, y_m: 45.0 },
        { player_name: "K. Okafor", position: "LCM", shirt_number: 10, team_side: "home", x_m: 69.5, y_m: 22.0 },
        { player_name: "S. Saka-Diallo", position: "RW", shirt_number: 7, team_side: "home", x_m: 78.5, y_m: 54.0 },
        { player_name: "V. Larsen", position: "ST", shirt_number: 9, team_side: "home", x_m: 83.0, y_m: 34.5 },
        { player_name: "A. Ribeiro", position: "LW", shirt_number: 11, team_side: "home", x_m: 76.0, y_m: 15.0 },
      ],
      pass_network: [
        { from_player: "R. Mendoza", to_player: "K. Okafor", pass_count: 15, progressive_count: 4, source_id: "opta_feed_pl_014" },
        { from_player: "R. Mendoza", to_player: "E. Gallagher", pass_count: 17, progressive_count: 5, source_id: "opta_feed_pl_014" },
        { from_player: "E. Gallagher", to_player: "S. Saka-Diallo", pass_count: 13, progressive_count: 4, source_id: "opta_feed_pl_014" },
        { from_player: "M. Saliba-Kone", to_player: "R. Mendoza", pass_count: 19, progressive_count: 2, source_id: "opta_feed_pl_014" },
        { from_player: "K. Okafor", to_player: "A. Ribeiro", pass_count: 12, progressive_count: 3, source_id: "opta_feed_pl_014" },
        { from_player: "S. Saka-Diallo", to_player: "V. Larsen", pass_count: 10, progressive_count: 3, source_id: "opta_feed_pl_014" },
      ],
      shot_map: [
        { player_name: "V. Larsen", team_side: "home", minute: 12, x_m: 93.5, y_m: 37.0, xg: 0.31, xgot: 0.44, outcome: "Goal", source_id: "understat_xg_014" },
        { player_name: "M. Kerkez", team_side: "away", minute: 24, x_m: 88.0, y_m: 22.0, xg: 0.14, xgot: 0.19, outcome: "Goal", source_id: "understat_xg_014" },
        { player_name: "K. Okafor", team_side: "home", minute: 38, x_m: 87.5, y_m: 26.0, xg: 0.18, xgot: 0.24, outcome: "SavedShot", source_id: "understat_xg_014" },
        { player_name: "S. Saka-Diallo", team_side: "home", minute: 67, x_m: 92.0, y_m: 41.0, xg: 0.42, xgot: 0.58, outcome: "Goal", source_id: "understat_xg_014" },
        { player_name: "T. Dunk", team_side: "away", minute: 74, x_m: 94.0, y_m: 32.0, xg: 0.22, xgot: 0.16, outcome: "SavedShot", source_id: "understat_xg_014" },
        { player_name: "V. Larsen", team_side: "home", minute: 86, x_m: 91.0, y_m: 33.0, xg: 0.27, xgot: 0.31, outcome: "MissedShots", source_id: "understat_xg_014" },
      ],
      data_citations: ["opta_feed_pl_014", "understat_xg_014", "capology_wages_2026", "club_medical_report_w14", "postmatch_presser_014"],
    },
    squad_advice: {
      club_name: focusTeam,
      transfer_budget_eur: budgetEur,
      next_match_plan: {
        opponent: "Caledonia United",
        primary_formation: "4-3-3 (3-2-5 In-Possession)",
        fallback_formation: "4-2-3-1 Mid-Block",
        starting_xi: [
          { player_name: "D. Kovacic", role: "GK", x_m: 11.5, y_m: 34.0, tactical_instruction: "Maintain 3-2-5 buildup spacing." },
          { player_name: "J. Sterling-Cole", role: "RB", x_m: 46.0, y_m: 56.5, tactical_instruction: "Invert into right half-space." },
          { player_name: "M. Saliba-Kone", role: "RCB", x_m: 38.0, y_m: 42.5, tactical_instruction: "Lead 3+1 rest defense." },
          { player_name: "L. Lindstrom", role: "LCB", x_m: 36.5, y_m: 25.5, tactical_instruction: "Cover left-channel transitions." },
          { player_name: "C. Vance", role: "LB", x_m: 49.0, y_m: 11.5, tactical_instruction: "Hold conservative rest-defense depth (42m)." },
          { player_name: "R. Mendoza", role: "DM", x_m: 51.5, y_m: 34.0, tactical_instruction: "Anchor single pivot; screen Zone 14." },
          { player_name: "E. Gallagher", role: "RCM", x_m: 64.0, y_m: 45.0, tactical_instruction: "Overload right half-space." },
          { player_name: "K. Okafor", role: "LCM", x_m: 69.5, y_m: 22.0, tactical_instruction: "Receive between lines in left half-space." },
          { player_name: "S. Saka-Diallo", role: "RW", x_m: 78.5, y_m: 54.0, tactical_instruction: "Pin opponent LB wide, attack cutbacks." },
          { player_name: "V. Larsen", role: "ST", x_m: 83.0, y_m: 34.5, tactical_instruction: "Lead curved pressing trigger." },
          { player_name: "A. Ribeiro", role: "LW", x_m: 76.0, y_m: 15.0, tactical_instruction: "Isolate 1v1 on weak-side switch." },
        ],
        matchup_exploits: [
          "Target Caledonia United weakness: High right-back positioning leaves the right half-space exposed during counter-transitions.",
          "Overload right half-space with Gallagher + Saka-Diallo diagonal combinations.",
        ],
        pressing_plan: "Trigger high press on opponent right-back touchline receptions; force play into central trap.",
        rest_defense_structure: "3+1 rest defense (Saliba-Kone, Lindstrom, Vance + Mendoza) during final-third sustained possession.",
      },
      squad_gaps: [
        { position_zone: "LB (Left Flank / Rest Defense)", severity: "HIGH", diagnostic: "T. Navarro flagged HAMSTRING_DOUBT (4_YELLOW_CARDS); immediate rotation & upgrade needed.", source_id: "club_medical_report_w14" },
        { position_zone: "DM (Single Pivot Cover)", severity: "MEDIUM", diagnostic: "R. Mendoza played all 90 mins with high pressing load; lacks like-for-like progressive passer cover.", source_id: "opta_feed_pl_014" },
      ],
      transfer_targets: [
        { player_name: "A. Wharton-Bell", current_club: "Crystal Palace", position: "DM", age: 22, tactical_fit_score: 93.2, form_trajectory: "Rising (+0.11 xG+xA/90 over last 10 matches)", contract_expiry: "2028-06-30", estimated_market_value_eur: 45000000, weekly_wage_eur: 95000, statistical_justification: "8.4 prog. passes/90, 2.1 prog. carries/90, 0.19 xG+xA/90.", injury_adaptation_risk: "MEDIUM" as const, risk_notes: "Minor groin strain (14 days) in 2025", commercial_reach_index: 74.0, source_id: "capology_wages_2026" },
        { player_name: "M. Gutierrez", current_club: "Girona FC", position: "LB", age: 24, tactical_fit_score: 92.1, form_trajectory: "Rising (+0.11 xG+xA/90 over last 10 matches)", contract_expiry: "2027-06-30", estimated_market_value_eur: 29000000, weekly_wage_eur: 68000, statistical_justification: "7.1 prog. passes/90, 4.2 prog. carries/90, 0.31 xG+xA/90.", injury_adaptation_risk: "LOW" as const, risk_notes: "94% match availability over last 2 seasons", commercial_reach_index: 81.0, source_id: "capology_wages_2026" },
        { player_name: "J. Hato-Vries", current_club: "Ajax Amsterdam", position: "LB", age: 20, tactical_fit_score: 91.6, form_trajectory: "Rising (+0.11 xG+xA/90 over last 10 matches)", contract_expiry: "2027-06-30", estimated_market_value_eur: 34000000, weekly_wage_eur: 75000, statistical_justification: "6.8 prog. passes/90, 3.4 prog. carries/90, 0.24 xG+xA/90.", injury_adaptation_risk: "LOW" as const, risk_notes: "Zero soft-tissue absences in 24 months", commercial_reach_index: 78.0, source_id: "capology_wages_2026" },
        { player_name: "N. Williams-Junior", current_club: "Athletic Club", position: "LW", age: 23, tactical_fit_score: 89.2, form_trajectory: "Rising (+0.11 xG+xA/90 over last 10 matches)", contract_expiry: "2027-06-30", estimated_market_value_eur: 58000000, weekly_wage_eur: 135000, statistical_justification: "3.9 prog. passes/90, 6.7 prog. carries/90, 0.62 xG+xA/90.", injury_adaptation_risk: "LOW" as const, risk_notes: "Clean hamstring record", commercial_reach_index: 92.0, source_id: "capology_wages_2026" },
      ].filter((t) => t.estimated_market_value_eur <= budgetEur),
      data_citations: ["opta_feed_pl_014", "capology_wages_2026", "club_medical_report_w14"],
    },
    brand_playbook: {
      club_name: focusTeam,
      club_campaigns: [
        {
          title: "Docklands High-Press Sustainability Series",
          sponsorship_category: "Clean Energy & Wearable Telemetry Partner",
          digital_matchday_activation: "Matchday LED + social reel tracking live pressing-trap distance covered, anchored to the 67' 3-pass pressing sequence.",
          on_pitch_anchor: "Home PPDA 9.0 & 2-1 win; heritage: Founded 1894 docklands identity.",
          timing_sentiment_risk: "LOW",
          risk_rationale: "Strong post-win supporter sentiment and positive academy/pressing narrative.",
          source_id: "postmatch_presser_014",
        },
        {
          title: "Half-Space Precision Analytics Hub",
          sponsorship_category: "B2B Cloud & Sports Tech Partner",
          digital_matchday_activation: "Interactive post-match xT pass-network breakdown for season-ticket holders.",
          on_pitch_anchor: "Home xT 0.961 and 4 progressive passes.",
          timing_sentiment_risk: "LOW",
          risk_rationale: "Purely performance-backed data storytelling with zero disciplinary exposure.",
          source_id: "postmatch_presser_014",
        },
      ],
      player_playbooks: [
        { player_name: "S. Saka-Diallo", brand_archetype: "Explosive Half-Space Icon", partnership_verticals: ["Global Apparel / Footwear", "Fintech & Gaming Lifestyle"], on_pitch_viral_hook: "67' pressing-trap match-winner viral across supporter channels", timing_sentiment_risk: "LOW", risk_rationale: "GREENLIGHT: Clean disciplinary record and strong fan sentiment (0.95).", source_id: "capology_wages_2026" },
        { player_name: "K. Okafor", brand_archetype: "Midfield Metronome", partnership_verticals: ["Global Apparel / Footwear", "Fintech & Gaming Lifestyle"], on_pitch_viral_hook: "Form rating 8.1/10 in 2-1 win vs Albion Athletic", timing_sentiment_risk: "LOW", risk_rationale: "GREENLIGHT: Clean disciplinary record and strong fan sentiment (0.91).", source_id: "capology_wages_2026" },
        { player_name: "R. Mendoza", brand_archetype: "Midfield Metronome", partnership_verticals: ["Global Apparel / Footwear", "Fintech & Gaming Lifestyle"], on_pitch_viral_hook: "Form rating 8.4/10 in 2-1 win vs Albion Athletic", timing_sentiment_risk: "LOW", risk_rationale: "GREENLIGHT: Clean disciplinary record and strong fan sentiment (0.89).", source_id: "capology_wages_2026" },
        { player_name: "T. Navarro", brand_archetype: "Relentless Wingback", partnership_verticals: ["Recovery & Rehab Nutrition", "Digital Q&A"], on_pitch_viral_hook: "Form rating 6.4/10 in 2-1 win vs Albion Athletic", timing_sentiment_risk: "MEDIUM", risk_rationale: "CAUTION: HAMSTRING_DOUBT / 4_YELLOW_CARDS; avoid availability-dependent matchday activations.", source_id: "club_medical_report_w14" },
        { player_name: "V. Larsen", brand_archetype: "Box Predator #9", partnership_verticals: ["Community Youth Clinic (Low-Key)", "Internal Media Rehab"], on_pitch_viral_hook: "Form rating 7.9/10 in 2-1 win vs Albion Athletic", timing_sentiment_risk: "HIGH", risk_rationale: "PAUSED/DOWNGRADED: RECENT_MEDIA_CONTROVERSY (sentiment 0.34); defer external brand shoots.", source_id: "postmatch_presser_014" },
      ],
      manager_angles: [
        {
          manager_name: "Mateo Alvarez",
          thought_leadership_theme: "Modern 3-2-5 Buildup & Rest-Defense Accountability",
          press_narrative_action: "Publish short tactical chalkboard clip explaining the 72' LB adjustment and 67' pressing trap to reinforce tactical authority ahead of Caledonia United.",
          media_channel: "Club YouTube & Coaching Leadership Podcast",
          timing_sentiment_risk: "LOW",
          risk_rationale: "Manager's candid post-match self-critique aligned 100% with observed xT data.",
          source_id: "postmatch_presser_014",
        },
      ],
      data_citations: ["opta_feed_pl_014", "understat_xg_014", "capology_wages_2026", "club_medical_report_w14", "postmatch_presser_014"],
    },
  };
}

export function buildStaticVisionFrames() {
  const frames = [];
  for (let f = 0; f < 12; f++) {
    for (let i = 0; i < 10; i++) {
      const isHome = i < 5;
      frames.push({
        frame_idx: f,
        timestamp_s: f * 0.5,
        entity_type: isHome ? "home_player" : "away_player",
        track_id: i + 1,
        x_m: Number((28 + i * 5 + f * 0.9).toFixed(2)),
        y_m: Number((16 + ((i * 11) % 36) + Math.sin(f * 0.5 + i) * 2).toFixed(2)),
      });
    }
    frames.push({
      frame_idx: f,
      timestamp_s: f * 0.5,
      entity_type: "ball",
      track_id: 99,
      x_m: Number((52 + f * 1.4).toFixed(2)),
      y_m: Number((34 - f * 0.6).toFixed(2)),
    });
  }
  return {
    clip_name: "northbridge_67min_press.mp4",
    frames_processed: 12,
    homography_reprojection_error_m: 0.0,
    avg_vertical_compactness_m: 21.89,
    avg_horizontal_compactness_m: 34.2,
    defensive_line_height_m: 30.06,
    detected_pressing_traps: ["Right half-space touchline trap at t=2.5s (vertical compactness < 29m)"],
    replay_frames: frames,
    source_id: "cv_homography:northbridge_67min_press.mp4",
  };
}
