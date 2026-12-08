"use client";

import { motion, useReducedMotion } from "framer-motion";
import Link from "next/link";
import { ArrowRight, ExternalLink } from "lucide-react";
import { publications } from "@/lib/data/research";

interface ResearchSectionProps {
  limit?: number;
  compact?: boolean;
}

export function ResearchSection({ limit, compact = false }: ResearchSectionProps) {
  const prefersReducedMotion = useReducedMotion();
  const visiblePublications = limit ? publications.slice(0, limit) : publications;

  const containerVariants = {
    hidden: { opacity: 0 },
    visible: {
      opacity: 1,
      transition: {
        staggerChildren: prefersReducedMotion ? 0 : 0.12,
      },
    },
  };

  const itemVariants = {
    hidden: prefersReducedMotion ? { opacity: 1, y: 0 } : { opacity: 0, y: 22 },
    visible: {
      opacity: 1,
      y: 0,
      transition: prefersReducedMotion
        ? { duration: 0 }
        : { duration: 0.55, ease: [0.25, 0.46, 0.45, 0.94] as const },
    },
  };

  return (
    <section
      id="research"
      aria-label="Research and publications"
      className="relative px-4 sm:px-6 lg:px-8"
      style={{ background: "linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 100%)" }}
    >
      <div className="mx-auto max-w-7xl">
        <motion.div
          variants={containerVariants}
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-80px" }}
          className="max-w-3xl"
        >
          <motion.h2
            variants={itemVariants}
            className="mb-4 text-[11px] font-medium uppercase tracking-[0.18em]"
            style={{ color: "var(--color-red)" }}
          >
            Research &amp; Publications
          </motion.h2>
          <motion.h3
            variants={itemVariants}
            className="text-[clamp(28px,3.2vw,40px)] font-medium leading-tight"
            style={{ color: "var(--color-text-primary)" }}
          >
            Research that turns difficult signals into useful decisions
          </motion.h3>
          {!compact && (
            <motion.p
              variants={itemVariants}
              className="mt-5 max-w-2xl text-base leading-[1.75]"
              style={{ color: "var(--color-text-secondary)" }}
            >
              Selected peer-reviewed work from Guru Technology&apos;s research community, spanning multimodal AI, signal processing, climate intelligence, and bioinformatics.
            </motion.p>
          )}
        </motion.div>

        <motion.div
          variants={containerVariants}
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-80px" }}
          className={`mt-10 grid gap-5 ${visiblePublications.length > 2 ? "md:grid-cols-2 xl:grid-cols-3" : "lg:grid-cols-2"}`}
        >
          {visiblePublications.map((publication) => (
            <motion.article
              key={publication.title}
              variants={itemVariants}
              className="group flex flex-col rounded-[8px] border p-6 transition-all duration-300 hover:-translate-y-1 hover:shadow-[var(--shadow-hover)] sm:p-7"
              style={{
                background: "linear-gradient(180deg, rgba(255,255,255,0.96), rgba(241,246,252,0.92))",
                borderColor: "var(--color-border)",
                boxShadow: "0 18px 50px rgba(11, 46, 79, 0.08)",
              }}
            >
              <div className="mb-5 flex items-center gap-3">
                <span
                  className="inline-flex items-center rounded-[8px] px-2.5 py-1 text-[10px] font-semibold uppercase tracking-[0.12em]"
                  style={{
                    backgroundColor: "rgba(183, 29, 55, 0.08)",
                    color: "var(--color-red)",
                  }}
                >
                  {publication.year}
                </span>
                <span
                  className="text-[11px] uppercase tracking-[0.14em]"
                  style={{ color: "var(--color-text-muted)" }}
                >
                  {publication.venue}
                </span>
              </div>

              <p className="mb-3 text-[10px] font-semibold uppercase tracking-[0.14em]" style={{ color: "var(--color-blue)" }}>
                {publication.focus}
              </p>
              <h3
                className="text-[20px] font-semibold leading-snug"
                style={{ color: "var(--color-text-primary)" }}
              >
                {publication.title}
              </h3>

              <p
                className="mt-4 text-[16px] leading-relaxed"
                style={{ color: "var(--color-text-secondary)" }}
              >
                {publication.summary}
              </p>

              <a
                href={publication.doi}
                target="_blank"
                rel="noreferrer"
                className="mt-6 inline-flex items-center gap-2 self-start rounded-[8px] px-4 py-2 text-sm font-semibold transition-all duration-200"
                style={{
                  backgroundColor: "var(--color-blue)",
                  color: "#ffffff",
                }}
              >
                Read paper
                <ExternalLink size={14} aria-hidden="true" />
              </a>
            </motion.article>
          ))}
        </motion.div>
        {limit && (
          <Link
            href="/research"
            className="mt-8 inline-flex items-center gap-2 text-sm font-semibold"
            style={{ color: "var(--color-blue)" }}
          >
            View all research
            <ArrowRight size={15} aria-hidden="true" />
          </Link>
        )}
      </div>
    </section>
  );
}
