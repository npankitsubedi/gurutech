import { describe, it, expect, vi } from "vitest";
import { render, screen, fireEvent } from "@testing-library/react";
import { Footer } from "@/components/footer/Footer";

vi.mock("framer-motion", async () => {
  const actual = await vi.importActual("framer-motion");
  return { ...actual, useReducedMotion: () => false };
});

describe("Footer", () => {
  it("has a <footer> landmark element", () => {
    render(<Footer />);
    expect(screen.getByRole("contentinfo")).toBeInTheDocument();
  });

  it('has <nav aria-label="Footer navigation">', () => {
    render(<Footer />);
    expect(
      screen.getByRole("navigation", { name: "Footer navigation" })
    ).toBeInTheDocument();
  });

  it("renders email as mailto link", () => {
    render(<Footer />);
    const emailLink = screen.getByText("gurutechnology.ai@gmail.com");
    expect(emailLink.closest("a")).toHaveAttribute(
      "href",
      "mailto:gurutechnology.ai@gmail.com"
    );
  });

  it("renders phone as tel link", () => {
    render(<Footer />);
    const phoneLink = screen.getByText("+977-9848542617");
    expect(phoneLink.closest("a")).toHaveAttribute(
      "href",
      "tel:+977-9848542617"
    );
  });

  it("renders address as plain text (not a link)", () => {
    render(<Footer />);
    const address = screen.getByText("New Baneshwor, Kathmandu, Nepal");
    expect(address.tagName.toLowerCase()).toBe("span");
    expect(address.closest("a")).toBeNull();
  });

  it("renders all current navigation links", () => {
    render(<Footer />);
    const nav = screen.getByRole("navigation", { name: "Footer navigation" });
    const links = nav.querySelectorAll("a");
    const expectedLabels = [
      "Services",
      "Sectors",
      "Projects",
      "Research",
      "Insights",
      "About",
      "Contact",
    ];
    const linkTexts = Array.from(links).map((l) => l.textContent);
    expectedLabels.forEach((label) => {
      expect(linkTexts).toContain(label);
    });
  });

  it('renders at least 2 social media links with target="_blank"', () => {
    render(<Footer />);
    const allLinks = screen.getAllByRole("link");
    const externalSocialLinks = allLinks.filter(
      (link) => link.getAttribute("target") === "_blank"
    );
    expect(externalSocialLinks.length).toBeGreaterThanOrEqual(2);
  });

  it('renders copyright year and "Guru Technology Pvt. Ltd."', () => {
    render(<Footer />);
    const currentYear = new Date().getFullYear();
    expect(
      screen.getByText(new RegExp(`© ${currentYear}.*Guru Technology Pvt\\. Ltd\\.`))
    ).toBeInTheDocument();
  });

  it('renders registration number "192424/74/075"', () => {
    render(<Footer />);
    expect(screen.getByText(/192424\/74\/075/)).toBeInTheDocument();
  });

  it("mobile toggle: footer groups are collapsed by default (aria-expanded='false'), click toggles them", () => {
    render(<Footer />);
    // Find toggle buttons (visible on mobile)
    const toggleButtons = screen.getAllByRole("button");
    expect(toggleButtons.length).toBeGreaterThanOrEqual(1);

    // First toggle should be collapsed by default
    const firstToggle = toggleButtons[0];
    expect(firstToggle).toHaveAttribute("aria-expanded", "false");

    // Click to expand
    fireEvent.click(firstToggle);
    expect(firstToggle).toHaveAttribute("aria-expanded", "true");

    // Click to collapse again
    fireEvent.click(firstToggle);
    expect(firstToggle).toHaveAttribute("aria-expanded", "false");
  });
});
