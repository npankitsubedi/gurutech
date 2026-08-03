"use client";

import { useEffect, useRef } from "react";
import Lenis from "lenis";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { lenisConfig } from "@/lib/lenis";

gsap.registerPlugin(ScrollTrigger);

interface LenisProviderProps {
  children: React.ReactNode;
}

/**
 * LenisProvider wraps the application and provides smooth scrolling via Lenis.
 *
 * Behavior:
 * - Initializes Lenis with configured lerp (0.07) on mount
 * - Sets up a requestAnimationFrame loop to drive Lenis
 * - Synchronizes Lenis scroll events with GSAP ScrollTrigger via ScrollTrigger.update()
 * - Disables Lenis when prefers-reduced-motion is enabled (falls back to native scroll)
 * - Cleans up on unmount
 */
export function LenisProvider({ children }: LenisProviderProps) {
  const lenisRef = useRef<Lenis | null>(null);

  useEffect(() => {
    // Check prefers-reduced-motion — if enabled, skip Lenis entirely
    const mediaQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
    if (mediaQuery.matches) {
      return;
    }

    // Initialize Lenis
    const lenis = new Lenis(lenisConfig);
    lenisRef.current = lenis;

    // Synchronize Lenis with GSAP ScrollTrigger:
    // On each Lenis scroll event, update ScrollTrigger so pinned sections
    // and scrub animations stay in sync with the smooth scroll position.
    lenis.on("scroll", ScrollTrigger.update);

    // Connect GSAP's ticker to drive Lenis raf, ensuring both systems
    // share the same timing source and animation frame.
    const tickerCallback = (time: number) => {
      lenis.raf(time * 1000); // GSAP ticker time is in seconds, Lenis expects ms
    };
    gsap.ticker.add(tickerCallback);

    // Disable GSAP's lag smoothing so ScrollTrigger stays perfectly synced
    gsap.ticker.lagSmoothing(0);

    // Handle dynamic changes to reduced-motion preference
    const handleMotionChange = (e: MediaQueryListEvent) => {
      if (e.matches) {
        gsap.ticker.remove(tickerCallback);
        lenis.destroy();
        lenisRef.current = null;
      }
    };
    mediaQuery.addEventListener("change", handleMotionChange);

    return () => {
      mediaQuery.removeEventListener("change", handleMotionChange);
      gsap.ticker.remove(tickerCallback);
      lenis.destroy();
      lenisRef.current = null;
    };
  }, []);

  return <>{children}</>;
}
