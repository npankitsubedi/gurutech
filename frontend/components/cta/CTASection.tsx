"use client";

import Link from "next/link";
import { motion, useReducedMotion } from "framer-motion";

const headline = "Ready to bring AI to your organization?";
const responseTimeStatement =
  "Share the challenge you are working on and our team will respond with a practical next step, delivery path, and timeline.";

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
      className="relative w-full overflow-hidden px-4 py-20 sm:px-6 lg:px-8"
      aria-label="Contact Guru Technology"
      style={{ background: "linear-gradient(180deg, #F8FAFC 0%, #FFFFFF 100%)" }}
    >
      <div
        className="mx-auto max-w-[1200px] rounded-[8px] border px-6 py-14 sm:px-8 lg:px-12"
        style={{
          background: "linear-gradient(135deg, #0B2E4F 0%, #153E66 58%, #B71D37 100%)",
          borderColor: "var(--color-border)",
          boxShadow: "var(--shadow-panel)",
        }}
      >
        <motion.div
          variants={containerVariants}
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, amount: 0.3 }}
          className="relative z-10 flex flex-col items-center text-center max-w-[800px] mx-auto"
        >
          <motion.h2
            variants={itemVariants}
            className="mb-5 text-[clamp(28px,4vw,52px)] font-semibold tracking-[-0.05em]"
            style={{ color: "#ffffff" }}
          >
            {headline}
          </motion.h2>

          <motion.p
            variants={itemVariants}
            className="mb-8 max-w-[600px] text-[18px] leading-relaxed"
            style={{ color: "rgba(255,255,255,0.78)" }}
          >
            {responseTimeStatement}
          </motion.p>

          <motion.div
            variants={itemVariants}
            className="flex flex-wrap items-center justify-center gap-4"
          >
            <a
              href="mailto:gurutechnology.ai@gmail.com"
              className="inline-flex min-h-[46px] min-w-[44px] items-center justify-center rounded-full px-6 py-3 text-[14px] font-semibold transition-all duration-200 hover:-translate-y-0.5"
              style={{
                background: "#ffffff",
                color: "var(--color-blue)",
                boxShadow: "0 10px 30px rgba(11, 46, 79, 0.12)",
              }}
            >
              Start a Conversation
            </a>

            <Link
              href="/projects"
              className="inline-flex min-h-[46px] min-w-[44px] items-center justify-center rounded-full border px-6 py-3 text-[14px] font-semibold transition-all duration-200 hover:-translate-y-0.5"
              style={{
                borderColor: "rgba(255,255,255,0.36)",
                color: "#ffffff",
                backgroundColor: "rgba(255,255,255,0.08)",
              }}
            >
              View Our Work
            </Link>
          </motion.div>
        </motion.div>
      </div>
    </section>
  );
}
