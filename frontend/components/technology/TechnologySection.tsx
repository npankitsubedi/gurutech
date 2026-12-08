"use client";

import { motion, useReducedMotion } from "framer-motion";
import {
  Activity,
  ArrowDown,
  ArrowRight,
  BrainCircuit,
  Database,
  Rocket,
} from "lucide-react";
import { useInView } from "@/hooks/useInView";
import { techCategories, pipelineStages } from "@/lib/data/technology";

export function TechnologySection() {
  const prefersReducedMotion = useReducedMotion();
  const { ref, inView } = useInView({ threshold: 0.1, once: true });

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

  const pipelineIcons = [Database, BrainCircuit, Rocket, Activity];

  return (
    <section
      id="technology"
      aria-label="Technology"
      className="relative px-4 py-16 sm:px-6 lg:px-8 lg:py-20"
      style={{ background: "linear-gradient(180deg, #F8FAFC 0%, #FFFFFF 100%)" }}
    >
      <div
        ref={ref as React.RefObject<HTMLDivElement>}
        className="mx-auto max-w-[1200px]"
      >
        <motion.div
          variants={headlineVariants}
          initial="hidden"
          animate={inView ? "visible" : "hidden"}
          className="mx-auto mb-10 max-w-3xl text-center lg:mb-12"
        >
          <span
            className="text-[11px] font-semibold uppercase tracking-[0.16em] mb-4 block"
            style={{ color: "var(--color-red)" }}
          >
            Our Technology Stack
          </span>
          <h2
            className="text-[clamp(28px,3.2vw,40px)] font-medium leading-tight"
            style={{ color: "var(--color-text-primary)" }}
          >
            End-to-End AI Pipeline
          </h2>
          <p
            className="mt-4 max-w-2xl mx-auto text-[16px] leading-[1.75]"
            style={{ color: "var(--color-text-secondary)" }}
          >
            A disciplined path from raw data to monitored, production-ready systems—designed for reliability, transparency, and measurable outcomes.
          </p>
        </motion.div>

        <motion.div
          variants={containerVariants}
          initial="hidden"
          animate={inView ? "visible" : "hidden"}
          className="mb-12 rounded-[8px] border p-4 sm:p-5 lg:p-6"
          style={{
            borderColor: "var(--color-border)",
            background: "linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 100%)",
            boxShadow: "var(--shadow-panel)",
          }}
          role="list"
          aria-label="AI Pipeline stages"
        >
          <div className="grid gap-3 lg:grid-cols-[1fr_auto_1fr_auto_1fr_auto_1fr] lg:items-stretch">
            {pipelineStages.map((stage, index) => {
              const Icon = pipelineIcons[index] ?? Activity;
              return (
                <motion.div
                  key={stage.order}
                  variants={pipelineItemVariants}
                  className="contents"
                  role="listitem"
                >
                  <div
                    className="relative rounded-[8px] border p-5"
                    style={{
                      borderColor: index === 1 ? "rgba(183,29,55,0.22)" : "var(--color-border)",
                      backgroundColor: index === 1 ? "rgba(183,29,55,0.045)" : "#FFFFFF",
                    }}
                  >
                    <div className="mb-5 flex items-center justify-between gap-4">
                      <span
                        className="flex h-11 w-11 items-center justify-center rounded-[8px]"
                        style={{
                          backgroundColor: index === 1 ? "rgba(183,29,55,0.10)" : "rgba(11,46,79,0.08)",
                          color: index === 1 ? "var(--color-red)" : "var(--color-blue)",
                        }}
                      >
                        <Icon size={22} aria-hidden="true" />
                      </span>
                      <span className="text-[11px] font-bold uppercase tracking-[0.16em]" style={{ color: "var(--color-text-muted)" }}>
                        0{stage.order}
                      </span>
                    </div>
                    <h3 className="text-lg font-semibold" style={{ color: "var(--color-text-primary)" }}>
                      {stage.label}
                    </h3>
                    <p className="mt-3 text-sm leading-relaxed" style={{ color: "var(--color-text-secondary)" }}>
                      {stage.description}
                    </p>
                  </div>

                  {index < pipelineStages.length - 1 && (
                    <div className="flex items-center justify-center py-1 lg:px-1 lg:py-0" aria-hidden="true">
                      <span
                        className="hidden h-11 w-11 items-center justify-center rounded-[8px] border lg:flex"
                        style={{
                          borderColor: "rgba(183,29,55,0.18)",
                          backgroundColor: "rgba(183,29,55,0.07)",
                          color: "var(--color-red)",
                        }}
                      >
                        <ArrowRight size={22} />
                      </span>
                      <span
                        className="flex h-10 w-10 items-center justify-center rounded-[8px] border lg:hidden"
                        style={{
                          borderColor: "rgba(183,29,55,0.18)",
                          backgroundColor: "rgba(183,29,55,0.07)",
                          color: "var(--color-red)",
                        }}
                      >
                        <ArrowDown size={20} />
                      </span>
                    </div>
                  )}
                </motion.div>
              );
            })}
          </div>
        </motion.div>

        <motion.div
          variants={containerVariants}
          initial="hidden"
          animate={inView ? "visible" : "hidden"}
          className="grid grid-cols-1 gap-4 md:grid-cols-2 xl:grid-cols-3"
        >
          {techCategories.map((category) => (
            <motion.div
              key={category.id}
              variants={itemVariants}
              className="rounded-[8px] border p-5"
              style={{
                backgroundColor: "var(--color-surface-1)",
                borderColor: "var(--color-border)",
              }}
            >
              <h3
                className="text-lg font-semibold mb-3"
                style={{ color: "var(--color-text-primary)" }}
              >
                {category.name}
              </h3>
              <ul className="space-y-2">
                {category.methodologies.slice(0, 3).map((methodology) => (
                  <li
                    key={methodology}
                    className="flex items-start gap-2 text-sm"
                    style={{ color: "var(--color-text-secondary)" }}
                  >
                    <span
                      className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full"
                      style={{ backgroundColor: "var(--color-red)" }}
                      aria-hidden="true"
                    />
                    {methodology}
                  </li>
                ))}
              </ul>
            </motion.div>
          ))}
        </motion.div>
      </div>
    </section>
  );
}
