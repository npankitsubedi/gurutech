"use client";

import { useState } from "react";
import { motion, useReducedMotion } from "framer-motion";
import { companyInfo } from "@/lib/data/about";
import { navLinks } from "@/lib/data/navigation";

interface FooterGroupProps {
  title: string;
  children: React.ReactNode;
  defaultOpen?: boolean;
}

function FooterGroup({ title, children, defaultOpen = false }: FooterGroupProps) {
  const [isOpen, setIsOpen] = useState(defaultOpen);

  return (
    <div className="border-b border-[var(--color-border)] md:border-b-0">
      <button
        type="button"
        className="flex w-full items-center justify-between py-3 md:hidden"
        onClick={() => setIsOpen(!isOpen)}
        aria-expanded={isOpen}
      >
        <span
          className="text-[12px] uppercase tracking-[0.14em] text-[var(--color-text-secondary)]"
          style={{ fontFamily: "var(--font-jetbrains-mono)" }}
        >
          {title}
        </span>
        <svg
          className={`h-4 w-4 text-[var(--color-text-muted)] transition-transform duration-200 ${
            isOpen ? "rotate-180" : ""
          }`}
          fill="none"
          stroke="currentColor"
          viewBox="0 0 24 24"
          aria-hidden="true"
        >
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 9l-7 7-7-7" />
        </svg>
      </button>
      {/* Desktop: always visible heading */}
      <h2
        className="hidden md:block text-[12px] uppercase tracking-[0.14em] text-[var(--color-text-secondary)] mb-4"
        style={{ fontFamily: "var(--font-jetbrains-mono)" }}
      >
        {title}
      </h2>
      {/* Content: collapsed on mobile, always visible on desktop */}
      <div className={`${isOpen ? "block" : "hidden"} pb-4 md:block md:pb-0`}>
        {children}
      </div>
    </div>
  );
}

const socialLinks = [
  {
    name: "LinkedIn",
    href: "https://www.linkedin.com/company/guru-technology",
    icon: (
      <svg className="h-5 w-5" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
        <path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 01-2.063-2.065 2.064 2.064 0 112.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z" />
      </svg>
    ),
  },
  {
    name: "GitHub",
    href: "https://github.com/guru-technology",
    icon: (
      <svg className="h-5 w-5" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
        <path
          fillRule="evenodd"
          d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.531 1.032 1.531 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0112 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0022 12.017C22 6.484 17.522 2 12 2z"
          clipRule="evenodd"
        />
      </svg>
    ),
  },
  {
    name: "Twitter",
    href: "https://twitter.com/gurutechnology",
    icon: (
      <svg className="h-5 w-5" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
        <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z" />
      </svg>
    ),
  },
];

export function Footer() {
  const currentYear = new Date().getFullYear();
  const prefersReducedMotion = useReducedMotion();

  const containerVariants = {
    hidden: { opacity: prefersReducedMotion ? 1 : 0, y: prefersReducedMotion ? 0 : 20 },
    visible: {
      opacity: 1,
      y: 0,
      transition: prefersReducedMotion
        ? { duration: 0 }
        : { duration: 0.6, ease: [0.25, 0.46, 0.45, 0.94] as const },
    },
  };

  return (
    <footer
      className="w-full"
      style={{
        background: "var(--color-bg-deep)",
        borderTop: "1px solid var(--color-border)",
      }}
    >
      <motion.div
        variants={containerVariants}
        initial="hidden"
        whileInView="visible"
        viewport={{ once: true, margin: "-80px" }}
        className="mx-auto max-w-[1536px] px-4 py-12 lg:px-8 lg:py-16"
      >
        {/* Main grid: 1 column on mobile, multi-column on desktop */}
        <div className="grid grid-cols-1 gap-8 md:grid-cols-3 lg:grid-cols-4">
          {/* Quick Links */}
          <FooterGroup title="Quick Links">
            <nav aria-label="Footer navigation">
              <ul className="space-y-2.5">
                {navLinks.map((link) => (
                  <li key={link.href}>
                    <a
                      href={link.href}
                      className="text-[14px] text-[var(--color-text-muted)] transition-colors duration-200 hover:text-[var(--color-text-primary)]"
                      style={{ fontFamily: "var(--font-inter)" }}
                    >
                      {link.label}
                    </a>
                  </li>
                ))}
              </ul>
            </nav>
          </FooterGroup>

          {/* Contact */}
          <FooterGroup title="Contact">
            <ul className="space-y-2.5">
              <li>
                <a
                  href={`mailto:${companyInfo.email}`}
                  className="text-[14px] text-[var(--color-text-muted)] transition-colors duration-200 hover:text-[var(--color-text-primary)]"
                  style={{ fontFamily: "var(--font-inter)" }}
                >
                  {companyInfo.email}
                </a>
              </li>
              <li>
                <a
                  href={`tel:${companyInfo.phone[0]}`}
                  className="text-[14px] text-[var(--color-text-muted)] transition-colors duration-200 hover:text-[var(--color-text-primary)]"
                  style={{ fontFamily: "var(--font-inter)" }}
                >
                  {companyInfo.phone[0]}
                </a>
              </li>
              <li>
                <span
                  className="text-[14px] text-[var(--color-text-muted)]"
                  style={{ fontFamily: "var(--font-inter)" }}
                >
                  {companyInfo.address}
                </span>
              </li>
            </ul>
          </FooterGroup>

          {/* Social */}
          <FooterGroup title="Social">
            <ul className="space-y-2.5">
              {socialLinks.map((social) => (
                <li key={social.name}>
                  <a
                    href={social.href}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-2 text-[14px] text-[var(--color-text-muted)] transition-colors duration-200 hover:text-[var(--color-text-primary)]"
                    style={{ fontFamily: "var(--font-inter)" }}
                  >
                    {social.icon}
                    <span>{social.name}</span>
                  </a>
                </li>
              ))}
            </ul>
          </FooterGroup>

          {/* Company Info (desktop only - brand block) */}
          <div className="hidden lg:block">
            <div className="flex items-center gap-2 mb-3">
              <span className="font-bold text-[var(--color-text-primary)] text-[18px] tracking-tight">
                GURU
              </span>
              <span className="font-normal text-[var(--color-text-secondary)] text-[18px] tracking-tight">
                TECHNOLOGY
              </span>
            </div>
            <p
              className="text-[14px] text-[var(--color-text-secondary)] leading-relaxed"
              style={{ fontFamily: "var(--font-inter)" }}
            >
              AI solutions for government, agriculture, healthcare, and enterprise sectors across Nepal and beyond.
            </p>
          </div>
        </div>
      </motion.div>

      {/* Bottom Bar */}
      <div
        className="w-full"
        style={{ borderTop: "1px solid var(--color-border)" }}
      >
        <div className="mx-auto max-w-[1536px] px-4 py-5 lg:px-8">
          <p
            className="text-center text-[12px] text-[var(--color-text-muted)]"
            style={{ fontFamily: "var(--font-inter)" }}
          >
            © {currentYear} {companyInfo.legalName} · Reg. No. {companyInfo.registrationNumber} · All Rights Reserved
          </p>
        </div>
      </div>
    </footer>
  );
}
