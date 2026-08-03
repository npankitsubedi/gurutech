import { describe, it, expect, vi } from "vitest";
import { render, screen, fireEvent } from "@testing-library/react";
import { SectorsSection } from "@/components/sectors/SectorsSection";

// Mock framer-motion to control useReducedMotion
vi.mock("framer-motion", async () => {
  const actual = await vi.importActual("framer-motion");
  return { ...actual, useReducedMotion: () => false };
});

describe("SectorsSection", () => {
  it("renders exactly 6 sector cards with correct names", () => {
    render(<SectorsSection />);
    const expectedNames = [
      "Government & Public Sector",
      "Agriculture & Food Security",
      "Healthcare",
      "Education",
      "Enterprise & Manufacturing",
      "Environment & Wildlife",
    ];
    expectedNames.forEach((name) => {
      expect(screen.getByText(name)).toBeInTheDocument();
    });
    // Verify exactly 6 by checking heading count within cards
    const headings = screen.getAllByRole("heading", { level: 3 });
    expect(headings).toHaveLength(6);
  });

  it("shows 5 Active status indicators and 1 Emerging", () => {
    render(<SectorsSection />);
    const activeIndicators = screen.getAllByText("Active");
    const emergingIndicators = screen.getAllByText("Emerging");
    expect(activeIndicators).toHaveLength(5);
    expect(emergingIndicators).toHaveLength(1);
  });

  it("clicking a sector card toggles expanded state (aria-expanded)", () => {
    render(<SectorsSection />);

    // Find the button for "Government & Public Sector"
    const buttons = screen.getAllByRole("button", { expanded: false });
    const govButton = buttons.find((btn) =>
      btn.textContent?.includes("Government & Public Sector")
    );
    expect(govButton).toBeDefined();
    expect(govButton).toHaveAttribute("aria-expanded", "false");

    // Click to expand
    fireEvent.click(govButton!);
    expect(govButton).toHaveAttribute("aria-expanded", "true");
  });

  it("expanded state shows project list with project names and years", () => {
    render(<SectorsSection />);

    const buttons = screen.getAllByRole("button");
    const govButton = buttons.find((btn) =>
      btn.textContent?.includes("Government & Public Sector")
    );

    fireEvent.click(govButton!);

    // The expanded region should contain the project list
    const region = document.getElementById("sector-content-government-public-sector");
    expect(region).toBeInTheDocument();
    expect(region!.textContent).toContain("Analytical Digital Profile Solution (ADPS)");
    expect(region!.textContent).toContain("2019");
  });

  it("clicking again collapses the card (aria-expanded back to false)", () => {
    render(<SectorsSection />);

    const buttons = screen.getAllByRole("button");
    const govButton = buttons.find((btn) =>
      btn.textContent?.includes("Government & Public Sector")
    );

    // Expand
    fireEvent.click(govButton!);
    expect(govButton).toHaveAttribute("aria-expanded", "true");

    // Collapse
    fireEvent.click(govButton!);
    expect(govButton).toHaveAttribute("aria-expanded", "false");
  });

  it("Healthcare sector (Emerging) shows graceful message when no projects", () => {
    render(<SectorsSection />);

    const buttons = screen.getAllByRole("button");
    const healthcareButton = buttons.find((btn) =>
      btn.textContent?.includes("Healthcare")
    );

    fireEvent.click(healthcareButton!);

    expect(
      screen.getByText(
        "No completed projects yet — actively exploring opportunities in this sector."
      )
    ).toBeInTheDocument();
  });

  it("renders section headline 'Multi-Sector AI Expertise'", () => {
    render(<SectorsSection />);
    expect(screen.getByText("Multi-Sector AI Expertise")).toBeInTheDocument();
  });

  it("section has id='sectors'", () => {
    render(<SectorsSection />);
    const section = document.getElementById("sectors");
    expect(section).toBeInTheDocument();
  });
});
