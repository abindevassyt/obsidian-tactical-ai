"use client";

import React, { useState } from "react";
import { sendLiveTick } from "@/lib/api";
import { Radio, AlertCircle } from "lucide-react";

interface LiveAlert {
  minute: number;
  trigger_window: string;
  severity: "LOW" | "MEDIUM" | "HIGH";
  bench_alert: string;
  media_alert: string;
  rolling_5min_xt_diff: number;
}

export function LiveCopilotDrawer({ matchId }: { matchId: string }) {
  const [alerts, setAlerts] = useState<LiveAlert[]>([]);
  const [rollingXt, setRollingXt] = useState<number>(0);

  async function triggerWindow(minute: number, homeXt: number, awayXt: number, zone?: string) {
    const res = await sendLiveTick({
      match_id: matchId,
      minute,
      home_xt_delta: homeXt,
      away_xt_delta: awayXt,
      half_space_overload_zone: zone,
    });
    setRollingXt(res.rolling_5min_xt_diff);
    if (res.alert) {
      setAlerts((prev) => [res.alert, ...prev]);
    }
  }

  return (
    <div className="obsidian-card p-3.5 border-cyanTactical/30 bg-[#111827]/95 backdrop-blur-md flex flex-col gap-3">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-2">
          <span className="w-2.5 h-2.5 rounded-full bg-emeraldPitch animate-ping" />
          <span className="text-xs font-semibold uppercase tracking-wider text-slate-100 flex items-center gap-1.5">
            <Radio className="w-4 h-4 text-cyanTactical" /> Live Matchday Second-Screen Copilot
          </span>
          <span className="text-xs font-mono tabular-nums text-cyanTactical ml-2">
            5m Rolling xT: {rollingXt >= 0 ? `+${rollingXt.toFixed(3)}` : rollingXt.toFixed(3)}
          </span>
        </div>
        <div className="flex gap-1.5">
          <button
            onClick={() => triggerWindow(30, 0.14, 0.04)}
            className="px-2.5 py-1 rounded bg-[#090D16] border border-white/10 text-[11px] font-mono text-slate-200 hover:border-emeraldPitch/50"
          >
            Sim 30&apos; Tick
          </button>
          <button
            onClick={() => triggerWindow(45, 0.03, 0.21, "left half-space")}
            className="px-2.5 py-1 rounded bg-[#090D16] border border-white/10 text-[11px] font-mono text-amberWarn hover:border-amberWarn/50"
          >
            Sim 45&apos; Halftime
          </button>
          <button
            onClick={() => triggerWindow(65, 0.22, 0.05, "right half-space")}
            className="px-2.5 py-1 rounded bg-[#090D16] border border-white/10 text-[11px] font-mono text-emeraldPitch hover:border-emeraldPitch/50"
          >
            Sim 65&apos; Sub Window
          </button>
        </div>
      </div>

      {alerts.length > 0 && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-2">
          {alerts.slice(0, 4).map((a, i) => (
            <div key={i} className="rounded-lg bg-[#090D16] p-2.5 border border-white/10 text-xs flex flex-col gap-1">
              <div className="flex items-center justify-between">
                <span className="font-semibold text-cyanTactical flex items-center gap-1">
                  <AlertCircle className="w-3.5 h-3.5" /> {a.trigger_window}
                </span>
                <span
                  className={`px-1.5 py-0.5 rounded font-mono text-[10px] font-bold ${
                    a.severity === "HIGH"
                      ? "bg-crimsonRisk/20 text-crimsonRisk"
                      : a.severity === "MEDIUM"
                      ? "bg-amberWarn/20 text-amberWarn"
                      : "bg-emeraldPitch/20 text-emeraldPitch"
                  }`}
                >
                  {a.severity}
                </span>
              </div>
              <p className="text-slate-200">{a.bench_alert}</p>
              <p className="text-[11px] text-slate-400">Media: {a.media_alert}</p>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
