"use client";

import { useReducedMotion, motion } from "framer-motion";
import { caseStudies } from "@/lib/data/case-studies";
import { CaseStudyCard } from "./CaseStudyCard";
import { SectionLabel } from "@/components/ui/SectionLabel";

export function CaseStudiesSection() {
  const prefersReducedMotion = useReducedMotion();

  const containerVariants = {
    hidden: { opacity: 0 },
    visible: {
      opacity: 1,
      transition: {
        staggerChildren: prefersReducedMotion ? 0 : 0.1,
        delayChildren: prefersReducedMotion ? 0 : 0.15,
      },
    },
  };

  const itemVariants = {
    hidden: prefersReducedMotion
      ? { opacity: 1, y: 0 }
      : { opacity: 0, y: 28 },
    visible: {
      opacity: 1,
      y: 0,
      transition: prefersReducedMotion
        ? { duration: 0 }
        : { duration: 0.6, ease: [0.25, 0.46, 0.45, 0.94] as const },
    },
  };

  return (
    <section
      id="case-studies"
      aria-label="Case Studies — Proven Results"
      className="px-4 sm:px-6 lg:px-8"
      style={{ background: "linear-gradient(180deg, #F8FAFC 0%, #FFFFFF 100%)" }}
    >
      <div className="mx-auto max-w-7xl">
        {/* Section header */}
        <motion.div
          initial={
            prefersReducedMotion ? { opacity: 1, y: 0 } : { opacity: 0, y: 20 }
          }
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-80px" }}
          transition={
            prefersReducedMotion
              ? { duration: 0 }
              : { duration: 0.6, ease: [0.25, 0.46, 0.45, 0.94] }
          }
          className="mb-12 lg:mb-16"
        >
          <SectionLabel text="Case Studies" />
          <h2
            className="mt-3 text-[var(--font-h2)] font-medium leading-tight"
            style={{ color: "var(--color-text-primary)" }}
          >
            Proven Results Across Sectors
          </h2>
          <p
            className="mt-4 max-w-2xl text-base leading-relaxed"
            style={{ color: "var(--color-text-secondary)" }}
          >
            Each project follows our problem → solution → outcome methodology,
            delivering measurable impact for clients across government,
            agriculture, education, and beyond.
          </p>
        </motion.div>

        {/* Case study cards grid */}
        <motion.div
          variants={containerVariants}
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-60px" }}
          className="grid grid-cols-1 lg:grid-cols-2 gap-6"
        >
          {caseStudies.map((study) => (
            <motion.div key={study.id} variants={itemVariants}>
              <CaseStudyCard caseStudy={study} />
            </motion.div>
          ))}
        </motion.div>
      </div>
    </section>
  );
}
