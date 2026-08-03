import { describe, it, expect, vi } from "vitest";
import { render, screen, within } from "@testing-library/react";

vi.mock("framer-motion", async () => {
  const actual = await vi.importActual("framer-motion");
  return { ...actual, useReducedMotion: () => false };
});

vi.mock("@/hooks/useInView", () => ({
  useInView: () => ({ ref: { current: null }, inView: true }),
}));

import { TechnologySection } from "@/components/technology/TechnologySection";
import { techCategories, pipelineStages } from "@/lib/data/technology";

describe("TechnologySection", () => {
  it("renders the section with id='technology'", () => {
    const { container } = render(<TechnologySection />);
    const section = container.querySelector("section#technology");
    expect(section).toBeInTheDocument();
  });

  it("renders ≥5 tech category headings", () => {
    render(<TechnologySection />);
    const expectedCategories = [
      "Deep Learning Frameworks",
      "Computer Vision",
      "NLP & LLMs",
      "Edge AI",
      "Data Engineering",
      "Cybersecurity & Infrastructure",
    ];
    expectedCategories.forEach((name) => {
      expect(screen.getByText(name)).toBeInTheDocument();
    });
    // Verify we have at least 5 categories
    expect(techCategories.length).toBeGreaterThanOrEqual(5);
  });

  it("each category has methodologies listed", () => {
    render(<TechnologySection />);
    techCategories.forEach((category) => {
      category.methodologies.forEach((methodology) => {
        expect(screen.getByText(methodology)).toBeInTheDocument();
      });
    });
  });

  it("all categories have visible labels as h3 elements", () => {
    const { container } = render(<TechnologySection />);
    // The component renders category names as h3 elements
    const h3Elements = container.querySelectorAll("h3");
    const h3Texts = Array.from(h3Elements).map((el) => el.textContent);
    techCategories.forEach((category) => {
      expect(h3Texts).toContain(category.name);
    });
  });

  it("renders ≥4 pipeline stages", () => {
    render(<TechnologySection />);
    expect(pipelineStages.length).toBeGreaterThanOrEqual(4);
    const expectedStages = [
      "Data Collection",
      "Model Development",
      "Deployment",
      "Monitoring",
    ];
    expectedStages.forEach((label) => {
      expect(screen.getByText(label)).toBeInTheDocument();
    });
  });

  it("pipeline stages appear in sequential order in the DOM", () => {
    const { container } = render(<TechnologySection />);
    const pipelineList = container.querySelector(
      '[aria-label="AI Pipeline stages"]'
    );
    expect(pipelineList).toBeInTheDocument();
    const listItems = within(pipelineList as HTMLElement).getAllByRole(
      "listitem"
    );
    const stageLabels = listItems.map((item) => {
      // Each stage has its label in an h4 element
      const h4 = item.querySelector("h4");
      return h4?.textContent;
    });
    expect(stageLabels).toEqual([
      "Data Collection",
      "Model Development",
      "Deployment",
      "Monitoring",
    ]);
  });

  it("renders the main content successfully (happy path — fallback not triggered)", () => {
    render(<TechnologySection />);
    // If main content renders, we should see the full heading and pipeline
    expect(
      screen.getByText("Technical Capabilities & AI Pipeline")
    ).toBeInTheDocument();
    expect(screen.getByText("End-to-End AI Pipeline")).toBeInTheDocument();
    // All categories and stages are present
    expect(screen.getByText("Deep Learning Frameworks")).toBeInTheDocument();
    expect(screen.getByText("Data Collection")).toBeInTheDocument();
  });
});
