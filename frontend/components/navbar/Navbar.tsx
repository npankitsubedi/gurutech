"use client";

import { useState, useEffect, useRef, useCallback } from "react";
import { useScrollProgress } from "@/hooks/useScrollProgress";
import { navLinks } from "@/lib/data/navigation";

/** Navbar height constants used for scroll offset */
const NAVBAR_HEIGHT_DESKTOP = 68;
const NAVBAR_HEIGHT_MOBILE = 60;

/**
 * Get the current navbar height based on viewport width.
 */
function getNavbarHeight(): number {
  if (typeof window === "undefined") return NAVBAR_HEIGHT_DESKTOP;
  return window.innerWidth >= 1024 ? NAVBAR_HEIGHT_DESKTOP : NAVBAR_HEIGHT_MOBILE;
}

/**
 * Smooth-scroll to a target section, accounting for the fixed navbar offset.
 * Uses native scrollTo with smooth behavior. The scroll should complete within 800ms.
 */
function scrollToSection(href: string): void {
  const targetId = href.replace("#", "");
  if (!targetId) {
    // Scroll to top for logo click
    window.scrollTo({ top: 0, behavior: "smooth" });
    return;
  }

  const target = document.getElementById(targetId);
  if (!target) return;

  const navbarHeight = getNavbarHeight();
  const targetPosition = target.getBoundingClientRect().top + window.scrollY - navbarHeight;

  window.scrollTo({
    top: targetPosition,
    behavior: "smooth",
  });
}

