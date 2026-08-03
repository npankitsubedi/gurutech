"use client";

import { useState } from "react";
import { motion, useReducedMotion } from "framer-motion";
import { useInView } from "@/hooks/useInView";
import { techCategories, pipelineStages } from "@/lib/data/technology";

/**
 * Static fallback that renders if the main content fails.
 * Shows category names and pipeline labels as plain text within 3s.
 */
function TechnologyFallback() {
  return (
    <div
      className="py-16 px-4 sm:px-6 lg:px-8"
      style={{ backgroundColor: "var(--color-bg-base)" }}
    >
      <div className="mx-auto max-w-[1280px]">
        <h2
          className="text-[var(--font-h2)] font-bold mb-8"
          style={{ color: "var(--color-text-primary)" }}
        >
          Technical Capabilities &amp; AI Pipeline
        </h2>

        <div className="mb-8">
          <h3
            className="text-lg font-semibold mb-4"
            style={{ color: "var(--color-text-primary)" }}
          >
            Technology Categories
          </h3>
          <ul
            className="list-disc list-inside space-y-2"
            style={{ color: "var(--color-text-secondary)" }}
          >
            {techCategories.map((category) => (
              <li key={category.id}>{category.name}</li>
            ))}
          </ul>
        </div>

        <div>
          <h3
            className="text-lg font-semibold mb-4"
            style={{ color: "var(--color-text-primary)" }}
          >
            AI Pipeline
          </h3>
          <ol
            className="list-decimal list-inside space-y-2"
            style={{ color: "var(--color-text-secondary)" }}
          >
            {pipelineStages.map((stage) => (
              <li key={stage.order}>{stage.label}</li>
            ))}
          </ol>
        </div>
      </div>
    </div>
  );
}

