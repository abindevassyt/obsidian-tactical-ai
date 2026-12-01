import { z } from "zod";

export const RiskLevelSchema = z.enum(["LOW", "MEDIUM", "HIGH"]);
export type RiskLevel = z.infer<typeof RiskLevelSchema>;

export const CitedMetricSchema = z.object({
  label: z.string(),
  value: z.union([z.number(), z.string()]),
  unit: z.string(),
  source_id: z.string(),
});
export type CitedMetric = z.infer<typeof CitedMetricSchema>;

export const AvgPlayerPositionSchema = z.object({
  player_name: z.string(),
  position: z.string(),
  shirt_number: z.number(),
  team_side: z.string(),
  x_m: z.number(),
  y_m: z.number(),
});

export const PassNetworkEdgeSchema = z.object({
  from_player: z.string(),
  to_player: z.string(),
  pass_count: z.number(),
  progressive_count: z.number(),
  source_id: z.string(),
});

export const ShotMapPointSchema = z.object({
  player_name: z.string(),
  team_side: z.string(),
  minute: z.number(),
  x_m: z.number(),
  y_m: z.number(),
  xg: z.number(),
  xgot: z.number().nullable().optional(),
  outcome: z.string(),
  source_id: z.string(),
});

export const MatchAnalysisSchema = z.object({
  match_ref: z.string(),
  focus_team: z.string(),
  opponent_team: z.string(),
  scoreline: z.string(),
  factual_metrics: z.object({
    home_xg: CitedMetricSchema,
    away_xg: CitedMetricSchema,
    home_xgot: CitedMetricSchema,
    away_xgot: CitedMetricSchema,
    home_ppda: CitedMetricSchema,
    away_ppda: CitedMetricSchema,
    home_progressive_passes: CitedMetricSchema,
    away_progressive_passes: CitedMetricSchema,
    home_progressive_carries: CitedMetricSchema,
    away_progressive_carries: CitedMetricSchema,
    home_xt_total: CitedMetricSchema,
    away_xt_total: CitedMetricSchema,
    defensive_line_height_m: CitedMetricSchema,
    vertical_compactness_m: CitedMetricSchema,
  }),
  tactical_interpretation: z.object({
    buildup_shape: z.string(),
    out_of_possession_shape: z.string(),
    pressing_triggers: z.array(z.string()),
    half_space_dominance: z.string(),
    rest_defense_assessment: z.string(),
    transition_efficiency_summary: z.string(),
  }),
  player_evaluations: z.array(
    z.object({
      player_name: z.string(),
      position: z.string(),
      tactical_role: z.string(),
      role_execution_score: z.number(),
      off_ball_movement_grade: z.string(),
      positional_discipline_grade: z.string(),
      progressive_actions: z.number(),
      xt_added: z.number(),
      key_strengths: z.array(z.string()),
      tactical_errors: z.array(z.string()),
      source_id: z.string(),
    })
  ),
  manager_audit: z.object({
    manager_name: z.string(),
    planned_formation: z.string(),
    observed_avg_shape: z.string(),
    adherence_score: z.number(),
    substitution_impact_summary: z.string(),
    tactical_verdict: z.string(),
    press_quote_alignment: z.string(),
    source_id: z.string(),
  }),
  avg_positions: z.array(AvgPlayerPositionSchema),
  pass_network: z.array(PassNetworkEdgeSchema),
  shot_map: z.array(ShotMapPointSchema),
  data_citations: z.array(z.string()),
});
export type MatchAnalysis = z.infer<typeof MatchAnalysisSchema>;

export const SquadAdviceSchema = z.object({
  club_name: z.string(),
  transfer_budget_eur: z.number(),
  next_match_plan: z.object({
    opponent: z.string(),
    primary_formation: z.string(),
    fallback_formation: z.string(),
    starting_xi: z.array(
      z.object({
        player_name: z.string(),
        role: z.string(),
        x_m: z.number(),
        y_m: z.number(),
        tactical_instruction: z.string(),
      })
    ),
    matchup_exploits: z.array(z.string()),
    pressing_plan: z.string(),
    rest_defense_structure: z.string(),
  }),
  squad_gaps: z.array(
    z.object({
      position_zone: z.string(),
      severity: RiskLevelSchema,
      diagnostic: z.string(),
      source_id: z.string(),
    })
  ),
  transfer_targets: z.array(
    z.object({
      player_name: z.string(),
      current_club: z.string(),
      position: z.string(),
      age: z.number(),
      tactical_fit_score: z.number(),
      form_trajectory: z.string(),
      contract_expiry: z.string(),
      estimated_market_value_eur: z.number(),
      weekly_wage_eur: z.number(),
      statistical_justification: z.string(),
      injury_adaptation_risk: RiskLevelSchema,
      risk_notes: z.string(),
      commercial_reach_index: z.number(),
      source_id: z.string(),
    })
  ),
  data_citations: z.array(z.string()),
});
export type SquadAdvice = z.infer<typeof SquadAdviceSchema>;

export const BrandPlaybookSchema = z.object({
  club_name: z.string(),
  club_campaigns: z.array(
    z.object({
      title: z.string(),
      sponsorship_category: z.string(),
      digital_matchday_activation: z.string(),
      on_pitch_anchor: z.string(),
      timing_sentiment_risk: RiskLevelSchema,
      risk_rationale: z.string(),
      source_id: z.string(),
    })
  ),
  player_playbooks: z.array(
    z.object({
      player_name: z.string(),
      brand_archetype: z.string(),
      partnership_verticals: z.array(z.string()),
      on_pitch_viral_hook: z.string(),
      timing_sentiment_risk: RiskLevelSchema,
      risk_rationale: z.string(),
      source_id: z.string(),
    })
  ),
  manager_angles: z.array(
    z.object({
      manager_name: z.string(),
      thought_leadership_theme: z.string(),
      press_narrative_action: z.string(),
      media_channel: z.string(),
      timing_sentiment_risk: RiskLevelSchema,
      risk_rationale: z.string(),
      source_id: z.string(),
    })
  ),
  data_citations: z.array(z.string()),
});
export type BrandPlaybook = z.infer<typeof BrandPlaybookSchema>;

export const AuditResponseSchema = z.object({
  audit_id: z.string(),
  status: z.string(),
  match_analysis: MatchAnalysisSchema,
  squad_advice: SquadAdviceSchema,
  brand_playbook: BrandPlaybookSchema,
  progress: z.array(
    z.object({
      audit_id: z.string(),
      node: z.string(),
      status: z.string(),
      detail: z.string(),
    })
  ),
});
export type AuditResponse = z.infer<typeof AuditResponseSchema>;
