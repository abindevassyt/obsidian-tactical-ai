"use client";

import React from "react";
import { MatchAnalysis } from "@/types/intelligence";
import { ShieldAlert, Zap, Award } from "lucide-react";

export function TacticalTab({ analysis }: { analysis: MatchAnalysis }) {
  const fm = analysis.factual_metrics;
  const kpis = [
    fm.home_xg,
    fm.home_ppda,
    fm.home_progressive_passes,
    fm.home_xt_total,
    fm.defensive_line_height_m,
    fm.vertical_compactness_m,
  ];

  return (
    <div className="flex flex-col gap-4">
      {/* Factual Metrics Strip */}
      <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
        {kpis.map((kpi) => (
          <div key={kpi.label} className="obsidian-card p-3 flex flex-col justify-between">
            <span className="text-[11px] uppercase tracking-wider text-slate-400">{kpi.label}</span>
            <div className="mt-1 flex items-baseline justify-between">
              <span className="text-xl font-bold font-mono tabular-nums text-slate-50">
                {kpi.value} <span className="text-xs text-cyanTactical">{kpi.unit}</span>
              </span>
              <span className="text-[10px] font-mono text-slate-500 truncate max-w-[110px]" title={kpi.source_id}>
                {kpi.source_id}
              </span>
            </div>
          </div>
        ))}
      </div>

      {/* Tactical Interpretation & Manager Scorecard */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <div className="obsidian-card p-4 flex flex-col gap-2.5">
          <div className="flex items-center gap-2 text-emeraldPitch text-xs font-semibold uppercase tracking-wider">
            <Zap className="w-4 h-4" /> Team Tactical Breakdown
          </div>
          <div className="text-xs text-slate-300 space-y-2">
            <p><strong className="text-slate-100">Buildup Shape:</strong> {analysis.tactical_interpretation.buildup_shape}</p>
            <p><strong className="text-slate-100">Out-of-Possession:</strong> {analysis.tactical_interpretation.out_of_possession_shape}</p>
            <p><strong className="text-slate-100">Half-Spaces:</strong> {analysis.tactical_interpretation.half_space_dominance}</p>
            <p><strong className="text-slate-100">Rest Defense:</strong> {analysis.tactical_interpretation.rest_defense_assessment}</p>
          </div>
        </div>

        <div className="obsidian-card p-4 flex flex-col gap-2.5">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2 text-cyanTactical text-xs font-semibold uppercase tracking-wider">
              <Award className="w-4 h-4" /> Manager Execution Scorecard
            </div>
            <span className="px-2 py-0.5 rounded bg-emeraldPitch/15 text-emeraldPitch font-mono text-xs font-semibold tabular-nums">
              {analysis.manager_audit.adherence_score}% Adherence
            </span>
          </div>
          <div className="text-xs text-slate-300 space-y-2">
            <p><strong className="text-slate-100">Manager:</strong> {analysis.manager_audit.manager_name} ({analysis.manager_audit.planned_formation} → {analysis.manager_audit.observed_avg_shape})</p>
            <p><strong className="text-slate-100">Substitutions:</strong> {analysis.manager_audit.substitution_impact_summary}</p>
            <p><strong className="text-slate-100">Verdict:</strong> {analysis.manager_audit.tactical_verdict}</p>
            <p className="text-slate-400 italic">{analysis.manager_audit.press_quote_alignment}</p>
          </div>
        </div>
      </div>

      {/* Role-Based Player Ratings */}
      <div className="obsidian-card p-4 overflow-x-auto">
        <div className="flex items-center justify-between mb-3">
          <h4 className="text-xs font-semibold uppercase tracking-wider text-slate-200">
            Role-Based Player Tactical Evaluations
          </h4>
          <span className="text-[11px] text-slate-400 font-mono">{analysis.player_evaluations.length} players audited</span>
        </div>
        <table className="w-full text-left text-xs">
          <thead className="text-slate-400 border-b border-white/10">
            <tr>
              <th className="py-2 pr-3">Player</th>
              <th className="py-2 pr-3">Tactical Role</th>
              <th className="py-2 pr-3">Exec</th>
              <th className="py-2 pr-3">xT</th>
              <th className="py-2 pr-3">Prog</th>
              <th className="py-2">Key Tactical Note</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-white/5">
            {analysis.player_evaluations.map((p) => (
              <tr key={p.player_name} className="hover:bg-white/[0.02]">
                <td className="py-2 pr-3 font-medium text-slate-100">
                  {p.player_name} <span className="text-slate-500 font-mono">({p.position})</span>
                </td>
                <td className="py-2 pr-3 text-slate-300">{p.tactical_role}</td>
                <td className="py-2 pr-3 font-mono tabular-nums text-emeraldPitch font-semibold">
                  {p.role_execution_score.toFixed(1)}
                </td>
                <td className="py-2 pr-3 font-mono tabular-nums text-cyanTactical">
                  {p.xt_added.toFixed(3)}
                </td>
                <td className="py-2 pr-3 font-mono tabular-nums text-slate-300">{p.progressive_actions}</td>
                <td className="py-2 text-slate-300">
                  {p.tactical_errors.length > 0 ? (
                    <span className="inline-flex items-center gap-1 text-amberWarn">
                      <ShieldAlert className="w-3.5 h-3.5" /> {p.tactical_errors[0]}
                    </span>
                  ) : (
                    p.key_strengths[0]
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
