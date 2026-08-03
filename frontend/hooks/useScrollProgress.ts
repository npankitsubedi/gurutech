"use client";

import { useState, useEffect, useCallback } from "react";

/**
 * Hook that returns 0-1 representing scroll progress through the full page.
 * Updates on every requestAnimationFrame tick for smooth tracking.
 * Uses native scroll events with rAF scheduling.
 * Will integrate with Lenis when the provider is set up.
 */
export function useScrollProgress(): number {
  const [progress, setProgress] = useState(0);

  const calculateProgress = useCallback(() => {
    const scrollY = window.scrollY;
    const scrollHeight = document.documentElement.scrollHeight - window.innerHeight;

    if (scrollHeight <= 0) {
      setProgress(0);
      return;
    }

    const rawProgress = scrollY / scrollHeight;
    const clampedProgress = Math.min(1, Math.max(0, rawProgress));
    setProgress(clampedProgress);
  }, []);

  useEffect(() => {
    let rafId: number | null = null;

    const onScroll = () => {
      if (rafId !== null) return;
      rafId = requestAnimationFrame(() => {
        calculateProgress();
        rafId = null;
      });
    };

    // Calculate initial progress
    calculateProgress();

    window.addEventListener("scroll", onScroll, { passive: true });

    return () => {
      window.removeEventListener("scroll", onScroll);
      if (rafId !== null) {
        cancelAnimationFrame(rafId);
      }
    };
  }, [calculateProgress]);

  return progress;
}
