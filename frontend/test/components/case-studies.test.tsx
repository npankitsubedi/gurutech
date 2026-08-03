import { describe, it, expect, vi } from "vitest";
import { render, screen } from "@testing-library/react";
import { CaseStudiesSection } from "@/components/case-studies/CaseStudiesSection";
import { caseStudies, truncateText } from "@/lib/data/case-studies";

// Mock framer-motion to control useReducedMotion
vi.mock("framer-motion", async () => {
  const actual = await vi.importActual("framer-motion");
  return { ...actual, useReducedMotion: () => false };
});

describe("CaseStudiesSection", () => {
  it("renders between 5 and 12 case studies (currently 8 cards)", () => {
    render(<CaseStudiesSection />);
    const articles = screen.getAllByRole("article");
    expect(articles.length).toBeGreaterThanOrEqual(5);
    expect(articles.length).toBeLessThanOrEqual(12);
    expect(articles).toHaveLength(8);
  });

  it("section headline 'Proven Results Across Sectors' contains 'Proven' and 'Results'", () => {
    render(<CaseStudiesSection />);
    const headline = screen.getByRole("heading", { level: 2 });
    expect(headline.textContent).toContain("Proven");
    expect(headline.textContent).toContain("Results");
  });

  it("case studies are in reverse chronological order (2026 first, 2019 last)", () => {
    render(<CaseStudiesSection />);
    const articles = screen.getAllByRole("article");

    // Extract client names from each article's h3 heading
    const renderedClients = articles.map((article) => {
      const heading = article.querySelector("h3");
      return heading?.textContent ?? "";
    });

    // Build expected order from data sorted by year descending
    const expectedClients = [...caseStudies]
      .sort((a, b) => b.year - a.year)
      .map((cs) => cs.client);

    expect(renderedClients).toEqual(expectedClients);
  });

  it("truncateText truncates correctly at 277 chars + '…'", () => {
    // Text shorter than or equal to 280 should not be truncated
    const shortText = "A".repeat(280);
    expect(truncateText(shortText)).toBe(shortText);

    // Text at exactly 281 should be truncated: slice(0, 277) + "…" (single unicode char)
    const longText = "B".repeat(281);
    const result = truncateText(longText);
    // Result is 277 content chars + 1 ellipsis char = 278 chars total
    expect(result.length).toBe(278);
    expect(result).toBe("B".repeat(277) + "…");
    // The truncated result must not exceed 280 characters
    expect(result.length).toBeLessThanOrEqual(280);

    // Text much longer should also truncate
    const veryLongText = "C".repeat(500);
    const result2 = truncateText(veryLongText);
    expect(result2.length).toBe(278);
    expect(result2.endsWith("…")).toBe(true);
    expect(result2).toBe("C".repeat(277) + "…");
  });

  it("external publication links have target='_blank' and rel='noopener noreferrer'", () => {
    render(<CaseStudiesSection />);

    // Two case studies have publicationUrl: ICIMOD (late-blight-forecasting) and Kathmandu University (vegetable-disease-detection)
    const externalLinks = screen.getAllByRole("link", {
      name: /opens in new tab/i,
    });
    expect(externalLinks.length).toBe(2);

    externalLinks.forEach((link) => {
      expect(link).toHaveAttribute("target", "_blank");
      expect(link).toHaveAttribute("rel", "noopener noreferrer");
    });
  });

  it("external links have accessible aria-label containing 'opens in new tab'", () => {
    render(<CaseStudiesSection />);

    const icimodLink = screen.getByRole("link", {
      name: /Read publication for ICIMOD.*opens in new tab/i,
    });
    const kuLink = screen.getByRole("link", {
      name: /Read publication for Kathmandu University.*opens in new tab/i,
    });

    expect(icimodLink).toBeInTheDocument();
    expect(kuLink).toBeInTheDocument();
  });

  it("section has id='case-studies'", () => {
    render(<CaseStudiesSection />);
    const section = document.getElementById("case-studies");
    expect(section).toBeInTheDocument();
  });

  it("each card shows client name, sector badge, and outcome", () => {
    render(<CaseStudiesSection />);
    const articles = screen.getAllByRole("article");

    caseStudies.forEach((study) => {
      // Client name should appear as h3 — use getAllByText for duplicate clients
      const clientElements = screen.getAllByText(study.client);
      expect(clientElements.length).toBeGreaterThanOrEqual(1);

      // Sector badge — getAllByText since some sectors repeat
      const sectorBadges = screen.getAllByText(study.sector);
      expect(sectorBadges.length).toBeGreaterThanOrEqual(1);

      // Outcome text should be present
      expect(screen.getByText(study.outcome)).toBeInTheDocument();
    });

    // Total articles match data count
    expect(articles).toHaveLength(caseStudies.length);
  });
});
