import { describe, it, expect, vi } from "vitest";
import { render, screen } from "@testing-library/react";
import { HeroSection } from "@/components/hero/HeroSection";

// Mock framer-motion to control useReducedMotion
vi.mock("framer-motion", async () => {
  const actual = await vi.importActual("framer-motion");
  return {
    ...actual,
    useReducedMotion: () => false,
  };
});

describe("HeroSection", () => {
  it("renders a headline containing 'Guru Technology'", () => {
    render(<HeroSection />);
    const heading = screen.getByRole("heading", { level: 1 });
    expect(heading.textContent).toContain("Guru Technology");
  });

  it("headline has ≤12 words", () => {
    render(<HeroSection />);
    const heading = screen.getByRole("heading", { level: 1 });
    const wordCount = heading.textContent!.trim().split(/\s+/).length;
    expect(wordCount).toBeLessThanOrEqual(12);
  });

  it("renders a subheadline with ≤40 words", () => {
    render(<HeroSection />);
    const heading = screen.getByRole("heading", { level: 1 });
    // Subheadline is the next paragraph after the h1
    const paragraph = heading.parentElement!.querySelector("p");
    expect(paragraph).toBeInTheDocument();
    const wordCount = paragraph!.textContent!.trim().split(/\s+/).length;
    expect(wordCount).toBeLessThanOrEqual(40);
  });

  it("renders primary CTA 'Explore Our Services' linking to the services page", () => {
    render(<HeroSection />);
    const primaryCta = screen.getByText("Explore Our Services");
    expect(primaryCta).toBeInTheDocument();
    expect(primaryCta).toHaveAttribute("href", "/services");
  });

  it("renders secondary CTA 'View Our Results' linking to the projects page", () => {
    render(<HeroSection />);
    const secondaryCta = screen.getByText("View Our Results");
    expect(secondaryCta).toBeInTheDocument();
    expect(secondaryCta).toHaveAttribute("href", "/projects");
  });

  it("section has id='hero'", () => {
    render(<HeroSection />);
    const section = document.getElementById("hero");
    expect(section).toBeInTheDocument();
  });
});
