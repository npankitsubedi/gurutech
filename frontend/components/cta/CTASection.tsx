"use client";

import { motion, useReducedMotion } from "framer-motion";

const headline = "Ready to bring AI to your organization?";
const responseTimeStatement =
  "Our team responds within 24 hours with a tailored proposal for your needs.";

export function CTASection() {
  const prefersReducedMotion = useReducedMotion();

  const containerVariants = {
    hidden: { opacity: prefersReducedMotion ? 1 : 0 },
    visible: {
      opacity: 1,
      transition: {
        staggerChildren: prefersReducedMotion ? 0 : 0.12,
        delayChildren: prefersReducedMotion ? 0 : 0.1,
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

  return (
    <section
      id="contact"
      className="relative w-full overflow-hidden py-[var(--space-12)] px-[var(--space-5)]"
      aria-label="Contact Guru Technology"
    >
      {/* Background */}
      <div
        className="absolute inset-0"
        style={{ backgroundColor: "var(--color-bg-deep)" }}
        aria-hidden="true"
      />

      {/* Radial cyan glow */}
      <div
        className="absolute inset-0 pointer-events-none"
        style={{
          background:
            "radial-gradient(ellipse at 50% 50%, rgba(0,200,255,0.07) 0%, transparent 60%)",
        }}
        aria-hidden="true"
      />

      {/* Content */}
      <motion.div
        variants={containerVariants}
        initial="hidden"
        whileInView="visible"
        viewport={{ once: true, amount: 0.3 }}
        className="relative z-10 flex flex-col items-center text-center max-w-[800px] mx-auto"
      >
        {/* Headline */}
        <motion.h2
          variants={itemVariants}
          className="text-[var(--font-h2)] font-semibold mb-[var(--space-5)]"
          style={{ color: "var(--color-text-primary)" }}
        >
          {headline}
        </motion.h2>

        {/* Response-time statement */}
        <motion.p
          variants={itemVariants}
          className="text-[var(--font-body-lg)] leading-relaxed max-w-[600px] mb-[var(--space-7)]"
          style={{ color: "var(--color-text-secondary)" }}
        >
          {responseTimeStatement}
        </motion.p>

        {/* CTAs */}
        <motion.div
          variants={itemVariants}
          className="flex flex-wrap items-center justify-center gap-[var(--space-4)]"
        >
          {/* Primary CTA — filled/solid */}
          <a
            href="mailto:gurutechnology.ai@gmail.com"
            className="inline-flex items-center justify-center font-semibold text-[var(--font-body-sm)] px-[var(--space-6)] py-[var(--space-3)] rounded-[var(--r-md)] transition-all duration-200 hover:scale-[1.02]"
            style={{
              backgroundColor: "var(--color-cyan)",
              color: "var(--color-bg-deep)",
              minHeight: "44px",
              minWidth: "44px",
            }}
          >
            Start a Conversation
          </a>

          {/* Secondary CTA — outlined/ghost */}
          <a
            href="#case-studies"
            className="inline-flex items-center justify-center font-semibold text-[var(--font-body-sm)] px-[var(--space-6)] py-[var(--space-3)] rounded-[var(--r-md)] border transition-all duration-200 hover:bg-[rgba(0,200,255,0.1)]"
            style={{
              borderColor: "var(--color-cyan)",
              color: "var(--color-cyan)",
              backgroundColor: "transparent",
              minHeight: "44px",
              minWidth: "44px",
            }}
          >
            View Our Work
          </a>
        </motion.div>
      </motion.div>
    </section>
  );
}
