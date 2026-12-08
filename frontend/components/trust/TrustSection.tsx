"use client";

import { useState } from "react";
import Image from "next/image";
import { motion, useReducedMotion } from "framer-motion";
import { SectionLabel } from "@/components/ui/SectionLabel";
import {
  trustPartners,
  testimonials,
  trustIndicators,
} from "@/lib/data/trust";

export function TrustSection() {
  const prefersReducedMotion = useReducedMotion();
  const [failedLogos, setFailedLogos] = useState<Record<string, boolean>>({});
  const [activeTooltip, setActiveTooltip] = useState<number | null>(null);

  const handleLogoError = (partnerName: string) => {
    setFailedLogos((prev) => ({ ...prev, [partnerName]: true }));
  };

  const internationalPartners = trustPartners.filter((p) => p.international);
  const domesticPartners = trustPartners.filter((p) => !p.international);

  const containerVariants = {
    hidden: { opacity: 0 },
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
      id="trust"
      aria-label="Trust and Social Proof"
      className="relative py-20 sm:py-24 px-4 sm:px-6 lg:px-8"
      style={{ background: "var(--color-bg-base)" }}
    >
      <div className="mx-auto max-w-7xl">
        <motion.div
          variants={containerVariants}
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-100px" }}
        >
          {/* Section Header */}
          <motion.div variants={itemVariants} className="flex flex-col gap-4 mb-12">
            <SectionLabel text="TRUST & PARTNERSHIPS" />
            <h2
              className="text-[clamp(28px,3.2vw,40px)] font-medium leading-tight"
              style={{ color: "var(--color-text-primary)" }}
            >
              Trusted by Leading Organizations
            </h2>
          </motion.div>

          {/* Partner Logos — Grouped by international vs domestic */}
          <motion.div variants={itemVariants} className="mb-16">
            {/* International Partners — Larger display */}
            <div className="mb-8">
              <h3
                className="text-sm font-semibold uppercase tracking-wider mb-4"
                style={{ color: "var(--color-cyan)" }}
              >
                International Partners
              </h3>
              <div className="flex flex-col sm:flex-row sm:flex-wrap gap-4">
                {internationalPartners.map((partner) => (
                  <div
                    key={partner.name}
                    className="flex items-center justify-center p-6 rounded-[8px] min-h-[100px] sm:min-w-[200px] flex-1 sm:max-w-[280px]"
                    style={{
                      backgroundColor: "var(--color-surface-1)",
                      border: "1px solid var(--color-border)",
                    }}
                  >
                    {partner.logoUrl && !failedLogos[partner.name] ? (
                      <Image
                        src={partner.logoUrl}
                        alt={`${partner.name} logo`}
                        width={240}
                        height={96}
                        unoptimized
                        loading="lazy"
                        className="max-h-16 max-w-full object-contain"
                        onError={() => handleLogoError(partner.name)}
                      />
                    ) : (
                      <span
                        className="text-base font-semibold text-center"
                        style={{ color: "var(--color-text-primary)" }}
                      >
                        {partner.name}
                      </span>
                    )}
                  </div>
                ))}
              </div>
            </div>

            {/* Domestic Partners — Standard display */}
            <div>
              <h3
                className="text-sm font-semibold uppercase tracking-wider mb-4"
                style={{ color: "var(--color-text-secondary)" }}
              >
                Local Partners
              </h3>
              <div className="flex flex-col sm:flex-row sm:flex-wrap gap-4">
                {domesticPartners.map((partner) => (
                  <div
                    key={partner.name}
                    className="flex items-center justify-center p-4 rounded-[8px] min-h-[72px] sm:min-w-[160px] flex-1 sm:max-w-[220px]"
                    style={{
                      backgroundColor: "var(--color-surface-1)",
                      border: "1px solid var(--color-border)",
                    }}
                  >
                    {partner.logoUrl && !failedLogos[partner.name] ? (
                      <Image
                        src={partner.logoUrl}
                        alt={`${partner.name} logo`}
                        width={200}
                        height={80}
                        unoptimized
                        loading="lazy"
                        className="max-h-10 max-w-full object-contain"
                        onError={() => handleLogoError(partner.name)}
                      />
                    ) : (
                      <span
                        className="text-sm font-medium text-center"
                        style={{ color: "var(--color-text-secondary)" }}
                      >
                        {partner.name}
                      </span>
                    )}
                  </div>
                ))}
              </div>
            </div>
          </motion.div>

          {/* Testimonials */}
          <motion.div variants={itemVariants} className="mb-16">
            <h3
              className="text-lg font-semibold mb-6"
              style={{ color: "var(--color-text-primary)" }}
            >
              What Our Partners Say
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {testimonials.map((testimonial) => (
                <div
                  key={testimonial.organization}
                  className="flex flex-col gap-4 p-6 rounded-[8px]"
                  style={{
                    backgroundColor: "var(--color-surface-2)",
                    border: "1px solid var(--color-border)",
                  }}
                >
                  {/* Quote icon */}
                  <span
                    className="text-3xl leading-none"
                    style={{ color: "var(--color-cyan)" }}
                    aria-hidden="true"
                  >
                    &ldquo;
                  </span>
                  <blockquote
                    className="text-sm leading-relaxed flex-1"
                    style={{ color: "var(--color-text-secondary)" }}
                  >
                    {testimonial.quote}
                  </blockquote>
                  <footer className="mt-auto pt-4 border-t" style={{ borderColor: "var(--color-border)" }}>
                    <cite className="not-italic">
                      <span
                        className="block text-sm font-medium"
                        style={{ color: "var(--color-text-primary)" }}
                      >
                        {testimonial.attribution}
                      </span>
                      <span
                        className="block text-xs mt-0.5"
                        style={{ color: "var(--color-cyan)" }}
                      >
                        {testimonial.organization}
                      </span>
                    </cite>
                  </footer>
                </div>
              ))}
            </div>
          </motion.div>

          {/* Trust Indicators */}
          <motion.div variants={itemVariants}>
            <h3
              className="text-lg font-semibold mb-6"
              style={{ color: "var(--color-text-primary)" }}
            >
              Why Organizations Trust Us
            </h3>
            <div className="flex flex-wrap gap-3">
              {trustIndicators.map((indicator, index) => (
                <div
                  key={indicator.label}
                  className="relative"
                  onPointerEnter={() => setActiveTooltip(index)}
                  onPointerLeave={() => setActiveTooltip(null)}
                  onFocus={() => setActiveTooltip(index)}
                  onBlur={() => setActiveTooltip(null)}
                >
                  {/* Indicator Pill */}
                  <button
                    type="button"
                    className="flex items-center gap-2 px-4 py-2.5 rounded-[8px] cursor-default transition-colors"
                    style={{
                      backgroundColor:
                        activeTooltip === index
                          ? "rgba(0, 200, 255, 0.1)"
                          : "var(--color-surface-1)",
                      border: `1px solid ${
                        activeTooltip === index
                          ? "rgba(0, 200, 255, 0.3)"
                          : "var(--color-border)"
                      }`,
                      minHeight: "44px",
                    }}
                    aria-describedby={`tooltip-${index}`}
                    title={indicator.description}
                  >
                    <span
                      className="w-2 h-2 rounded-full flex-shrink-0"
                      style={{ backgroundColor: "var(--color-cyan)" }}
                      aria-hidden="true"
                    />
                    <span
                      className="text-sm font-medium"
                      style={{
                        color:
                          activeTooltip === index
                            ? "var(--color-cyan)"
                            : "var(--color-text-secondary)",
                      }}
                    >
                      {indicator.label}
                    </span>
                  </button>

                  {/* Tooltip — Visible on hover/focus */}
                  {activeTooltip === index && (
                    <div
                      id={`tooltip-${index}`}
                      role="tooltip"
                      className="absolute bottom-full left-0 sm:left-1/2 sm:-translate-x-1/2 mb-2 px-4 py-3 rounded-lg shadow-lg z-10 w-max max-w-[calc(100vw-2rem)] sm:max-w-[260px]"
                      style={{
                        backgroundColor: "var(--color-surface-2)",
                        border: "1px solid var(--color-border)",
                      }}
                    >
                      <span
                        className="text-xs leading-relaxed block"
                        style={{ color: "var(--color-text-secondary)" }}
                      >
                        {indicator.description}
                      </span>
                      {/* Arrow */}
                      <span
                        className="absolute top-full left-1/2 -translate-x-1/2 w-0 h-0"
                        style={{
                          borderLeft: "6px solid transparent",
                          borderRight: "6px solid transparent",
                          borderTop: "6px solid var(--color-border)",
                        }}
                        aria-hidden="true"
                      />
                    </div>
                  )}
                </div>
              ))}
            </div>
          </motion.div>
        </motion.div>
      </div>
    </section>
  );
}
