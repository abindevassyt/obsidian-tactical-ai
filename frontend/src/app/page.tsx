"use client";

import React, { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Play, Upload, Shield, Users, Megaphone, Radio } from "lucide-react";
import { AuditResponse } from "@/types/intelligence";
import { runAudit, uploadMatchFile } from "@/lib/api";
import { PitchVisualizer } from "@/components/PitchVisualizer";
import { TacticalTab } from "@/components/TacticalTab";
import { RecruitmentTab } from "@/components/RecruitmentTab";
import { BrandingTab } from "@/components/BrandingTab";
import { LiveCopilotDrawer } from "@/components/LiveCopilotDrawer";

type TabId = "tactical" | "recruitment" | "branding";

export default function CommandCenterPage() {
  const [matchRef, setMatchRef] = useState("PL-2026-NBFC-ALB-014");
  const [focusTeam, setFocusTeam] = useState("Northbridge FC");
  const [budgetMillions, setBudgetMillions] = useState(85);
  const [uploadedBundle, setUploadedBundle] = useState<unknown>(null);
  const [fileName, setFileName] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [audit, setAudit] = useState<AuditResponse | null>(null);
  const [activeTab, setActiveTab] = useState<TabId>("tactical");
  const [liveMode, setLiveMode] = useState(false);

  async function handleFileChange(e: React.ChangeEvent<HTMLInputElement>) {
    const file = e.target.files?.[0];
    if (!file) return;
    try {
      setFileName(file.name);
      const bundle = await uploadMatchFile(file, "");
      setUploadedBundle(bundle);
    } catch (err) {
      setError(err instanceof Error ? err.message : "File ingestion failed");
    }
  }

  async function handleRunAudit() {
    setLoading(true);
    setError(null);
    try {
      const res = await runAudit({
        match_ref: matchRef,
        focus_team: focusTeam,
        transfer_budget_eur: budgetMillions * 1_000_000,
        bundle: uploadedBundle ?? undefined,
      });
      setAudit(res);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to run audit");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen flex flex-col">
      {/* Fixed Top Command Bar */}
      <header className="sticky top-0 z-30 border-b border-white/10 bg-[#090D16]/90 backdrop-blur-md">
        <div className="max-w-[1440px] mx-auto px-4 py-3 flex flex-wrap items-center justify-between gap-3">
          <div className="flex items-center gap-3">
            <img
              src="obsidian-logo.jpg"
              alt="Obsidian Logo"
              className="w-9 h-9 rounded-lg object-cover border border-emeraldPitch/40 shadow-sm"
            />
            <div>
              <h1 className="text-sm font-bold tracking-wider text-slate-50">
                OBSIDIAN
              </h1>
              <p className="text-[11px] text-emeraldPitch font-medium">
                Tactical Strength Assured
              </p>
            </div>
          </div>

          <div className="flex flex-wrap items-center gap-2">
            <input
              type="text"
              value={matchRef}
              onChange={(e) => setMatchRef(e.target.value)}
              placeholder="Match URL or Ref ID"
              className="px-3 py-1.5 rounded-lg bg-[#111827] border border-white/10 text-xs text-slate-100 w-44 focus:outline-none focus:border-cyanTactical"
            />
            <input
              type="text"
              value={focusTeam}
              onChange={(e) => setFocusTeam(e.target.value)}
              placeholder="Focus Club"
              className="px-3 py-1.5 rounded-lg bg-[#111827] border border-white/10 text-xs text-slate-100 w-36 focus:outline-none focus:border-cyanTactical"
            />
            <div className="flex items-center gap-1 px-2.5 py-1.5 rounded-lg bg-[#111827] border border-white/10 text-xs">
              <span className="text-slate-400">Budget €</span>
              <input
                type="number"
                value={budgetMillions}
                onChange={(e) => setBudgetMillions(Number(e.target.value))}
                className="w-12 bg-transparent text-slate-100 font-mono tabular-nums focus:outline-none"
              />
              <span className="text-slate-400">M</span>
            </div>

            <label className="px-3 py-1.5 rounded-lg bg-[#111827] border border-white/10 text-xs text-slate-300 hover:border-cyanTactical/50 cursor-pointer inline-flex items-center gap-1.5">
              <Upload className="w-3.5 h-3.5 text-cyanTactical" />
              <span>{fileName ?? "CSV/JSON"}</span>
              <input type="file" accept=".csv,.json" onChange={handleFileChange} className="hidden" />
            </label>

            <button
              onClick={() => setLiveMode((v) => !v)}
              className={`px-3 py-1.5 rounded-lg text-xs font-medium border inline-flex items-center gap-1.5 transition ${
                liveMode
                  ? "bg-cyanTactical/20 border-cyanTactical text-cyanTactical"
                  : "bg-[#111827] border-white/10 text-slate-300 hover:border-cyanTactical/40"
              }`}
            >
              <Radio className="w-3.5 h-3.5" />
              Live Matchday
            </button>

            <button
              onClick={handleRunAudit}
              disabled={loading}
              className="px-4 py-1.5 rounded-lg bg-emeraldPitch text-[#090D16] text-xs font-bold hover:bg-emerald-400 disabled:opacity-50 inline-flex items-center gap-1.5 transition"
            >
              <Play className="w-3.5 h-3.5 fill-current" />
              {loading ? "Running LangGraph..." : "Run Club Audit"}
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-[1440px] w-full mx-auto px-4 py-5 flex-1 flex flex-col gap-4">
        {liveMode && <LiveCopilotDrawer matchId={matchRef || "PL-2026-NBFC-ALB-014"} />}

        {error && (
          <div className="p-3 rounded-lg bg-crimsonRisk/15 border border-crimsonRisk/40 text-xs text-crimsonRisk">
            {error}
          </div>
        )}

        {!audit && !loading && (
          <div className="obsidian-card p-10 text-center flex flex-col items-center gap-3 my-auto">
            <h2 className="text-lg font-semibold text-slate-100">
              Ready to Execute Multi-Agent Club Audit
            </h2>
            <p className="text-xs text-slate-400 max-w-lg">
              Click <strong className="text-emeraldPitch">Run Club Audit</strong> to execute the
              sequential-to-parallel LangGraph pipeline (<code className="text-cyanTactical">tactical_analyst</code> →{" "}
              <code className="text-cyanTactical">squad_advisor</code> +{" "}
              <code className="text-cyanTactical">brand_strategist</code>) on{" "}
              <code className="text-slate-200">sample_match_bundle.json</code> or upload your own CSV/JSON match log.
            </p>
          </div>
        )}

        {loading && (
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
            <div className="lg:col-span-5 obsidian-card h-80 animate-pulse" />
            <div className="lg:col-span-7 obsidian-card h-80 animate-pulse" />
          </div>
        )}

        {audit && !loading && (
          <>
            {/* Node Progress Pills */}
            <div className="flex flex-wrap items-center gap-2 text-[11px] font-mono">
              {audit.progress
                .filter((p) => p.status === "done")
                .map((p, idx) => (
                  <span
                    key={idx}
                    className="px-2.5 py-1 rounded-full bg-emeraldPitch/10 border border-emeraldPitch/30 text-emeraldPitch"
                  >
                    ✓ {p.node}
                  </span>
                ))}
            </div>

            {/* 12-Column Command Center Workspace */}
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-4 items-start">
              <div className="lg:col-span-5">
                <PitchVisualizer analysis={audit.match_analysis} />
              </div>

              <div className="lg:col-span-7 flex flex-col gap-4">
                {/* 3 Analytical Tabs */}
                <div className="flex gap-2 border-b border-white/10 pb-2">
                  {(
                    [
                      ["tactical", "Match & Tactical Breakdown", Shield],
                      ["recruitment", "Tactics, Lineup & Transfers", Users],
                      ["branding", "Marketing & Branding", Megaphone],
                    ] as const
                  ).map(([id, label, Icon]) => (
                    <button
                      key={id}
                      onClick={() => setActiveTab(id)}
                      className={`px-3.5 py-2 rounded-lg text-xs font-medium inline-flex items-center gap-2 transition ${
                        activeTab === id
                          ? "bg-cyanTactical/15 text-cyanTactical border border-cyanTactical/40"
                          : "text-slate-400 hover:text-slate-200 hover:bg-white/5"
                      }`}
                    >
                      <Icon className="w-3.5 h-3.5" />
                      {label}
                    </button>
                  ))}
                </div>

                <AnimatePresence mode="wait">
                  <motion.div
                    key={activeTab}
                    initial={{ opacity: 0, y: 6 }}
                    animate={{ opacity: 1, y: 0 }}
                    exit={{ opacity: 0, y: -6 }}
                    transition={{ duration: 0.18 }}
                  >
                    {activeTab === "tactical" && <TacticalTab analysis={audit.match_analysis} />}
                    {activeTab === "recruitment" && <RecruitmentTab advice={audit.squad_advice} />}
                    {activeTab === "branding" && (
                      <BrandingTab playbook={audit.brand_playbook} auditId={audit.audit_id} />
                    )}
                  </motion.div>
                </AnimatePresence>
              </div>
            </div>
          </>
        )}
      </main>
    </div>
  );
}
