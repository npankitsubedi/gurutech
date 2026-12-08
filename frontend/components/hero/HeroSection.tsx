"use client";

import Link from "next/link";
import { motion, useReducedMotion } from "framer-motion";
import { ArrowRight } from "lucide-react";

const subheadline =
  "We turn complex challenges into dependable AI, software, and data systems—built for the people and organizations that rely on them.";

export function HeroSection() {
  const prefersReducedMotion = useReducedMotion();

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

  return (
    <section
      id="hero"
      aria-label="Hero — Value Proposition"
      className="relative flex min-h-[680px] items-center overflow-hidden pt-[60px] lg:min-h-[740px] lg:pt-[72px]"
      style={{ background: "linear-gradient(180deg, #F5F7FA 0%, #FFFFFF 70%, #F8FAFC 100%)" }}
    >
      <div
        className="pointer-events-none absolute inset-0"
        style={{
          backgroundImage:
            "radial-gradient(ellipse at 50% 12%, rgba(11,46,79,0.10), transparent 58%), radial-gradient(ellipse at 82% 54%, rgba(183,29,55,0.055), transparent 36%), linear-gradient(rgba(11,46,79,0.025) 1px, transparent 1px), linear-gradient(90deg, rgba(11,46,79,0.025) 1px, transparent 1px)",
          backgroundSize: "auto, auto, 72px 72px, 72px 72px",
          maskImage: "linear-gradient(to bottom, black 0%, transparent 88%)",
        }}
        aria-hidden="true"
      />
      <div
        className="pointer-events-none absolute inset-x-0 bottom-0 h-px"
        style={{ background: "linear-gradient(90deg, transparent, rgba(11,46,79,0.16), transparent)" }}
        aria-hidden="true"
      />

      <div className="relative z-10 mx-auto w-full max-w-[1200px] px-4 py-[40px] text-center sm:px-6 sm:py-[48px] lg:px-8 lg:py-[56px]">
        <div className="mx-auto flex max-w-[920px] flex-col items-center">
          <motion.div
            variants={containerVariants}
            initial="hidden"
            animate="visible"
            className="flex w-full flex-col items-center gap-6"
          >
            <motion.div variants={itemVariants}>
              <span
                className="inline-flex items-center gap-2 rounded-full border px-4 py-2 text-[11px] font-semibold uppercase tracking-[0.16em]"
                style={{
                  borderColor: "rgba(183, 29, 55, 0.2)",
                  color: "var(--color-red)",
                  backgroundColor: "rgba(183, 29, 55, 0.04)",
                }}
              >
                <span className="h-1.5 w-1.5 rounded-full" style={{ backgroundColor: "var(--color-red)" }} aria-hidden="true" />
                Research-led technology
              </span>
            </motion.div>
            <motion.h1
              variants={itemVariants}
              className="max-w-[980px] text-[clamp(42px,6.6vw,78px)] font-semibold leading-[0.98] tracking-[-0.055em]"
              style={{ color: "var(--color-text-primary)" }}
            >
              Guru Technology. Built for what&apos;s next.
            </motion.h1>
            <motion.p
              variants={itemVariants}
              className="max-w-[720px] text-[18px] leading-relaxed sm:text-[20px]"
              style={{ color: "var(--color-text-secondary)" }}
            >
              {subheadline}
            </motion.p>

            <motion.div
              variants={itemVariants}
              className="mt-2 flex flex-wrap justify-center gap-3"
            >
              <Link
                href="/services"
                className="inline-flex min-h-[48px] min-w-[44px] items-center justify-center gap-2 rounded-full px-6 py-3 text-sm font-semibold transition-all hover:-translate-y-0.5"
                style={{
                  background: "var(--color-blue)",
                  color: "#ffffff",
                  boxShadow: "0 12px 30px rgba(11, 46, 79, 0.18)",
                }}
              >
                Explore Our Services
                <ArrowRight size={16} aria-hidden="true" />
              </Link>
              <Link
                href="/projects"
                className="inline-flex min-h-[48px] min-w-[44px] items-center justify-center rounded-full border px-6 py-3 text-sm font-semibold transition-all hover:-translate-y-0.5"
                style={{
                  borderColor: "var(--color-border)",
                  color: "var(--color-text-primary)",
                  backgroundColor: "#FFFFFF",
                }}
              >
                View Our Results
              </Link>
            </motion.div>

          </motion.div>
        </div>

      </div>
    </section>
  );
}
