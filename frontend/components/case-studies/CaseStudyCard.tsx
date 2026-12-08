"use client";

import type { CaseStudy } from "@/lib/data/case-studies";
import { truncateText } from "@/lib/data/case-studies";

interface CaseStudyCardProps {
  caseStudy: CaseStudy;
}

export function CaseStudyCard({ caseStudy }: CaseStudyCardProps) {
  const { client, sector, problem, solution, outcome, publicationUrl } =
    caseStudy;

  const truncatedProblem = truncateText(problem);
  const truncatedSolution = truncateText(solution);

  return (
    <article
      className="rounded-[8px] border p-5 sm:p-6 flex flex-col gap-4 transition-all duration-300 hover:-translate-y-1 hover:shadow-[var(--shadow-hover)]"
      style={{
        backgroundColor: "var(--color-surface-1)",
        borderColor: "var(--color-border)",
      }}
    >
      {/* Header: client name + sector badge */}
      <div className="flex flex-wrap items-start justify-between gap-2">
        <h3
          className="text-lg font-semibold"
          style={{ color: "var(--color-text-primary)" }}
        >
          {client}
        </h3>
        <span
          className="inline-flex items-center rounded-[8px] px-2.5 py-0.5 text-[11px] font-medium uppercase tracking-[0.12em] whitespace-nowrap"
          style={{
            background: "rgba(0,200,255,0.1)",
            border: "1px solid rgba(0,200,255,0.3)",
            color: "var(--color-cyan)",
            fontFamily: "var(--font-jetbrains-mono)",
          }}
        >
          {sector}
        </span>
      </div>

      {/* Problem statement */}
      <div>
        <p
          className="text-xs font-medium uppercase tracking-[0.12em] mb-1"
          style={{ color: "var(--color-text-muted)" }}
        >
          Challenge
        </p>
        <p
          className="text-sm leading-relaxed"
          style={{ color: "var(--color-text-secondary)" }}
        >
          {truncatedProblem}
        </p>
      </div>

      {/* Solution delivered */}
      <div>
        <p
          className="text-xs font-medium uppercase tracking-[0.12em] mb-1"
          style={{ color: "var(--color-text-muted)" }}
        >
          Solution
        </p>
        <p
          className="text-sm leading-relaxed"
          style={{ color: "var(--color-text-secondary)" }}
        >
          {truncatedSolution}
        </p>
      </div>

      {/* Quantified outcome */}
      <div
        className="rounded-[8px] px-4 py-3 mt-auto"
        style={{
          backgroundColor: "rgba(0,200,255,0.06)",
          border: "1px solid rgba(0,200,255,0.15)",
        }}
      >
        <p
          className="text-xs font-medium uppercase tracking-[0.12em] mb-1"
          style={{ color: "var(--color-text-muted)" }}
        >
          Outcome
        </p>
        <p
          className="text-sm font-semibold"
          style={{ color: "var(--color-cyan)" }}
        >
          {outcome}
        </p>
      </div>

      {/* Publication link (if available) */}
      {publicationUrl && (
        <a
          href={publicationUrl}
          target="_blank"
          rel="noopener noreferrer"
          aria-label={`Read publication for ${client} (opens in new tab)`}
          className="inline-flex items-center gap-1.5 text-sm font-medium transition-opacity hover:opacity-80"
          style={{ color: "var(--color-cyan)" }}
        >
          <svg
            className="h-4 w-4"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
            strokeWidth={2}
            aria-hidden="true"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"
            />
          </svg>
          View Publication
        </a>
      )}
    </article>
  );
}
