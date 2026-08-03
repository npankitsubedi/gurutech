import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

// Register ScrollTrigger plugin with GSAP
// The Lenis↔ScrollTrigger sync is handled in the LenisProvider,
// which calls ScrollTrigger.update() on each Lenis scroll event.
gsap.registerPlugin(ScrollTrigger);

export { gsap, ScrollTrigger };
