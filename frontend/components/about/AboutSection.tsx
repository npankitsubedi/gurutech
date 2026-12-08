"use client";

import { useState } from "react";
import Image from "next/image";
import { motion, useReducedMotion } from "framer-motion";
import {
  companyOverview,
  getYearsOfExperience,
  founder,
  partnerships,
  credibilityMetrics,
  companyInfo,
} from "@/lib/data/about";

export function AboutSection() {
  const prefersReducedMotion = useReducedMotion();
  const [failedLogos, setFailedLogos] = useState<Record<string, boolean>>({});

  const yearsOfExperience = getYearsOfExperience();

  const handleLogoError = (partnerName: string) => {
    setFailedLogos((prev) => ({ ...prev, [partnerName]: true }));
  };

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
      id="about"
      aria-label="About Guru Technology"
      className="relative px-4 sm:px-6 lg:px-8"
      style={{ background: "var(--color-bg-base)" }}
    >
      <div className="mx-auto max-w-7xl">
        <motion.div
          variants={containerVariants}
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-100px" }}
        >
          {/* Section heading */}
          <motion.h2
            variants={itemVariants}
            className="text-h2 font-medium mb-12"
            style={{ color: "var(--color-text-primary)" }}
          >
            About Us
          </motion.h2>

          {/* Main grid: Desktop multi-column */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-10 lg:gap-16">
            {/* Left Column: Overview + Founder */}
            <div className="flex flex-col gap-10">
              {/* Company Overview */}
              <motion.div variants={itemVariants}>
                <p
                  className="text-body-lg leading-relaxed"
                  style={{ color: "var(--color-text-secondary)" }}
                >
                  {companyOverview}
                </p>
                <p
                  className="mt-4 text-body font-medium"
                  style={{ color: "var(--color-text-primary)" }}
                >
                  Founded in {companyInfo.foundingYear} &mdash;{" "}
                  <span style={{ color: "var(--color-cyan)" }}>
                    {yearsOfExperience} years
                  </span>{" "}
                  of AI expertise.
                </p>
              </motion.div>

              {/* Founder Info — Visually distinct element */}
              <motion.div
                variants={itemVariants}
                className="rounded-[8px] p-6"
                style={{
                  backgroundColor: "var(--color-surface-2)",
                  border: "1px solid var(--color-border)",
                }}
              >
                <div className="flex flex-col gap-3">
                  <div>
                    <h3
                      className="text-h4 font-semibold"
                      style={{ color: "var(--color-text-primary)" }}
                    >
                      {founder.name}
                    </h3>
                    <p
                      className="text-body-sm"
                      style={{ color: "var(--color-text-secondary)" }}
                    >
                      {founder.title} &bull; {founder.qualification}
                    </p>
                  </div>
                  <div className="flex flex-wrap gap-2 mt-2">
                    {founder.researchDomains.map((domain) => (
                      <span
                        key={domain}
                        className="inline-block px-3 py-1 rounded-[8px] text-body-sm font-medium"
                        style={{
                          backgroundColor: "rgba(0, 200, 255, 0.1)",
                          color: "var(--color-cyan)",
                          border: "1px solid rgba(0, 200, 255, 0.2)",
                        }}
                      >
                        {domain}
                      </span>
                    ))}
                  </div>
                </div>
              </motion.div>
            </div>

            {/* Right Column: Partnerships */}
            <motion.div variants={itemVariants} className="flex flex-col gap-10">
              {/* Partnerships */}
              <div>
                <h3
                  className="text-h4 font-semibold mb-6"
                  style={{ color: "var(--color-text-primary)" }}
                >
                  Our Partners
                </h3>
                <div className="grid grid-cols-2 sm:grid-cols-2 gap-4">
                  {partnerships.map((partner) => (
                    <div
                      key={partner.name}
                      className="flex items-center justify-center p-4 rounded-lg min-h-[80px]"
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
                          className="max-h-12 max-w-full object-contain"
                          onError={() => handleLogoError(partner.name)}
                        />
                      ) : (
                        <span
                          className="text-body-sm font-medium text-center"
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
          </div>

          {/* Credibility Metrics — Horizontal row on desktop, stacked on mobile */}
          <motion.div
            variants={itemVariants}
            className="mt-12 grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-4"
          >
            {credibilityMetrics.map((metric) => (
              <div
                key={metric.label}
                className="flex flex-col items-center text-center p-5 rounded-[8px]"
                style={{
                  backgroundColor: "var(--color-surface-1)",
                  border: "1px solid var(--color-border)",
                }}
              >
                <span
                  className="text-3xl sm:text-4xl font-medium"
                  style={{ color: "var(--color-cyan)" }}
                >
                  {metric.value}
                </span>
                <span
                  className="text-body-sm mt-2"
                  style={{ color: "var(--color-text-secondary)" }}
                >
                  {metric.label}
                </span>
              </div>
            ))}
          </motion.div>
        </motion.div>
      </div>
    </section>
  );
}