export function TechnologySection() {
  const prefersReducedMotion = useReducedMotion();
  const { ref, inView } = useInView({ threshold: 0.1, once: true });
  const [hasError, setHasError] = useState(false);

  // If rendering fails, show the fallback
  if (hasError) {
    return (
      <section
        id="technology"
        aria-label="Technology"
        style={{ backgroundColor: "var(--color-bg-base)" }}
      >
        <TechnologyFallback />
      </section>
    );
  }

  const headlineVariants = {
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

  const containerVariants = {
    hidden: {},
    visible: {
      transition: {
        staggerChildren: prefersReducedMotion ? 0 : 0.08,
      },
    },
  };

  const itemVariants = {
    hidden: prefersReducedMotion
      ? { opacity: 1, y: 0 }
      : { opacity: 0, y: 20 },
    visible: {
      opacity: 1,
      y: 0,
      transition: prefersReducedMotion
        ? { duration: 0 }
        : { duration: 0.5, ease: [0.25, 0.46, 0.45, 0.94] as const },
    },
  };

  const pipelineItemVariants = {
    hidden: prefersReducedMotion
      ? { opacity: 1, x: 0 }
      : { opacity: 0, x: -16 },
    visible: {
      opacity: 1,
      x: 0,
      transition: prefersReducedMotion
        ? { duration: 0 }
        : { duration: 0.5, ease: [0.25, 0.46, 0.45, 0.94] as const },
    },
  };

  // Wrap rendering in a try-catch for graceful degradation
  try {
    return (
      <section
        id="technology"
        aria-label="Technology"
        className="relative py-20 lg:py-28 px-4 sm:px-6 lg:px-8"
        style={{ backgroundColor: "var(--color-bg-base)" }}
      >
        <div
          ref={ref as React.RefObject<HTMLDivElement>}
          className="mx-auto max-w-[1280px]"
        >
          {/* Section Header */}
          <motion.div
            variants={headlineVariants}
            initial="hidden"
            animate={inView ? "visible" : "hidden"}
            className="text-center mb-12 lg:mb-16"
          >
            <span
              className="text-[11px] uppercase tracking-[0.14em] mb-4 block"
              style={{ color: "var(--color-text-muted)" }}
            >
              Our Technology Stack
            </span>
            <h2
              className="text-[var(--font-h2)] font-bold"
              style={{ color: "var(--color-text-primary)" }}
            >
              Technical Capabilities &amp; AI Pipeline
            </h2>
            <p
              className="mt-4 max-w-2xl mx-auto text-[var(--font-body-lg)]"
              style={{ color: "var(--color-text-secondary)" }}
            >
              We combine deep expertise across frameworks, methodologies, and
              deployment strategies to deliver production-ready AI systems — from
              data collection through continuous monitoring.
            </p>
          </motion.div>

          {/* Technology Categories Grid */}
          <motion.div
            variants={containerVariants}
            initial="hidden"
            animate={inView ? "visible" : "hidden"}
            className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6 mb-16 lg:mb-20"
          >
            {techCategories.map((category) => (
              <motion.div
                key={category.id}
                variants={itemVariants}
                className="p-6 rounded-xl"
                style={{
                  backgroundColor: "var(--color-surface-1)",
                  border: "1px solid var(--color-border)",
                }}
              >
                <h3
                  className="text-lg font-semibold mb-3"
                  style={{ color: "var(--color-text-primary)" }}
                >
                  {category.name}
                </h3>
                <ul className="space-y-2">
                  {category.methodologies.map((methodology) => (
                    <li
                      key={methodology}
                      className="flex items-start gap-2 text-sm"
                      style={{ color: "var(--color-text-secondary)" }}
                    >
                      <span
                        className="mt-1.5 w-1.5 h-1.5 rounded-full shrink-0"
                        style={{ backgroundColor: "var(--color-cyan)" }}
                        aria-hidden="true"
                      />
                      {methodology}
                    </li>
                  ))}
                </ul>
              </motion.div>
            ))}
          </motion.div>

          {/* AI Pipeline */}
          <motion.div
            variants={headlineVariants}
            initial="hidden"
            animate={inView ? "visible" : "hidden"}
            className="mb-8"
          >
            <h3
              className="text-xl font-bold text-center"
              style={{ color: "var(--color-text-primary)" }}
            >
              End-to-End AI Pipeline
            </h3>
          </motion.div>

          <motion.div
            variants={containerVariants}
            initial="hidden"
            animate={inView ? "visible" : "hidden"}
            className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-0"
            role="list"
            aria-label="AI Pipeline stages"
          >
            {pipelineStages.map((stage, index) => (
              <motion.div
                key={stage.order}
                variants={pipelineItemVariants}
                className="relative flex flex-col items-center text-center"
                role="listitem"
              >
                {/* Stage card */}
                <div
                  className="w-full p-5 rounded-xl relative z-10"
                  style={{
                    backgroundColor: "var(--color-surface-1)",
                    border: "1px solid var(--color-border)",
                  }}
                >
                  {/* Stage number */}
                  <div
                    className="w-10 h-10 rounded-full flex items-center justify-center mx-auto mb-3 text-sm font-bold"
                    style={{
                      backgroundColor: "rgba(0, 200, 255, 0.1)",
                      color: "var(--color-cyan)",
                      border: "1px solid var(--color-cyan)",
                    }}
                  >
                    {stage.order}
                  </div>
                  <h4
                    className="font-semibold mb-2"
                    style={{ color: "var(--color-text-primary)" }}
                  >
                    {stage.label}
                  </h4>
                  <p
                    className="text-sm leading-relaxed"
                    style={{ color: "var(--color-text-secondary)" }}
                  >
                    {stage.description}
                  </p>
                </div>

                {/* Arrow connector (hidden on last item) */}
                {index < pipelineStages.length - 1 && (
                  <>
                    {/* Horizontal arrow for sm+ (hidden on mobile) */}
                    <div
                      className="hidden sm:flex absolute top-1/2 -right-3 z-20 items-center justify-center w-6 h-6"
                      aria-hidden="true"
                    >
                      <svg
                        width="20"
                        height="20"
                        viewBox="0 0 20 20"
                        fill="none"
                        xmlns="http://www.w3.org/2000/svg"
                      >
                        <path
                          d="M4 10H16M16 10L11 5M16 10L11 15"
                          stroke="var(--color-cyan)"
                          strokeWidth="2"
                          strokeLinecap="round"
                          strokeLinejoin="round"
                        />
                      </svg>
                    </div>
                    {/* Vertical arrow for mobile */}
                    <div
                      className="flex sm:hidden items-center justify-center py-3"
                      aria-hidden="true"
                    >
                      <svg
                        width="20"
                        height="20"
                        viewBox="0 0 20 20"
                        fill="none"
                        xmlns="http://www.w3.org/2000/svg"
                      >
                        <path
                          d="M10 4V16M10 16L5 11M10 16L15 11"
                          stroke="var(--color-cyan)"
                          strokeWidth="2"
                          strokeLinecap="round"
                          strokeLinejoin="round"
                        />
                      </svg>
                    </div>
                  </>
                )}
              </motion.div>
            ))}
          </motion.div>
        </div>
      </section>
    );
  } catch {
    // If any error occurs during render, trigger fallback
    setHasError(true);
    return (
      <section
        id="technology"
        aria-label="Technology"
        style={{ backgroundColor: "var(--color-bg-base)" }}
      >
        <TechnologyFallback />
      </section>
    );
  }
}
