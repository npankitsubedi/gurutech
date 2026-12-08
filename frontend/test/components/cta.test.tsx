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

  it('primary CTA "Start a Conversation" uses the light brand style', () => {
    render(<CTASection />);
    const primaryCTA = screen.getByText("Start a Conversation").closest("a");
    expect(primaryCTA).toHaveStyle({
      background: "#ffffff",
      color: "var(--color-blue)",
    });
  });

  it('secondary CTA "View Our Work" links to the projects page with an outlined style', () => {
    render(<CTASection />);
    const secondaryCTA = screen.getByText("View Our Work").closest("a");
    expect(secondaryCTA).toHaveAttribute("href", "/projects");
    const style = secondaryCTA.getAttribute("style") || "";
    expect(style).toContain("border-color");
    expect(style).toContain("rgba(255, 255, 255, 0.08)");
    expect(secondaryCTA.className).toContain("border");
  });

  it("renders response-time statement", () => {
    render(<CTASection />);
    expect(
      screen.getByText(/practical next step, delivery path, and timeline/)
    ).toBeInTheDocument();
  });

  it('primary CTA links to mailto (href contains "mailto:")', () => {
    render(<CTASection />);
    const primaryCTA = screen.getByText("Start a Conversation").closest("a");
    expect(primaryCTA).toHaveAttribute("href", expect.stringContaining("mailto:"));
  });

  it("secondary CTA links to the projects page", () => {
    render(<CTASection />);
    const secondaryCTA = screen.getByText("View Our Work").closest("a");
    expect(secondaryCTA).toHaveAttribute("href", "/projects");
  });

  it("section has id='contact'", () => {
    const { container } = render(<CTASection />);
    const section = container.querySelector("section#contact");
    expect(section).toBeInTheDocument();
  });
});
