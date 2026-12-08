"use client";

import { useState } from "react";
import { motion, useReducedMotion } from "framer-motion";
import {
  Lightbulb,
  Code,
  Eye,
  GraduationCap,
  Cpu,
  BarChart3,
} from "lucide-react";
import type { LucideIcon } from "lucide-react";

const iconMap: Record<string, LucideIcon> = {
  Lightbulb,
  Code,
  Eye,
  GraduationCap,
  Cpu,
  BarChart3,
};

export interface ServiceCardProps {
  title: string;
  description: string;
  deliverables: string[];
  methodology: string;
  differentiators: string[];
  icon: string;
  index: number;
}

export function ServiceCard({
  title,
  description,
  deliverables,
  methodology,
  differentiators,
  icon,
  index,
}: ServiceCardProps) {
  const prefersReducedMotion = useReducedMotion();
  const [isExpanded, setIsExpanded] = useState(false);

  const IconComponent = iconMap[icon] ?? Lightbulb;

  const cardVariants = {
    hidden: prefersReducedMotion
      ? { opacity: 1, y: 0 }
      : { opacity: 0, y: 28 },
    visible: {
      opacity: 1,
      y: 0,
      transition: prefersReducedMotion
        ? { duration: 0 }
        : {
            duration: 0.6,
            ease: [0.25, 0.46, 0.45, 0.94] as const,
            delay: index * 0.1,
          },
    },
  };

  return (
    <motion.div
      variants={cardVariants}
      className="group relative flex flex-col rounded-[8px] p-6 transition-all duration-300 focus-within:shadow-[var(--shadow-hover)] hover:-translate-y-1 hover:shadow-[var(--shadow-hover)]"
      style={{
        background: "linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 100%)",
        border: "1px solid var(--color-border)",
      }}
      tabIndex={0}
      role="article"
      aria-label={title}
      onMouseEnter={() => setIsExpanded(true)}
      onMouseLeave={() => setIsExpanded(false)}
      onFocus={() => setIsExpanded(true)}
      onBlur={(e) => {
        // Only collapse if focus moves outside this card
        if (!e.currentTarget.contains(e.relatedTarget)) {
          setIsExpanded(false);
        }
      }}
    >
      {/* Icon */}
      <div
        className="flex items-center justify-center w-12 h-12 rounded-[8px] mb-4"
        style={{
          backgroundColor: "rgba(11, 46, 79, 0.08)",
          color: "var(--color-cyan)",
        }}
      >
        <IconComponent size={24} aria-hidden="true" />
      </div>

      {/* Title */}
      <h3
        className="text-lg font-semibold mb-2"
        style={{ color: "var(--color-text-primary)" }}
      >
        {title}
      </h3>

      {/* Description */}
      <p
        className="text-sm leading-relaxed mb-4"
        style={{ color: "var(--color-text-secondary)" }}
      >
        {description}
      </p>

      {/* Deliverables */}
      <ul className="flex flex-col gap-1.5 mb-4" aria-label="Deliverables">
        {deliverables.map((item) => (
          <li
            key={item}
            className="flex items-start gap-2 text-sm"
            style={{ color: "var(--color-text-secondary)" }}
          >
            <span
              className="mt-1.5 w-1.5 h-1.5 rounded-full shrink-0"
              style={{ backgroundColor: "var(--color-cyan)" }}
              aria-hidden="true"
            />
            {item}
          </li>
        ))}
      </ul>

      {/* Expanded content — always visible on mobile/tablet, hover/focus only on desktop ≥xl */}
      {/* Mobile/tablet: always show */}
      <div className="mt-auto xl:hidden">
        <ExpandedContent
          methodology={methodology}
          differentiators={differentiators}
        />
      </div>
      {/* Desktop (≥xl): show only on hover/focus */}
      <div
        className={`mt-auto hidden xl:block overflow-hidden transition-all duration-300 ${
          isExpanded ? "max-h-[500px] opacity-100" : "max-h-0 opacity-0"
        }`}
        aria-hidden={!isExpanded}
      >
        <ExpandedContent
          methodology={methodology}
          differentiators={differentiators}
        />
      </div>
    </motion.div>
  );
}

function ExpandedContent({
  methodology,
  differentiators,
}: {
  methodology: string;
  differentiators: string[];
}) {
  return (
    <div
      className="pt-4 border-t"
      style={{ borderColor: "var(--color-border)" }}
    >
      {/* Methodology */}
      <div className="mb-3">
        <h4
          className="text-xs font-semibold uppercase tracking-[0.12em] mb-1"
          style={{ color: "var(--color-cyan)" }}
        >
          Methodology
        </h4>
        <p
          className="text-sm leading-relaxed"
          style={{ color: "var(--color-text-secondary)" }}
        >
          {methodology}
        </p>
      </div>

      {/* Differentiators */}
      <div>
        <h4
          className="text-xs font-semibold uppercase tracking-[0.12em] mb-1"
          style={{ color: "var(--color-cyan)" }}
        >
          What Sets Us Apart
        </h4>
        <ul className="flex flex-col gap-1.5">
          {differentiators.map((diff) => (
            <li
              key={diff}
              className="flex items-start gap-2 text-sm"
              style={{ color: "var(--color-text-secondary)" }}
            >
              <span
                className="mt-1.5 w-1.5 h-1.5 rounded-full shrink-0"
                style={{ backgroundColor: "var(--color-green)" }}
                aria-hidden="true"
              />
              {diff}
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
