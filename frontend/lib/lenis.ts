import type { LenisOptions } from "lenis";

/**
 * Lenis smooth scroll configuration.
 * lerp: 0.07 — within the 0.05-0.15 range specified by requirements.
 * autoRaf: false — we manage the rAF loop ourselves for GSAP synchronization.
 */
export const lenisConfig: LenisOptions = {
  lerp: 0.07,
  autoRaf: false,
  smoothWheel: true,
  orientation: "vertical",
};
