"use client";

import { useRef, useState, useEffect, useCallback } from "react";

interface UseCountUpOptions {
  end: number;
  duration?: number; // default: 1200ms
  suffix?: string;
  decimals?: number; // default: 0
  startOnView?: boolean; // default: true
}

/**
 * Easing function: ease-out (decelerate)
 * t ranges from 0 to 1
 */
function easeOutCubic(t: number): number {
  return 1 - Math.pow(1 - t, 3);
}

/**
 * useCountUp — Animates a number from 0 to a target value over a configurable duration.
 *
 * Triggers when the referenced element enters the viewport (IntersectionObserver, threshold 0.1).
 * Uses requestAnimationFrame for smooth animation with ease-out curve.
 * Respects prefers-reduced-motion: shows final value immediately without animation.
 * Once triggered, animates and stays at final value (plays once).
 *
 * @returns { value, ref } — formatted string value with suffix, and a ref to attach to the element.
 */
export function useCountUp(options: UseCountUpOptions): {
  value: string;
  ref: React.RefObject<HTMLElement | null>;
} {
  const {
    end,
    duration = 1200,
    suffix = "",
    decimals = 0,
    startOnView = true,
  } = options;

  const ref = useRef<HTMLElement | null>(null);
  const [currentValue, setCurrentValue] = useState(0);
  const [hasTriggered, setHasTriggered] = useState(false);
  const animationRef = useRef<number | null>(null);

  // Check for prefers-reduced-motion
  const reducedMotion = useRef(false);
  useEffect(() => {
    reducedMotion.current = window.matchMedia(
      "(prefers-reduced-motion: reduce)"
    ).matches;

    // If reduced motion is enabled, show final value immediately
    if (reducedMotion.current) {
      setCurrentValue(end);
      setHasTriggered(true);
    }
  }, [end]);

  // Animation logic using requestAnimationFrame
  const startAnimation = useCallback(() => {
    if (hasTriggered) return;
    setHasTriggered(true);

    // If reduced motion, skip animation
    if (reducedMotion.current) {
      setCurrentValue(end);
      return;
    }

    const startTime = performance.now();

    const animate = (now: number) => {
      const elapsed = now - startTime;
      const progress = Math.min(elapsed / duration, 1);
      const easedProgress = easeOutCubic(progress);
      const value = easedProgress * end;

      setCurrentValue(value);

      if (progress < 1) {
        animationRef.current = requestAnimationFrame(animate);
      } else {
        setCurrentValue(end);
      }
    };

    animationRef.current = requestAnimationFrame(animate);
  }, [end, duration, hasTriggered]);

  // IntersectionObserver: trigger animation on viewport entry
  useEffect(() => {
    if (!startOnView) {
      const frame = requestAnimationFrame(startAnimation);
      return () => cancelAnimationFrame(frame);
    }

    const el = ref.current;
    if (!el || hasTriggered) return;

    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          startAnimation();
          observer.disconnect();
        }
      },
      { threshold: 0.1 }
    );

    observer.observe(el);
    return () => observer.disconnect();
  }, [startOnView, startAnimation, hasTriggered]);

  // Cleanup animation frame on unmount
  useEffect(() => {
    return () => {
      if (animationRef.current !== null) {
        cancelAnimationFrame(animationRef.current);
      }
    };
  }, []);

  // Format the value with decimals and suffix
  const formattedValue = currentValue.toFixed(decimals) + suffix;

  return { value: formattedValue, ref };
}
