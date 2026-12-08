import { describe, it, expect, vi } from "vitest";
import { render, screen, fireEvent, within } from "@testing-library/react";
import { TrustSection } from "@/components/trust/TrustSection";

vi.mock("framer-motion", async () => {
  const actual = await vi.importActual("framer-motion");
  return { ...actual, useReducedMotion: () => false };
});

describe("TrustSection", () => {
  it("renders at least 4 partner logos or names (ICIMOD, FAO Nepal, Bedkot Municipality, Kathmandu University)", () => {
    render(<TrustSection />);
    const partnerNames = ["ICIMOD", "FAO Nepal", "Bedkot Municipality", "Kathmandu University"];
    const foundPartners = partnerNames.filter((name) => {
      const img = screen.queryByAltText(`${name} logo`);
      const text = screen.queryAllByText(name);
      return img || text.length > 0;
    });
    expect(foundPartners.length).toBeGreaterThanOrEqual(4);
  });

  it("international partners are visually differentiated with separate 'International Partners' heading", () => {
    render(<TrustSection />);
    expect(screen.getByText("International Partners")).toBeInTheDocument();
  });

  it("renders at least 2 testimonials with quote text, attribution, and organization", () => {
    render(<TrustSection />);
    const quotes = screen.getAllByRole("blockquote");
    expect(quotes.length).toBeGreaterThanOrEqual(2);

    const firstTestimonial = within(quotes[0].parentElement as HTMLElement);
    expect(firstTestimonial.getByText("Program Coordinator")).toBeInTheDocument();
    expect(firstTestimonial.getByText("ICIMOD")).toBeInTheDocument();

    const secondTestimonial = within(quotes[1].parentElement as HTMLElement);
    expect(secondTestimonial.getByText("Administrative Officer")).toBeInTheDocument();
    expect(secondTestimonial.getByText("FAO Nepal")).toBeInTheDocument();
  });

  it("renders at least 3 trust indicators with labels", () => {
    render(<TrustSection />);
    const indicatorLabels = [
      "Research-Led Development",
      "Field-Validated Deployments",
      "International Partnerships",
      "Community Impact Focus",
    ];
    const found = indicatorLabels.filter((label) => screen.queryByText(label));
    expect(found.length).toBeGreaterThanOrEqual(3);
  });

  it("trust indicators show description on hover/focus", () => {
    render(<TrustSection />);
    const button = screen.getByText("Research-Led Development").closest("button")!;

    // Fire pointerEnter to trigger tooltip
    fireEvent.pointerEnter(button.parentElement!);

    expect(screen.getByRole("tooltip")).toBeInTheDocument();
    expect(
      screen.getByText(
        /Every solution is grounded in peer-reviewed research/
      )
    ).toBeInTheDocument();
  });

  it("trust indicators show description on focus", () => {
    render(<TrustSection />);
    const button = screen.getByText("Field-Validated Deployments").closest("button")!;

    // Fire focus to trigger tooltip
    fireEvent.focus(button.parentElement!);

    expect(screen.getByRole("tooltip")).toBeInTheDocument();
    expect(
      screen.getByText(
        /Our systems are tested in real conditions/
      )
    ).toBeInTheDocument();
  });

  it("section has id='trust'", () => {
    const { container } = render(<TrustSection />);
    const section = container.querySelector("section#trust");
    expect(section).toBeInTheDocument();
  });
});
