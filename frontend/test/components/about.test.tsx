import { describe, it, expect, vi } from "vitest";
import { render, screen, fireEvent } from "@testing-library/react";
import { AboutSection } from "@/components/about/AboutSection";

vi.mock("framer-motion", async () => {
  const actual = await vi.importActual("framer-motion");
  return { ...actual, useReducedMotion: () => false };
});

describe("AboutSection", () => {
  it("renders the company overview text containing 'Founded in 2018'", () => {
    render(<AboutSection />);
    const elements = screen.getAllByText(/Founded in 2018/);
    expect(elements.length).toBeGreaterThanOrEqual(1);
    // The overview paragraph should contain the full company description
    expect(elements[0].textContent).toContain("Kathmandu-based AI services");
  });

  it("renders the dynamically calculated years of experience", () => {
    render(<AboutSection />);
    const expectedYears = new Date().getFullYear() - 2018;
    expect(
      screen.getByText(new RegExp(`${expectedYears} years`))
    ).toBeInTheDocument();
  });

  it("renders founder name 'Dr. Yagya Raj Pandeya'", () => {
    render(<AboutSection />);
    expect(screen.getByText("Dr. Yagya Raj Pandeya")).toBeInTheDocument();
  });

  it("renders founder qualification 'PhD'", () => {
    render(<AboutSection />);
    expect(screen.getByText(/PhD/)).toBeInTheDocument();
  });

  it("renders founder research domains", () => {
    render(<AboutSection />);
    expect(screen.getByText("Computer Vision")).toBeInTheDocument();
    expect(screen.getByText("Deep Learning")).toBeInTheDocument();
    expect(screen.getByText("Music Emotion Analysis")).toBeInTheDocument();
    expect(
      screen.getByText("Applied AI for Social Impact")
    ).toBeInTheDocument();
  });

  it("renders at least 3 partnerships", () => {
    render(<AboutSection />);
    const partnerNames = ["ICIMOD", "FAO Nepal", "Bedkot Municipality", "Kathmandu University"];
    const foundPartners = partnerNames.filter((name) => {
      const img = screen.queryByAltText(`${name} logo`);
      const text = screen.queryByText(name);
      return img || text;
    });
    expect(foundPartners.length).toBeGreaterThanOrEqual(3);
  });

  it("displays partner name as text when logo fails to load", () => {
    render(<AboutSection />);
    const img = screen.getByAltText("ICIMOD logo");
    fireEvent.error(img);
    expect(screen.getByText("ICIMOD")).toBeInTheDocument();
  });

  it("renders at least 3 credibility metrics with numeric values", () => {
    render(<AboutSection />);
    const metricValues = [52, 6, 30, 9, 4];
    const foundMetrics = metricValues.filter((value) =>
      screen.queryByText(String(value))
    );
    expect(foundMetrics.length).toBeGreaterThanOrEqual(3);
  });

  it("section has id='about'", () => {
    const { container } = render(<AboutSection />);
    const section = container.querySelector("section#about");
    expect(section).toBeInTheDocument();
  });

  it("uses responsive grid layout classes", () => {
    const { container } = render(<AboutSection />);
    const grid = container.querySelector(".grid.grid-cols-1.lg\\:grid-cols-2");
    expect(grid).toBeInTheDocument();
  });
});
