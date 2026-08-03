"use client";

import { useRef, useState, useEffect } from "react";

interface UseInViewOptions {
  /** IntersectionObserver threshold (0-1). Default: 0.12 */
  threshold?: number;
  /** If true, inView stays true after first intersection and observer disconnects. Default: true */
  once?: boolean;
}

/**
 * IntersectionObserver wrapper hook.
 * Returns a ref to attach to the target element and an inView boolean
 * indicating whether the element is currently (or has been) intersecting.
 */
export function useInView(options?: UseInViewOptions): {
  ref: React.RefObject<HTMLElement | null>;
  inView: boolean;
} {
  const { threshold = 0.12, once = true } = options ?? {};
  const ref = useRef<HTMLElement | null>(null);
  const [inView, setInView] = useState(false);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;

    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setInView(true);
          if (once) {
            observer.disconnect();
          }
        } else if (!once) {
          setInView(false);
        }
      },
      { threshold }
    );

    observer.observe(el);

    return () => {
      observer.disconnect();
    };
  }, [threshold, once]);

  return { ref, inView };
}
