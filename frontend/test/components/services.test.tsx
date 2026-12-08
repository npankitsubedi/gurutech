import { render, screen, fireEvent } from "@testing-library/react";
import { describe, it, expect, vi } from "vitest";
import { ServicesSection } from "@/components/services/ServicesSection";

vi.mock("framer-motion", async () => {
  const actual = await vi.importActual("framer-motion");
  return { ...actual, useReducedMotion: () => false };
});

vi.mock("@/hooks/useInView", () => ({
  useInView: () => ({ ref: { current: null }, inView: true }),
}));

describe("ServicesSection", () => {
  it("renders all 6 service cards with correct titles", () => {
    render(<ServicesSection />);

    const expectedTitles = [
      "AI Strategy & Consulting",
      "Custom AI Development",
      "Computer Vision Solutions",
      "AI Training & Education",
      "Smart Systems & IoT",
      "Data Analytics",
    ];

    expectedTitles.forEach((title) => {
      expect(screen.getByRole("article", { name: title })).toBeInTheDocument();
    });
  });

  it("displays a description for each service card", () => {
    render(<ServicesSection />);

    // Check at least one card's description text
    expect(
      screen.getByText(
        "We guide organizations through AI adoption with tailored roadmaps aligned to business goals and sector needs."
      )
    ).toBeInTheDocument();
  });

  it("displays 3-5 deliverables per card", () => {
    render(<ServicesSection />);

    // Each card has a deliverables list
    const deliverablesLists = screen.getAllByRole("list", {
      name: "Deliverables",
    });
    expect(deliverablesLists.length).toBe(6);

    deliverablesLists.forEach((list) => {
      const items = list.querySelectorAll("li");
      expect(items.length).toBeGreaterThanOrEqual(3);
      expect(items.length).toBeLessThanOrEqual(5);
    });
  });

  it("shows methodology and differentiators on focus", () => {
    render(<ServicesSection />);

    const firstCard = screen.getByRole("article", {
      name: "AI Strategy & Consulting",
    });
    fireEvent.focus(firstCard);

    // Methodology heading should be in the DOM (shown on mobile always and desktop on focus)
    const methodologyHeadings = screen.getAllByText("Methodology");
    expect(methodologyHeadings.length).toBeGreaterThan(0);

    const differentiatorHeadings = screen.getAllByText("What Sets Us Apart");
    expect(differentiatorHeadings.length).toBeGreaterThan(0);
  });

  it('has section with id="services"', () => {
    render(<ServicesSection />);

    const section = document.getElementById("services");
    expect(section).toBeInTheDocument();
    expect(section?.tagName.toLowerCase()).toBe("section");
  });

  it("renders the current section headline", () => {
    render(<ServicesSection />);

    expect(
      screen.getByRole("heading", {
        name: "End-to-end AI solutions for critical decisions.",
        level: 2,
      })
    ).toBeInTheDocument();
  });

  it("grid container has responsive classes", () => {
    render(<ServicesSection />);

    // The grid container wraps the service cards
    const gridContainer = document.querySelector(".grid");
    expect(gridContainer).toBeInTheDocument();
    expect(gridContainer?.classList.contains("grid-cols-1")).toBe(true);
    expect(gridContainer?.classList.contains("md:grid-cols-2")).toBe(true);
    expect(gridContainer?.classList.contains("xl:grid-cols-3")).toBe(true);
  });
});
