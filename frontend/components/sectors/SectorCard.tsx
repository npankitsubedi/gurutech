"use client";

import { useState } from "react";
import type { Sector } from "@/lib/data/sectors";

interface SectorCardProps {
  sector: Sector;
}

export function SectorCard({ sector }: SectorCardProps) {
  const [expanded, setExpanded] = useState(false);
  const contentId = `sector-content-${sector.id}`;

  const isActive = sector.status === "Active";
  const hasProjects = sector.projects.length > 0;

  return (
    <div
      className="rounded-[8px] border overflow-hidden transition-all duration-300 hover:-translate-y-1 hover:shadow-[var(--shadow-hover)]"
      style={{
        backgroundColor: "var(--color-surface-1)",
        borderColor: "var(--color-border)",
      }}
    >
      <button
        type="button"
        aria-expanded={expanded}
        aria-controls={contentId}
        onClick={() => setExpanded(!expanded)}
        className="w-full text-left p-5 sm:p-6 cursor-pointer focus:outline-none focus-visible:outline-2 focus-visible:outline-[var(--color-cyan)] focus-visible:outline-offset-2"
      >
        {/* Status Badge */}
        <div className="flex items-center justify-between mb-3">
          <span
            className="inline-flex items-center gap-1.5 rounded-[8px] px-2.5 py-0.5 text-[11px] font-medium uppercase tracking-[0.12em]"
            style={{
              background: isActive
                ? "rgba(0,229,122,0.1)"
                : "rgba(255,184,0,0.1)",
              border: `1px solid ${isActive ? "rgba(0,229,122,0.3)" : "rgba(255,184,0,0.3)"}`,
              color: isActive ? "var(--color-green)" : "var(--color-amber)",
              fontFamily: "var(--font-jetbrains-mono)",
            }}
          >
            <span
              className="inline-block h-1.5 w-1.5 rounded-full"
              style={{
                backgroundColor: isActive
                  ? "var(--color-green)"
                  : "var(--color-amber)",
              }}
              aria-hidden="true"
            />
            {sector.status}
          </span>

          {/* Expand/collapse chevron */}
          <svg
            className="h-4 w-4 transition-transform duration-200"
            style={{
              color: "var(--color-text-muted)",
              transform: expanded ? "rotate(180deg)" : "rotate(0deg)",
            }}
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
            strokeWidth={2}
            aria-hidden="true"
          >
            <path strokeLinecap="round" strokeLinejoin="round" d="M19 9l-7 7-7-7" />
          </svg>
        </div>

        {/* Sector name */}
        <h3
          className="text-lg font-semibold mb-2"
          style={{ color: "var(--color-text-primary)" }}
        >
          {sector.name}
        </h3>

        {/* Description */}
        <p
          className="text-sm leading-relaxed"
          style={{ color: "var(--color-text-secondary)" }}
        >
          {sector.description}
        </p>

        {/* Project reference in collapsed state */}
        {hasProjects && (
          <p
            className="text-xs mt-3"
            style={{ color: "var(--color-text-muted)" }}
          >
            <span style={{ color: "var(--color-cyan)" }}>-</span>{" "}
            {sector.projects[0].name}
          </p>
        )}
        {!hasProjects && (
          <p
            className="text-xs mt-3 italic"
            style={{ color: "var(--color-text-muted)" }}
          >
            Research & exploration phase
          </p>
        )}
      </button>

      {/* Expandable content */}
      <div
        id={contentId}
        role="region"
        aria-label={`${sector.name} projects`}
        className="overflow-hidden"
        style={{
          maxHeight: expanded ? "500px" : "0px",
          opacity: expanded ? 1 : 0,
          transition: "max-height 300ms ease, opacity 200ms ease",
        }}
      >
        <div
          className="px-5 sm:px-6 pb-5 sm:pb-6 border-t"
          style={{ borderColor: "var(--color-border)" }}
        >
          {hasProjects ? (
            <ul className="mt-4 space-y-2">
              {sector.projects.map((project) => (
                <li
                  key={project.name}
                  className="flex items-baseline justify-between gap-2 text-sm"
                >
                  <span style={{ color: "var(--color-text-primary)" }}>
                    {project.name}
                  </span>
                  <span
                    className="text-xs whitespace-nowrap"
                    style={{ color: "var(--color-text-muted)" }}
                  >
                    {project.year}
                  </span>
                </li>
              ))}
            </ul>
          ) : (
            <p
              className="mt-4 text-sm italic"
              style={{ color: "var(--color-text-muted)" }}
            >
              No completed projects yet — actively exploring opportunities in this sector.
            </p>
          )}
        </div>
      </div>
    </div>
  );
}
