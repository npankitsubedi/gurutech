import { describe, it, expect, vi } from "vitest";
import { render, screen } from "@testing-library/react";
import { CTASection } from "@/components/cta/CTASection";

vi.mock("framer-motion", async () => {
  const actual = await vi.importActual("framer-motion");
  return { ...actual, useReducedMotion: () => false };
});

describe("CTASection", () => {
  it('renders headline "Ready to bring AI to your organization?"', () => {
    render(<CTASection />);
    expect(
      screen.getByText("Ready to bring AI to your organization?")
    ).toBeInTheDocument();
  });

  it('primary CTA "Start a Conversation" has filled style (background-color cyan)', () => {
    render(<CTASection />);
    const primaryCTA = screen.getByText("Start a Conversation");
    expect(primaryCTA).toHaveStyle({ backgroundColor: "var(--color-cyan)" });
  });

  it('secondary CTA "View Our Work" has outlined style (border with cyan, transparent background)', () => {
    render(<CTASection />);
    const secondaryCTA = screen.getByText("View Our Work");
    // The element has inline style with borderColor and transparent background
    const style = secondaryCTA.getAttribute("style") || "";
    expect(style).toContain("border-color");
    expect(style).toContain("transparent");
    // Also has a border class from Tailwind
    expect(secondaryCTA.className).toContain("border");
  });

  it("renders response-time statement", () => {
    render(<CTASection />);
    expect(
      screen.getByText(/responds within 24 hours/)
    ).toBeInTheDocument();
  });

  it('primary CTA links to mailto (href contains "mailto:")', () => {
    render(<CTASection />);
    const primaryCTA = screen.getByText("Start a Conversation").closest("a");
    expect(primaryCTA).toHaveAttribute("href", expect.stringContaining("mailto:"));
  });

  it("secondary CTA links to #case-studies", () => {
    render(<CTASection />);
    const secondaryCTA = screen.getByText("View Our Work").closest("a");
    expect(secondaryCTA).toHaveAttribute("href", "#case-studies");
  });

  it("section has id='contact'", () => {
    const { container } = render(<CTASection />);
    const section = container.querySelector("section#contact");
    expect(section).toBeInTheDocument();
  });
});
