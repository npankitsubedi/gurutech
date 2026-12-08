"use client";

import { useState, useEffect, useRef, useCallback } from "react";
import Link from "next/link";
import { X } from "lucide-react";
import { BrandWordmark } from "@/components/brand/BrandWordmark";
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
      setMobileMenuOpen(false);
      if (href.startsWith("#")) {
        e.preventDefault();
        setTimeout(() => {
          scrollToSection(href);
        }, 50);
      }
    },
    []
  );

  return (
    <>
      <nav
        className="fixed top-0 left-0 right-0 z-50 h-[60px] lg:h-[72px] border-b"
        aria-label="Main navigation"
        style={{
          background: "rgba(255, 255, 255, 0.92)",
          borderColor: "var(--color-border)",
          backdropFilter: "blur(20px)",
          WebkitBackdropFilter: "blur(20px)",
        }}
      >
        <div className="flex items-center justify-between h-full px-4 lg:px-6 max-w-[1536px] mx-auto">
          {/* Logo + Company Name — links to page top */}
          <Link
            href="/"
            className="flex max-w-[220px] items-center gap-3 min-h-[44px] min-w-[44px] overflow-hidden"
            aria-label="Guru Technology — go to top of page"
          >
            <BrandWordmark size="md" />
          </Link>

          {/* Desktop Navigation Links — visible on lg+ (≥1024px) */}
          <div className="hidden lg:flex items-center gap-6">
            {navLinks.map((link) => (
              <Link
                key={link.label}
                href={link.href}
                onClick={(e) => handleLinkClick(e, link.href)}
                className="group relative text-[14px] font-medium transition-colors duration-200"
                style={{ fontFamily: "var(--font-inter)", color: "var(--color-text-secondary)" }}
                onMouseEnter={(e) => (e.currentTarget.style.color = "var(--color-blue)")}
                onMouseLeave={(e) => (e.currentTarget.style.color = "var(--color-text-secondary)")}
              >
                {link.label}
                <span
                  className="absolute left-0 bottom-[-4px] h-[1px] w-0 transition-all duration-300 group-hover:w-full"
                  style={{ backgroundColor: "var(--color-cyan)" }}
                />
              </Link>
            ))}
          </div>

          {/* Right Side: CTA + Hamburger */}
          <div className="flex items-center gap-3">
            {/* "Get in Touch" CTA — visible on lg+ (≥1024px), min 44×44px */}
            <Link
              href="/contact"
              className="hidden lg:inline-flex items-center justify-center rounded-[8px] font-medium text-[14px] px-[22px] min-h-[44px] min-w-[44px] transition-colors duration-200 hover:opacity-90"
              style={{
                fontFamily: "var(--font-inter)",
                background: "linear-gradient(120deg, var(--color-blue) 0%, var(--color-red) 100%)",
                color: "#ffffff",
              }}
            >
              Get in Touch
            </Link>

            {/* Hamburger Menu Button — visible below lg (<1024px), 44×44px touch target */}
            <button
              ref={hamburgerRef}
              type="button"
              className="lg:hidden flex flex-col items-center justify-center w-[44px] h-[44px] gap-[5px] relative z-[60] rounded-[8px] border"
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              aria-label={mobileMenuOpen ? "Close navigation menu" : "Open navigation menu"}
              aria-expanded={mobileMenuOpen}
              aria-controls="mobile-menu"
              style={{ borderColor: "var(--color-border)", backgroundColor: "rgba(255,255,255,0.74)" }}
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
        style={{ background: "rgba(255,255,255,0.98)" }}
        aria-hidden={!mobileMenuOpen}
        inert={!mobileMenuOpen}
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
            className="absolute top-4 right-4 w-[44px] h-[44px] flex items-center justify-center rounded-[8px] border"
            onClick={() => {
              setMobileMenuOpen(false);
              hamburgerRef.current?.focus();
            }}
            aria-label="Close navigation menu"
            style={{ borderColor: "var(--color-border)", color: "var(--color-text-primary)" }}
          >
            <X size={22} aria-hidden="true" />
          </button>

          {/* Mobile Navigation Links */}
          <nav className="flex flex-col items-center gap-2" aria-label="Mobile navigation">
            {navLinks.map((link) => (
              <Link
                key={link.label}
                href={link.href}
                className="text-[24px] font-semibold py-[12px] px-[16px] min-h-[44px] flex items-center transition-colors duration-200 outline-none focus-visible:ring-2 rounded-[8px]"
                style={{ color: "var(--color-text-primary)" }}
                onClick={(e) => handleLinkClick(e, link.href)}
              >
                {link.label}
              </Link>
            ))}
          </nav>

          {/* "Get in Touch" CTA in mobile menu */}
          <Link
            href="/contact"
            className="mt-10 inline-flex items-center justify-center rounded-[8px] font-medium text-[16px] px-[32px] py-[14px] min-h-[44px] min-w-[44px] transition-colors duration-200 outline-none focus-visible:ring-2"
            style={{
              background: "var(--gradient-brand)",
              color: "#ffffff",
            }}
            onClick={() => setMobileMenuOpen(false)}
          >
            Get in Touch
          </Link>
        </div>
      </div>
    </>
  );
}
