"use client";

import React, { useState } from "react";
import { SquadAdvice } from "@/types/intelligence";
import { evaluateSandbox, runMonteCarlo } from "@/lib/api";
import { Target, AlertTriangle, CheckCircle2, Cpu, Sliders } from "lucide-react";

interface MonteCarloResult {
  iterations: number;
  runtime_ms: number;
  win_prob_delta: number;
  baseline: { win_prob: number; draw_prob: number; loss_prob: number; most_likely_scoreline: string };
  recommended: { win_prob: number; draw_prob: number; loss_prob: number; most_likely_scoreline: string };
  ffp_compliance?: {
    projected_squad_cost_ratio: number;
    uefa_70pct_compliant: boolean;
    psr_status: string;
    agent_outreach_brief: string;
  };
}

interface SandboxResult {
  projected_xt_per_90: number;
  vertical_compactness_m: number;
  weekly_wage_bill_eur: number;
  squad_commercial_reach_avg: number;
  chemistry_index: number;
  tactical_summary: string;
}

export function RecruitmentTab({ advice }: { advice: SquadAdvice }) {
  const [posFilter, setPosFilter] = useState<string>("ALL");
  const [mcResult, setMcResult] = useState<MonteCarloResult | null>(null);
  const [sandboxResult, setSandboxResult] = useState<SandboxResult | null>(null);
  const [injectedPlayer, setInjectedPlayer] = useState<string | null>(null);

  async function handleRunMonteCarlo() {
    const topTarget = advice.transfer_targets[0];
    const res = await runMonteCarlo({
      home_xg_mean: 1.45,
      away_xg_mean: 1.1,
      player_name: topTarget?.player_name ?? "J. Hato-Vries",
      ffp: topTarget
        ? {
            transfer_fee_eur: topTarget.estimated_market_value_eur,
            contract_years: 5,
            annual_wage_eur: topTarget.weekly_wage_eur * 52,
          }
        : undefined,
    });
    setMcResult(res);
  }

  async function handleInjectTransferTarget(targetName: string, position: string, wage: number, reach: number) {
    setInjectedPlayer(targetName);
    const lineup = advice.next_match_plan.starting_xi.map((slot) =>
      slot.role === position
        ? {
            player_name: targetName,
            role: slot.role,
            x_m: slot.x_m,
            y_m: slot.y_m,
            weekly_wage_eur: wage,
            xt_contribution: 0.21,
            commercial_reach_index: reach,
          }
        : {
            player_name: slot.player_name,
            role: slot.role,
            x_m: slot.x_m,
            y_m: slot.y_m,
            weekly_wage_eur: 95000,
            xt_contribution: 0.14,
            commercial_reach_index: 72.0,
          }
    );
    const res = await evaluateSandbox({ club_name: advice.club_name, lineup });
    setSandboxResult(res);
  }

  const positions = ["ALL", ...Array.from(new Set(advice.transfer_targets.map((t) => t.position)))];
  const filteredTargets =
    posFilter === "ALL"
      ? advice.transfer_targets
      : advice.transfer_targets.filter((t) => t.position === posFilter);

  return (
    <div className="flex flex-col gap-4">
      {/* Next-Match Tactical Plan & Squad Gaps */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <div className="obsidian-card p-4 flex flex-col gap-2">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold uppercase tracking-wider text-emeraldPitch flex items-center gap-1.5">
              <Target className="w-4 h-4" /> Next-Match Plan vs {advice.next_match_plan.opponent}
            </span>
            <span className="text-[11px] font-mono text-cyanTactical">
              {advice.next_match_plan.primary_formation}
            </span>
          </div>
          <p className="text-xs text-slate-300">
            <strong className="text-slate-100">Fallback:</strong> {advice.next_match_plan.fallback_formation}
          </p>
          <p className="text-xs text-slate-300">
            <strong className="text-slate-100">Pressing Plan:</strong> {advice.next_match_plan.pressing_plan}
          </p>
          <p className="text-xs text-slate-300">
            <strong className="text-slate-100">Rest Defense:</strong> {advice.next_match_plan.rest_defense_structure}
          </p>
          <ul className="mt-1 space-y-1 text-xs text-slate-300 list-disc list-inside">
            {advice.next_match_plan.matchup_exploits.map((ex, i) => (
              <li key={i}>{ex}</li>
            ))}
          </ul>
        </div>

        <div className="obsidian-card p-4 flex flex-col gap-2.5">
          <h4 className="text-xs font-semibold uppercase tracking-wider text-amberWarn flex items-center gap-1.5">
            <AlertTriangle className="w-4 h-4" /> Structural Squad Gaps
          </h4>
          <div className="flex flex-col gap-2">
            {advice.squad_gaps.map((gap, i) => (
              <div key={i} className="rounded-lg bg-[#090D16] p-2.5 border border-white/10">
                <div className="flex items-center justify-between mb-1">
                  <span className="text-xs font-semibold text-slate-100">{gap.position_zone}</span>
                  <span
                    className={`px-2 py-0.5 rounded text-[10px] font-mono font-bold ${
                      gap.severity === "HIGH"
                        ? "bg-crimsonRisk/20 text-crimsonRisk"
                        : "bg-amberWarn/20 text-amberWarn"
                    }`}
                  >
                    {gap.severity}
                  </span>
                </div>
                <p className="text-xs text-slate-300">{gap.diagnostic}</p>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Filterable Transfer Shortlist */}
      <div className="obsidian-card p-4 flex flex-col gap-3">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div>
            <h4 className="text-xs font-semibold uppercase tracking-wider text-slate-100">
              Transfer Target Shortlist (Budget: €{(advice.transfer_budget_eur / 1_000_000).toFixed(1)}M)
            </h4>
          </div>
          <div className="flex gap-1">
            {positions.map((pos) => (
              <button
                key={pos}
                onClick={() => setPosFilter(pos)}
                className={`px-2.5 py-1 text-xs rounded-md font-mono transition ${
                  posFilter === pos
                    ? "bg-cyanTactical/20 text-cyanTactical border border-cyanTactical/40"
                    : "bg-[#090D16] text-slate-400 border border-white/10 hover:text-slate-200"
                }`}
              >
                {pos}
              </button>
            ))}
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
          {filteredTargets.map((t) => (
            <div key={t.player_name} className="rounded-lg bg-[#090D16] p-3.5 border border-white/10 flex flex-col gap-2">
              <div className="flex items-start justify-between">
                <div>
                  <h5 className="text-sm font-semibold text-slate-100">{t.player_name}</h5>
                  <p className="text-xs text-slate-400">
                    {t.current_club} · {t.position} · Age {t.age}
                  </p>
                </div>
                <div className="text-right">
                  <span className="text-sm font-mono font-bold text-emeraldPitch tabular-nums">
                    {t.tactical_fit_score}/100
                  </span>
                  <p className="text-[10px] text-slate-400">Tactical Fit</p>
                </div>
              </div>

              <div className="grid grid-cols-3 gap-2 text-[11px] font-mono tabular-nums bg-[#111827] p-2 rounded">
                <div>
                  <span className="text-slate-400 block">Market Val</span>
                  <span className="text-slate-100">€{(t.estimated_market_value_eur / 1_000_000).toFixed(1)}M</span>
                </div>
                <div>
                  <span className="text-slate-400 block">Wage/wk</span>
                  <span className="text-slate-100">€{(t.weekly_wage_eur / 1000).toFixed(0)}k</span>
                </div>
                <div>
                  <span className="text-slate-400 block">Expiry</span>
                  <span className="text-slate-100">{t.contract_expiry}</span>
                </div>
              </div>

              <p className="text-xs text-slate-300">{t.statistical_justification}</p>

              <div className="flex items-center justify-between text-[11px] pt-1 border-t border-white/5">
                <span className="text-slate-400 flex items-center gap-1">
                  <CheckCircle2 className="w-3.5 h-3.5 text-emeraldPitch" /> {t.risk_notes}
                </span>
                <div className="flex items-center gap-1.5">
                  <button
                    onClick={() =>
                      handleInjectTransferTarget(
                        t.player_name,
                        t.position,
                        t.weekly_wage_eur,
                        t.commercial_reach_index
                      )
                    }
                    className={`px-2 py-0.5 rounded font-mono text-[10px] border transition ${
                      injectedPlayer === t.player_name
                        ? "bg-cyanTactical/20 border-cyanTactical text-cyanTactical"
                        : "bg-[#111827] border-white/15 text-slate-300 hover:border-cyanTactical/50"
                    }`}
                  >
                    {injectedPlayer === t.player_name ? "Active in Sandbox" : "Test in What-If XI"}
                  </button>
                  <span
                    className={`px-1.5 py-0.5 rounded font-mono font-semibold ${
                      t.injury_adaptation_risk === "LOW"
                        ? "bg-emeraldPitch/15 text-emeraldPitch"
                        : "bg-amberWarn/15 text-amberWarn"
                    }`}
                  >
                    {t.injury_adaptation_risk} RISK
                  </span>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* v2 Monte Carlo Simulator & FFP/PSR + What-If Sandbox */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <div className="obsidian-card p-4 flex flex-col gap-3">
          <div className="flex items-center justify-between">
            <h4 className="text-xs font-semibold uppercase tracking-wider text-cyanTactical flex items-center gap-1.5">
              <Cpu className="w-4 h-4" /> Monte Carlo (10k Runs) &amp; FFP/PSR
            </h4>
            <button
              onClick={handleRunMonteCarlo}
              className="px-3 py-1 rounded-lg bg-cyanTactical/20 border border-cyanTactical/40 text-xs text-cyanTactical font-semibold hover:bg-cyanTactical/30"
            >
              Run 10k Simulation
            </button>
          </div>
          {mcResult ? (
            <div className="space-y-2 text-xs">
              <div className="grid grid-cols-3 gap-2 bg-[#090D16] p-2.5 rounded font-mono tabular-nums">
                <div>
                  <span className="text-slate-400 block text-[10px]">Baseline Win</span>
                  <span className="text-slate-100">{mcResult.baseline.win_prob}%</span>
                </div>
                <div>
                  <span className="text-slate-400 block text-[10px]">Recommended Win</span>
                  <span className="text-emeraldPitch font-bold">{mcResult.recommended.win_prob}%</span>
                </div>
                <div>
                  <span className="text-slate-400 block text-[10px]">Runtime</span>
                  <span className="text-cyanTactical">{mcResult.runtime_ms} ms</span>
                </div>
              </div>
              {mcResult.ffp_compliance && (
                <div className="bg-[#090D16] p-2.5 rounded border border-white/10 space-y-1">
                  <div className="flex items-center justify-between font-mono">
                    <span className="text-slate-300">
                      Squad Cost Ratio: <strong>{mcResult.ffp_compliance.projected_squad_cost_ratio}%</strong>
                    </span>
                    <span className="text-emeraldPitch">
                      {mcResult.ffp_compliance.uefa_70pct_compliant ? "UEFA 70% COMPLIANT" : "BREACH RISK"}
                    </span>
                  </div>
                  <p className="text-[11px] text-slate-400">{mcResult.ffp_compliance.agent_outreach_brief}</p>
                </div>
              )}
            </div>
          ) : (
            <p className="text-xs text-slate-400">
              Click <strong className="text-slate-200">Run 10k Simulation</strong> to compare Baseline vs Recommended XI win probabilities and UEFA PSR compliance.
            </p>
          )}
        </div>

        <div className="obsidian-card p-4 flex flex-col gap-3">
          <h4 className="text-xs font-semibold uppercase tracking-wider text-emeraldPitch flex items-center gap-1.5">
            <Sliders className="w-4 h-4" /> Interactive &quot;What-If&quot; Pitch Sandbox
          </h4>
          {sandboxResult ? (
            <div className="space-y-2 text-xs">
              <div className="grid grid-cols-2 gap-2 bg-[#090D16] p-2.5 rounded font-mono tabular-nums">
                <div>
                  <span className="text-slate-400 block text-[10px]">Projected xT/90</span>
                  <span className="text-emeraldPitch font-bold">{sandboxResult.projected_xt_per_90}</span>
                </div>
                <div>
                  <span className="text-slate-400 block text-[10px]">Chemistry Index</span>
                  <span className="text-cyanTactical font-bold">{sandboxResult.chemistry_index}/100</span>
                </div>
                <div>
                  <span className="text-slate-400 block text-[10px]">Weekly Wage Bill</span>
                  <span className="text-slate-100">€{(sandboxResult.weekly_wage_bill_eur / 1000).toFixed(0)}k</span>
                </div>
                <div>
                  <span className="text-slate-400 block text-[10px]">Commercial Reach</span>
                  <span className="text-slate-100">{sandboxResult.squad_commercial_reach_avg}</span>
                </div>
              </div>
              <p className="text-slate-300">{sandboxResult.tactical_summary}</p>
            </div>
          ) : (
            <p className="text-xs text-slate-400">
              Click <strong className="text-slate-200">Test in What-If XI</strong> on any Transfer Target card above to recalculate xT progression, wage impact, and commercial reach live.
            </p>
          )}
        </div>
      </div>
    </div>
  );
}
