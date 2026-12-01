"use client";

import React from "react";
import { BrandPlaybook, RiskLevel } from "@/types/intelligence";
import { getExportUrl } from "@/lib/api";
import { FileDown, Presentation, Sparkles } from "lucide-react";

function RiskBadge({ risk }: { risk: RiskLevel }) {
  const styles =
    risk === "LOW"
      ? "bg-emeraldPitch/15 text-emeraldPitch border-emeraldPitch/30"
      : risk === "MEDIUM"
      ? "bg-amberWarn/15 text-amberWarn border-amberWarn/30"
      : "bg-crimsonRisk/15 text-crimsonRisk border-crimsonRisk/30";
  return (
    <span className={`px-2 py-0.5 rounded border text-[10px] font-mono font-bold ${styles}`}>
      {risk} RISK
    </span>
  );
}

export function BrandingTab({
  playbook,
  auditId,
}: {
  playbook: BrandPlaybook;
  auditId: string;
}) {
  return (
    <div className="flex flex-col gap-4">
      {/* Export Action Bar */}
      <div className="obsidian-card p-3 flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-2 text-xs text-slate-300">
          <Sparkles className="w-4 h-4 text-cyanTactical" />
          <span>Commercial Playbooks grounded in verified on-pitch telemetry &amp; media sentiment</span>
        </div>
        <div className="flex gap-2">
          <a
            href={getExportUrl(auditId, "md")}
            className="px-3 py-1.5 rounded-lg bg-[#090D16] border border-white/15 text-xs text-slate-200 hover:border-cyanTactical/50 inline-flex items-center gap-1.5"
          >
            <FileDown className="w-3.5 h-3.5" /> Markdown
          </a>
          <a
            href={getExportUrl(auditId, "pdf")}
            className="px-3 py-1.5 rounded-lg bg-emeraldPitch/20 border border-emeraldPitch/40 text-xs text-emeraldPitch font-medium hover:bg-emeraldPitch/30 inline-flex items-center gap-1.5"
          >
            <FileDown className="w-3.5 h-3.5" /> Export PDF Brief
          </a>
          <a
            href={getExportUrl(auditId, "pptx")}
            className="px-3 py-1.5 rounded-lg bg-cyanTactical/20 border border-cyanTactical/40 text-xs text-cyanTactical font-medium hover:bg-cyanTactical/30 inline-flex items-center gap-1.5"
          >
            <Presentation className="w-3.5 h-3.5" /> Sponsor Deck (.pptx)
          </a>
        </div>
      </div>

      {/* Club Campaigns */}
      <div className="obsidian-card p-4 flex flex-col gap-3">
        <h4 className="text-xs font-semibold uppercase tracking-wider text-slate-200">
          Club Sponsorship &amp; Matchday Campaigns
        </h4>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
          {playbook.club_campaigns.map((c, i) => (
            <div key={i} className="rounded-lg bg-[#090D16] p-3.5 border border-white/10 flex flex-col gap-2">
              <div className="flex items-start justify-between gap-2">
                <div>
                  <h5 className="text-sm font-semibold text-slate-100">{c.title}</h5>
                  <span className="text-[11px] text-cyanTactical">{c.sponsorship_category}</span>
                </div>
                <RiskBadge risk={c.timing_sentiment_risk} />
              </div>
              <p className="text-xs text-slate-300">{c.digital_matchday_activation}</p>
              <p className="text-[11px] text-slate-400">
                <strong className="text-slate-300">On-Pitch Anchor:</strong> {c.on_pitch_anchor}
              </p>
            </div>
          ))}
        </div>
      </div>

      {/* Player Commercial Playbooks */}
      <div className="obsidian-card p-4 flex flex-col gap-3">
        <h4 className="text-xs font-semibold uppercase tracking-wider text-slate-200">
          Individual Player Commercial Archetypes
        </h4>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
          {playbook.player_playbooks.map((p, i) => (
            <div key={i} className="rounded-lg bg-[#090D16] p-3.5 border border-white/10 flex flex-col gap-2">
              <div className="flex items-start justify-between gap-2">
                <div>
                  <h5 className="text-sm font-semibold text-slate-100">{p.player_name}</h5>
                  <span className="text-[11px] text-emeraldPitch">{p.brand_archetype}</span>
                </div>
                <RiskBadge risk={p.timing_sentiment_risk} />
              </div>
              <p className="text-xs text-slate-300">{p.on_pitch_viral_hook}</p>
              <div className="flex flex-wrap gap-1">
                {p.partnership_verticals.map((v) => (
                  <span key={v} className="px-2 py-0.5 rounded bg-[#111827] text-[10px] text-slate-300 border border-white/5">
                    {v}
                  </span>
                ))}
              </div>
              <p className="text-[11px] text-slate-400">{p.risk_rationale}</p>
            </div>
          ))}
        </div>
      </div>

      {/* Manager Narrative Angles */}
      <div className="obsidian-card p-4 flex flex-col gap-2.5">
        <h4 className="text-xs font-semibold uppercase tracking-wider text-slate-200">
          Manager Thought Leadership &amp; Press Narrative
        </h4>
        {playbook.manager_angles.map((m, i) => (
          <div key={i} className="rounded-lg bg-[#090D16] p-3.5 border border-white/10 flex flex-col gap-1.5">
            <div className="flex items-center justify-between">
              <span className="text-sm font-semibold text-slate-100">
                {m.manager_name} — {m.thought_leadership_theme}
              </span>
              <RiskBadge risk={m.timing_sentiment_risk} />
            </div>
            <p className="text-xs text-slate-300">{m.press_narrative_action}</p>
            <span className="text-[11px] text-slate-400">Channel: {m.media_channel}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
