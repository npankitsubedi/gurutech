"use client";

import { motion, useReducedMotion } from "framer-motion";
import {
  credibilityMetrics,
  getYearsOfExperience,
} from "@/lib/data/about";

const headline = "Guru Technology — Intelligent AI Solutions for Every Sector";
const subheadline =
  "We deliver end-to-end AI consulting, custom development, computer vision, and training solutions that empower organizations across government, agriculture, healthcare, and education to achieve measurable outcomes.";

interface CredibilityIndicator {
  value: string;
  label: string;
}

function getCredibilityIndicators(): CredibilityIndicator[] {
  const years = getYearsOfExperience();
  const sectors = credibilityMetrics.find((m) => m.label === "Sectors of Expertise");
  const deployments = credibilityMetrics.find((m) => m.label === "AI Systems Deployed");

  return [
    { value: `${sectors?.value ?? 6}+`, label: "Sectors Served" },
    { value: `${years}+`, label: "Years of Experience" },
    { value: `${deployments?.value ?? 9}`, label: "AI Deployments" },
  ];
}

export function HeroSection() {
  const prefersReducedMotion = useReducedMotion();

  const indicators = getCredibilityIndicators();

  const containerVariants = {
    hidden: { opacity: 0 },
    visible: {
      opacity: 1,
      transition: {
        staggerChildren: prefersReducedMotion ? 0 : 0.15,
        delayChildren: prefersReducedMotion ? 0 : 0.1,
      },
    },
  };

  const itemVariants = {
    hidden: prefersReducedMotion
      ? { opacity: 1, y: 0 }
      : { opacity: 0, y: 24 },
    visible: {
      opacity: 1,
      y: 0,
      transition: prefersReducedMotion
        ? { duration: 0 }
        : { duration: 0.6, ease: [0.25, 0.46, 0.45, 0.94] as const },
    },
  };

  const statVariants = {
    hidden: prefersReducedMotion
      ? { opacity: 1, scale: 1 }
      : { opacity: 0, scale: 0.9 },
    visible: {
      opacity: 1,
      scale: 1,
      transition: prefersReducedMotion
        ? { duration: 0 }
        : { duration: 0.5, ease: [0.25, 0.46, 0.45, 0.94] as const },
    },
  };

  return (
    <section
      id="hero"
      aria-label="Hero — Value Proposition"
      className="relative min-h-screen pt-[68px] lg:pt-[68px] flex items-center"
      style={{ background: "var(--color-bg-deep)" }}
    >
      {/* Ambient glow background */}
      <div
        className="absolute inset-0 pointer-events-none"
        style={{ background: "var(--gradient-hero-glow)" }}
        aria-hidden="true"
      />

      <div className="relative z-10 mx-auto max-w-[1536px] w-full px-4 sm:px-6 lg:px-8 py-12 lg:py-0">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 lg:gap-16 items-center">
          {/* Left column: Text content and CTAs */}
          <motion.div
            variants={containerVariants}
            initial="hidden"
            animate="visible"
            className="flex flex-col gap-6"
          >
            <motion.h1
              variants={itemVariants}
              className="text-[clamp(28px,5vw,56px)] font-bold leading-tight"
              style={{ color: "var(--color-text-primary)" }}
            >
              {headline}
            </motion.h1>

            <motion.p
              variants={itemVariants}
              className="text-[var(--font-body-lg)] leading-relaxed max-w-[560px]"
              style={{ color: "var(--color-text-secondary)" }}
            >
              {subheadline}
            </motion.p>

            {/* CTAs */}
            <motion.div
              variants={itemVariants}
              className="flex flex-wrap gap-4 mt-2"
            >
              <a
                href="#services"
                className="inline-flex items-center justify-center px-6 py-3 rounded-lg font-semibold text-sm transition-all"
                style={{
                  backgroundColor: "var(--color-cyan)",
                  color: "var(--color-bg-deep)",
                  minHeight: "44px",
                  minWidth: "44px",
                }}
              >
                Explore Our Services
              </a>
              <a
                href="#case-studies"
                className="inline-flex items-center justify-center px-6 py-3 rounded-lg font-semibold text-sm transition-all border"
                style={{
                  borderColor: "var(--color-cyan)",
                  color: "var(--color-cyan)",
                  backgroundColor: "transparent",
                  minHeight: "44px",
                  minWidth: "44px",
                }}
              >
                View Our Results
              </a>
            </motion.div>
          </motion.div>

          {/* Right column: Credibility indicators */}
          <motion.div
            variants={containerVariants}
            initial="hidden"
            animate="visible"
            className="flex flex-col items-center lg:items-end gap-8"
          >
            <div className="grid grid-cols-3 gap-4 sm:gap-6 w-full max-w-md lg:max-w-none">
              {indicators.map((indicator) => (
                <motion.div
                  key={indicator.label}
                  variants={statVariants}
                  className="flex flex-col items-center text-center p-4 sm:p-6 rounded-xl"
                  style={{
                    backgroundColor: "rgba(13, 21, 37, 0.7)",
                    border: "1px solid var(--color-border)",
                  }}
                >
                  <span
                    className="text-2xl sm:text-3xl lg:text-4xl font-bold"
                    style={{ color: "var(--color-cyan)" }}
                  >
                    {indicator.value}
                  </span>
                  <span
                    className="text-xs sm:text-sm mt-1"
                    style={{ color: "var(--color-text-secondary)" }}
                  >
                    {indicator.label}
                  </span>
                </motion.div>
              ))}
            </div>
          </motion.div>
        </div>
      </div>
    </section>
  );
}
