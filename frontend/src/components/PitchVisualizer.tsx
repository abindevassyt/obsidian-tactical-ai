"use client";

import React, { useEffect, useState } from "react";
import { MatchAnalysis } from "@/types/intelligence";
import { runVisionAnalysis } from "@/lib/api";

type PitchMode = "formation" | "avg_positions" | "xg_shots" | "cv_replay";

interface VisionFramePoint {
  frame_idx: number;
  entity_type: string;
  track_id: number;
  x_m: number;
  y_m: number;
}

interface VisionData {
  avg_vertical_compactness_m: number;
  defensive_line_height_m: number;
  homography_reprojection_error_m: number;
  detected_pressing_traps: string[];
  replay_frames: VisionFramePoint[];
}

interface PitchVisualizerProps {
  analysis: MatchAnalysis;
}

export function PitchVisualizer({ analysis }: PitchVisualizerProps) {
  const [mode, setMode] = useState<PitchMode>("avg_positions");
  const [hovered, setHovered] = useState<string | null>(null);
  const [vision, setVision] = useState<VisionData | null>(null);
  const [frameIdx, setFrameIdx] = useState(0);

  useEffect(() => {
    if (mode !== "cv_replay") return;
    if (!vision) {
      runVisionAnalysis().then(setVision).catch(() => {});
    }
    const timer = setInterval(() => {
      setFrameIdx((f) => (f + 1) % 12);
    }, 450);
    return () => clearInterval(timer);
  }, [mode, vision]);

  const homePlayers = analysis.avg_positions.filter((p) => p.team_side === "home");
  const posMap = new Map(homePlayers.map((p) => [p.player_name, p]));

  // Nominal 4-3-3 starting formation coordinates on 105x68m
  const formationCoords: Record<string, { x: number; y: number }> = {
    GK: { x: 8, y: 34 },
    RB: { x: 30, y: 56 },
    RCB: { x: 26, y: 42 },
    LCB: { x: 26, y: 26 },
    LB: { x: 30, y: 12 },
    DM: { x: 44, y: 34 },
    RCM: { x: 56, y: 46 },
    LCM: { x: 56, y: 22 },
    RW: { x: 76, y: 54 },
    ST: { x: 82, y: 34 },
    LW: { x: 76, y: 14 },
  };

  return (
    <div className="obsidian-card p-4 flex flex-col gap-3">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div>
          <h3 className="text-sm font-semibold tracking-wide text-slate-100 uppercase">
            2D Tactical Pitch Engine (105m × 68m)
          </h3>
          <p className="text-xs text-slate-400">
            {analysis.focus_team} vs {analysis.opponent_team} · {hovered ?? "Hover node or shot for telemetry"}
          </p>
        </div>
        <div className="flex gap-1 rounded-lg bg-[#090D16] p-1 border border-white/10">
          {(
            [
              ["formation", "Starting XI"],
              ["avg_positions", "Avg Positions"],
              ["xg_shots", "xG Shot Map"],
              ["cv_replay", "CV Replay (v2)"],
            ] as const
          ).map(([key, label]) => (
            <button
              key={key}
              onClick={() => setMode(key)}
              className={`px-2.5 py-1 text-xs rounded-md transition ${
                mode === key
                  ? "bg-emeraldPitch/20 text-emeraldPitch border border-emeraldPitch/40 font-medium"
                  : "text-slate-400 hover:text-slate-200"
              }`}
            >
              {label}
            </button>
          ))}
        </div>
      </div>

      <svg
        viewBox="0 0 105 68"
        className="w-full h-auto rounded-lg border border-white/10 bg-[#064E3B]/35"
      >
        {/* Half-space subtle bands */}
        <rect x="0" y="13.8" width="105" height="10.2" fill="#10B981" fillOpacity="0.04" />
        <rect x="0" y="44.0" width="105" height="10.2" fill="#10B981" fillOpacity="0.04" />

        {/* Pitch outer & markings */}
        <rect x="0.5" y="0.5" width="104" height="67" fill="none" stroke="rgba(248,250,252,0.28)" strokeWidth="0.35" />
        <line x1="52.5" y1="0.5" x2="52.5" y2="67.5" stroke="rgba(248,250,252,0.25)" strokeWidth="0.3" />
        <circle cx="52.5" cy="34" r="9.15" fill="none" stroke="rgba(248,250,252,0.25)" strokeWidth="0.3" />
        <circle cx="52.5" cy="34" r="0.45" fill="rgba(248,250,252,0.5)" />

        {/* Penalty boxes */}
        <rect x="0.5" y="13.84" width="16.5" height="40.32" fill="none" stroke="rgba(248,250,252,0.25)" strokeWidth="0.3" />
        <rect x="88" y="13.84" width="16.5" height="40.32" fill="none" stroke="rgba(248,250,252,0.25)" strokeWidth="0.3" />
        <rect x="0.5" y="24.84" width="5.5" height="18.32" fill="none" stroke="rgba(248,250,252,0.2)" strokeWidth="0.25" />
        <rect x="99" y="24.84" width="5.5" height="18.32" fill="none" stroke="rgba(248,250,252,0.2)" strokeWidth="0.25" />

        {/* Animated Pass Network in Avg Positions mode */}
        {mode === "avg_positions" &&
          analysis.pass_network.map((edge, idx) => {
            const from = posMap.get(edge.from_player);
            const to = posMap.get(edge.to_player);
            if (!from || !to) return null;
            return (
              <line
                key={idx}
                x1={from.x_m}
                y1={from.y_m}
                x2={to.x_m}
                y2={to.y_m}
                stroke="#38BDF8"
                strokeOpacity={Math.min(0.85, 0.25 + edge.progressive_count * 0.12)}
                strokeWidth={Math.min(1.1, 0.3 + edge.pass_count * 0.04)}
                className="animate-pass-flow"
              />
            );
          })}

        {/* Players (Formation or Avg Positions) */}
        {mode !== "xg_shots" &&
          mode !== "cv_replay" &&
          homePlayers.map((p) => {
            const c = mode === "formation" ? formationCoords[p.position] ?? { x: p.x_m, y: p.y_m } : { x: p.x_m, y: p.y_m };
            return (
              <g
                key={p.player_name}
                className="cursor-pointer transition-all duration-200"
                onMouseEnter={() =>
                  setHovered(`${p.player_name} (${p.position}) · (${c.x.toFixed(1)}m, ${c.y.toFixed(1)}m)`)
                }
                onMouseLeave={() => setHovered(null)}
              >
                <circle
                  cx={c.x}
                  cy={c.y}
                  r="2.35"
                  fill="#090D16"
                  stroke="#10B981"
                  strokeWidth="0.55"
                />
                <text
                  x={c.x}
                  y={c.y + 0.75}
                  textAnchor="middle"
                  fill="#F8FAFC"
                  fontSize="2.1"
                  fontFamily="JetBrains Mono, monospace"
                  fontWeight="700"
                >
                  {p.shirt_number}
                </text>
                <text
                  x={c.x}
                  y={c.y + 4.3}
                  textAnchor="middle"
                  fill="#CBD5E1"
                  fontSize="1.75"
                  fontFamily="Inter, sans-serif"
                >
                  {p.player_name.split(" ").slice(-1)[0]}
                </text>
              </g>
            );
          })}

        {/* xG Shot Map */}
        {mode === "xg_shots" &&
          analysis.shot_map.map((shot, i) => {
            const isGoal = shot.outcome.toLowerCase() === "goal";
            const fill = isGoal ? "#10B981" : shot.team_side === "home" ? "#38BDF8" : "#EF4444";
            const r = Math.max(1.3, Math.min(4.2, shot.xg * 8.5));
            return (
              <g
                key={i}
                className="cursor-pointer"
                onMouseEnter={() =>
                  setHovered(`${shot.minute}' ${shot.player_name} · ${shot.xg.toFixed(2)} xG (${shot.outcome}) [${shot.source_id}]`)
                }
                onMouseLeave={() => setHovered(null)}
              >
                <circle
                  cx={shot.x_m}
                  cy={shot.y_m}
                  r={r}
                  fill={fill}
                  fillOpacity={0.65}
                  stroke="#F8FAFC"
                  strokeWidth="0.35"
                />
              </g>
            );
          })}
        {/* v2 CV Homography Replay Mini-Map */}
        {mode === "cv_replay" &&
          vision &&
          vision.replay_frames
            .filter((pt) => pt.frame_idx === frameIdx)
            .map((pt, i) => (
              <circle
                key={i}
                cx={pt.x_m}
                cy={pt.y_m}
                r={pt.entity_type === "ball" ? 1.2 : 1.9}
                fill={
                  pt.entity_type === "ball"
                    ? "#F8FAFC"
                    : pt.entity_type === "home_player"
                    ? "#10B981"
                    : "#EF4444"
                }
                stroke="#090D16"
                strokeWidth="0.35"
              />
            ))}
      </svg>
      {mode === "cv_replay" && vision && (
        <div className="flex flex-wrap items-center justify-between text-[11px] font-mono text-slate-300 bg-[#090D16] px-3 py-2 rounded-lg border border-white/10">
          <span>Compactness: <strong className="text-emeraldPitch">{vision.avg_vertical_compactness_m}m</strong></span>
          <span>Def Line: <strong className="text-cyanTactical">{vision.defensive_line_height_m}m</strong></span>
          <span>Reproj Err: <strong>{vision.homography_reprojection_error_m}m</strong></span>
        </div>
      )}
    </div>
  );
}
