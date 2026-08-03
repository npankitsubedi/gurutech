"use client";

import { useState, useEffect } from "react";
import { motion } from "framer-motion";
import { useInView } from "@/hooks/useInView";

interface AnimatedSectionProps {
  children: React.ReactNode;
  className?: string;
  variant?: "default" | "stagger" | "two-column-left" | "two-column-right";
  delay?: number;
  staggerIndex?: number;
}

/**
 * Reusable entrance animation wrapper component.
 *
 * Variants:
 * - "default": opacity 0 + translateY(28px) → opacity 1 + translateY(0), 0.7s ease-out, threshold 0.12
 * - "stagger": same as default with cumulative delay (staggerIndex * 0.08s)
 * - "two-column-left": opacity 0 + translateX(-36px) → opacity 1 + translateX(0), 0.7s
 * - "two-column-right": opacity 0 + translateX(36px) → opacity 1 + translateX(0), 0.7s + 0.15s delay
 *
 * All animations are disabled under prefers-reduced-motion.
 *
 * Requirements traced: 21.1, 21.2, 21.3, 21.4, 21.6
 */
export function AnimatedSection({
  children,
  className,
  variant = "default",
  delay = 0,
  staggerIndex = 0,
}: AnimatedSectionProps) {
  const { ref, inView } = useInView({ threshold: 0.12, once: true });
  const [reducedMotion, setReducedMotion] = useState(false);

  useEffect(() => {
    const mq = window.matchMedia("(prefers-reduced-motion: reduce)");
    setReducedMotion(mq.matches);
    const handler = (e: MediaQueryListEvent) => setReducedMotion(e.matches);
    mq.addEventListener("change", handler);
    return () => mq.removeEventListener("change", handler);
  }, []);

  // Compute initial and animate states based on variant
  const { initial, animate, transition } = getVariantConfig(variant, delay, staggerIndex);

  // When reduced motion is preferred, skip animation entirely
  if (reducedMotion) {
    return (
      <div ref={ref as React.RefObject<HTMLDivElement>} className={className}>
        {children}
      </div>
    );
  }

  return (
    <motion.div
      ref={ref as React.RefObject<HTMLDivElement>}
      className={className}
      initial={initial}
      animate={inView ? animate : initial}
      transition={transition}
    >
      {children}
    </motion.div>
  );
}

function getVariantConfig(
  variant: AnimatedSectionProps["variant"],
  delay: number,
  staggerIndex: number
) {
  switch (variant) {
    case "stagger":
      return {
        initial: { opacity: 0, y: 28 },
        animate: { opacity: 1, y: 0 },
        transition: {
          duration: 0.7,
          ease: [0.25, 0.46, 0.45, 0.94] as const, // ease-out equivalent
          delay: delay + staggerIndex * 0.08,
        },
      };

    case "two-column-left":
      return {
        initial: { opacity: 0, x: -36 },
        animate: { opacity: 1, x: 0 },
        transition: {
          duration: 0.7,
          ease: [0.25, 0.46, 0.45, 0.94] as const,
          delay,
        },
      };

    case "two-column-right":
      return {
        initial: { opacity: 0, x: 36 },
        animate: { opacity: 1, x: 0 },
        transition: {
          duration: 0.7,
          ease: [0.25, 0.46, 0.45, 0.94] as const,
          delay: delay + 0.15,
        },
      };

    case "default":
    default:
      return {
        initial: { opacity: 0, y: 28 },
        animate: { opacity: 1, y: 0 },
        transition: {
          duration: 0.7,
          ease: [0.25, 0.46, 0.45, 0.94] as const,
          delay,
        },
      };
  }
}

export default AnimatedSection;
