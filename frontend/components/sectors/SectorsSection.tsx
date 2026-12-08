"use client";

import { useReducedMotion, motion } from "framer-motion";
import { sectors } from "@/lib/data/sectors";
import { SectorCard } from "./SectorCard";
import { SectionLabel } from "@/components/ui/SectionLabel";

export function SectorsSection() {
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
      id="sectors"
      aria-label="Sectors — Industry Verticals"
      className="px-4 sm:px-6 lg:px-8"
      style={{ background: "#FFFFFF" }}
    >
      <div className="mx-auto max-w-7xl">
        {/* Section header */}
        <motion.div
          initial={prefersReducedMotion ? { opacity: 1, y: 0 } : { opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-80px" }}
          transition={
            prefersReducedMotion
              ? { duration: 0 }
              : { duration: 0.6, ease: [0.25, 0.46, 0.45, 0.94] }
          }
          className="mb-12 lg:mb-16"
        >
          <SectionLabel text="Industry Verticals" />
          <h2
            className="mt-3 text-[var(--font-h2)] font-medium leading-tight"
            style={{ color: "var(--color-text-primary)" }}
          >
            Multi-Sector AI Expertise
          </h2>
          <p
            className="mt-4 max-w-2xl text-base leading-relaxed"
            style={{ color: "var(--color-text-secondary)" }}
          >
            We bring proven AI capabilities across diverse industries, adapting our
            methodologies to each sector&apos;s unique challenges and regulatory requirements.
          </p>
        </motion.div>

        {/* Sector cards grid */}
        <motion.div
          variants={containerVariants}
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-60px" }}
          className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6"
        >
          {sectors.map((sector) => (
            <motion.div key={sector.id} variants={itemVariants}>
              <SectorCard sector={sector} />
            </motion.div>
          ))}
        </motion.div>
      </div>
    </section>
  );
}
