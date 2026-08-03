"use client";

import { motion, useReducedMotion } from "framer-motion";
import { useInView } from "@/hooks/useInView";
import { services } from "@/lib/data/services";
import { ServiceCard } from "./ServiceCard";

export function ServicesSection() {
  const prefersReducedMotion = useReducedMotion();
  const { ref, inView } = useInView({ threshold: 0.1, once: true });

  const containerVariants = {
    hidden: {},
    visible: {
      transition: {
        staggerChildren: prefersReducedMotion ? 0 : 0.1,
      },
    },
  };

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

  return (
    <section
      id="services"
      aria-label="Services"
      className="relative px-4 sm:px-6 lg:px-8"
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
            What We Deliver
          </span>
          <h2
            className="text-[var(--font-h2)] font-bold"
            style={{ color: "var(--color-text-primary)" }}
          >
            End-to-End AI Solutions
          </h2>
          <p
            className="mt-4 max-w-2xl mx-auto text-[var(--font-body-lg)]"
            style={{ color: "var(--color-text-secondary)" }}
          >
            From strategic consulting to production deployment, our team
            delivers the full range of AI services your organization needs.
          </p>
        </motion.div>

        {/* Services Grid */}
        <motion.div
          variants={containerVariants}
          initial="hidden"
          animate={inView ? "visible" : "hidden"}
          className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6"
        >
          {services.map((service, index) => (
            <ServiceCard
              key={service.id}
              title={service.title}
              description={service.description}
              deliverables={service.deliverables}
              methodology={service.methodology}
              differentiators={service.differentiators}
              icon={service.icon}
              index={index}
            />
          ))}
        </motion.div>
      </div>
    </section>
  );
}