export function Navbar() {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const scrollProgress = useScrollProgress();
  const menuRef = useRef<HTMLDivElement>(null);
  const hamburgerRef = useRef<HTMLButtonElement>(null);

  // Lock body scroll when mobile menu is open
  useEffect(() => {
    if (mobileMenuOpen) {
      document.body.style.overflow = "hidden";
    } else {
      document.body.style.overflow = "";
    }
    return () => {
      document.body.style.overflow = "";
    };
  }, [mobileMenuOpen]);

  // Focus trap: cycle through interactive elements within the mobile menu
  useEffect(() => {
    if (!mobileMenuOpen || !menuRef.current) return;

    const menuElement = menuRef.current;

    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        setMobileMenuOpen(false);
        hamburgerRef.current?.focus();
        return;
      }

      if (e.key !== "Tab") return;

      const focusableElements = menuElement.querySelectorAll<HTMLElement>(
        'a[href], button, [tabindex]:not([tabindex="-1"])'
      );

      if (focusableElements.length === 0) return;

      const firstElement = focusableElements[0];
      const lastElement = focusableElements[focusableElements.length - 1];

      if (e.shiftKey) {
        // Shift+Tab: if on first element, wrap to last
        if (document.activeElement === firstElement) {
          e.preventDefault();
          lastElement.focus();
        }
      } else {
        // Tab: if on last element, wrap to first
        if (document.activeElement === lastElement) {
          e.preventDefault();
          firstElement.focus();
        }
      }
    };

    document.addEventListener("keydown", handleKeyDown);

    // Focus the first focusable element when menu opens
    const focusableElements = menuElement.querySelectorAll<HTMLElement>(
      'a[href], button, [tabindex]:not([tabindex="-1"])'
    );
    if (focusableElements.length > 0) {
      focusableElements[0].focus();
    }

    return () => {
      document.removeEventListener("keydown", handleKeyDown);
    };
  }, [mobileMenuOpen]);

  const handleLinkClick = useCallback(
    (e: React.MouseEvent<HTMLAnchorElement>, href: string) => {
      e.preventDefault();
      setMobileMenuOpen(false);
      // Small delay to allow menu close animation before scrolling
      setTimeout(() => {
        scrollToSection(href);
      }, 50);
    },
    []
  );

  const handleLogoClick = useCallback((e: React.MouseEvent<HTMLAnchorElement>) => {
    e.preventDefault();
    scrollToSection("");
  }, []);

  return (
    <>
      <nav
        className="fixed top-0 left-0 right-0 z-50 h-[60px] lg:h-[68px]"
        aria-label="Main navigation"
        style={{
          background: "rgba(3,5,12,0.85)",
          backdropFilter: "blur(24px)",
          WebkitBackdropFilter: "blur(24px)",
        }}
      >
        <div className="flex items-center justify-between h-full px-4 lg:px-6 max-w-[1536px] mx-auto">
          {/* Logo + Company Name — links to page top */}
          <a
            href="#"
            onClick={handleLogoClick}
            className="flex items-center gap-2 min-h-[44px] min-w-[44px]"
            aria-label="Guru Technology — go to top of page"
          >
            <span
              className="w-2 h-2 rounded-full pulse-dot"
              style={{ backgroundColor: "var(--color-green)" }}
              aria-hidden="true"
            />
            <span
              className="font-[var(--font-space-grotesk)] font-bold text-[18px] tracking-tight"
              style={{ color: "var(--color-text-primary)" }}
            >
              GURU
            </span>
            <span
              className="font-[var(--font-space-grotesk)] font-normal text-[18px] tracking-tight"
              style={{ color: "var(--color-text-secondary)" }}
            >
              TECHNOLOGY
            </span>
          </a>

          {/* Desktop Navigation Links — visible on lg+ (≥1024px) */}
          <div className="hidden lg:flex items-center gap-6">
            {navLinks.map((link) => (
              <a
                key={link.label}
                href={link.href}
                onClick={(e) => handleLinkClick(e, link.href)}
                className="group relative text-[14px] font-medium transition-colors duration-200"
                style={{ fontFamily: "var(--font-inter)", color: "var(--color-text-secondary)" }}
                onMouseEnter={(e) => (e.currentTarget.style.color = "var(--color-text-primary)")}
                onMouseLeave={(e) => (e.currentTarget.style.color = "var(--color-text-secondary)")}
              >
                {link.label}
                <span
                  className="absolute left-0 bottom-[-4px] h-[1px] w-0 transition-all duration-300 group-hover:w-full"
                  style={{ backgroundColor: "var(--color-cyan)" }}
                />
              </a>
            ))}
          </div>

          {/* Right Side: CTA + Hamburger */}
          <div className="flex items-center gap-3">
            {/* "Get in Touch" CTA — visible on lg+ (≥1024px), min 44×44px */}
            <a
              href="#contact"
              onClick={(e) => handleLinkClick(e, "#contact")}
              className="hidden lg:inline-flex items-center justify-center rounded-[8px] font-medium text-[14px] px-[22px] min-h-[44px] min-w-[44px] transition-colors duration-200 hover:opacity-90"
              style={{
                fontFamily: "var(--font-inter)",
                backgroundColor: "var(--color-cyan)",
                color: "var(--color-bg-deep)",
              }}
            >
              Get in Touch
            </a>

            {/* Hamburger Menu Button — visible below lg (<1024px), 44×44px touch target */}
            <button
              ref={hamburgerRef}
              type="button"
              className="lg:hidden flex flex-col items-center justify-center w-[44px] h-[44px] gap-[5px] relative z-[60]"
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              aria-label={mobileMenuOpen ? "Close navigation menu" : "Open navigation menu"}
              aria-expanded={mobileMenuOpen}
              aria-controls="mobile-menu"
            >
              <span
                className={`block w-5 h-[2px] transition-all duration-300 ${
                  mobileMenuOpen ? "rotate-45 translate-y-[7px]" : ""
                }`}
                style={{ backgroundColor: "var(--color-text-primary)" }}
              />
              <span
                className={`block w-5 h-[2px] transition-all duration-300 ${
                  mobileMenuOpen ? "opacity-0" : ""
                }`}
                style={{ backgroundColor: "var(--color-text-primary)" }}
              />
              <span
                className={`block w-5 h-[2px] transition-all duration-300 ${
                  mobileMenuOpen ? "-rotate-45 -translate-y-[7px]" : ""
                }`}
                style={{ backgroundColor: "var(--color-text-primary)" }}
              />
            </button>
          </div>
        </div>

        {/* Scroll Progress Bar */}
        <div
          className="absolute bottom-0 left-0 h-[1px]"
          style={{ width: `${scrollProgress * 100}%`, backgroundColor: "var(--color-cyan)" }}
          role="progressbar"
          aria-valuenow={Math.round(scrollProgress * 100)}
          aria-valuemin={0}
          aria-valuemax={100}
          aria-label="Page scroll progress"
        />
      </nav>

      {/* Mobile Menu Overlay */}
      <div
        id="mobile-menu"
        ref={menuRef}
        className={`fixed inset-0 z-[55] transition-opacity duration-300 lg:hidden ${
          mobileMenuOpen
            ? "opacity-100 pointer-events-auto"
            : "opacity-0 pointer-events-none"
        }`}
        style={{ background: "rgba(3,5,12,0.97)" }}
        aria-hidden={!mobileMenuOpen}
        role="dialog"
        aria-modal="true"
        aria-label="Mobile navigation menu"
      >
        <div
          className={`flex flex-col items-center justify-center h-full transition-transform duration-300 ${
            mobileMenuOpen ? "translate-x-0" : "translate-x-full"
          }`}
        >
          {/* Close Button */}
          <button
            type="button"
            className="absolute top-4 right-4 w-[44px] h-[44px] flex items-center justify-center"
            onClick={() => {
              setMobileMenuOpen(false);
              hamburgerRef.current?.focus();
            }}
            aria-label="Close navigation menu"
          >
            <svg
              width="24"
              height="24"
              viewBox="0 0 24 24"
              fill="none"
              strokeWidth="2"
              strokeLinecap="round"
              aria-hidden="true"
              style={{ stroke: "var(--color-text-primary)" }}
            >
              <line x1="4" y1="4" x2="20" y2="20" />
              <line x1="20" y1="4" x2="4" y2="20" />
            </svg>
          </button>

          {/* Mobile Navigation Links */}
          <nav className="flex flex-col items-center gap-2" aria-label="Mobile navigation">
            {navLinks.map((link) => (
              <a
                key={link.label}
                href={link.href}
                className="font-[var(--font-jetbrains-mono)] text-[24px] py-[12px] px-[16px] min-h-[44px] flex items-center transition-colors duration-200 outline-none focus-visible:ring-2 rounded"
                style={{ color: "var(--color-text-primary)" }}
                onClick={(e) => handleLinkClick(e, link.href)}
              >
                {link.label}
              </a>
            ))}
          </nav>

          {/* "Get in Touch" CTA in mobile menu */}
          <a
            href="#contact"
            className="mt-10 inline-flex items-center justify-center rounded-[8px] font-medium text-[16px] px-[32px] py-[14px] min-h-[44px] min-w-[44px] transition-colors duration-200 outline-none focus-visible:ring-2"
            style={{
              fontFamily: "var(--font-jetbrains-mono)",
              backgroundColor: "var(--color-cyan)",
              color: "var(--color-bg-deep)",
            }}
            onClick={(e) => handleLinkClick(e, "#contact")}
          >
            Get in Touch
          </a>
        </div>
      </div>
    </>
  );
}
