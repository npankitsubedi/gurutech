import { describe, it, expect, vi } from "vitest";
import { render, screen, fireEvent } from "@testing-library/react";
import { Navbar } from "@/components/navbar/Navbar";

// Mock useScrollProgress
vi.mock("@/hooks/useScrollProgress", () => ({
  useScrollProgress: () => 0,
}));

describe("Navbar", () => {
  it("renders all navigation links", () => {
    render(<Navbar />);
    const expectedLinks = ["Services", "Sectors", "Projects", "Insights", "About", "Contact"];
    expectedLinks.forEach((label) => {
      const elements = screen.getAllByText(label);
      expect(elements.length).toBeGreaterThan(0);
    });
  });

  it("renders the 'Get in Touch' CTA button", () => {
    render(<Navbar />);
    const ctaButtons = screen.getAllByText("Get in Touch");
    expect(ctaButtons.length).toBeGreaterThan(0);
  });

  it("renders the hamburger button with correct aria-label when closed", () => {
    render(<Navbar />);
    const hamburger = screen.getByLabelText("Open navigation menu");
    expect(hamburger).toBeInTheDocument();
    expect(hamburger).toHaveAttribute("aria-expanded", "false");
  });

  it("hamburger button has aria-expanded true when mobile menu is open", () => {
    render(<Navbar />);
    const hamburger = screen.getByLabelText("Open navigation menu");
    fireEvent.click(hamburger);
    // After opening, aria-label changes to "Close navigation menu"
    const closeButton = screen.getByLabelText("Close navigation menu", { selector: "button[aria-expanded]" });
    expect(closeButton).toHaveAttribute("aria-expanded", "true");
  });

  it("mobile menu becomes visible when hamburger is clicked", () => {
    render(<Navbar />);
    const mobileMenu = document.getElementById("mobile-menu");
    // Initially hidden
    expect(mobileMenu).toHaveAttribute("aria-hidden", "true");
    expect(mobileMenu).toHaveAttribute("inert");

    const hamburger = screen.getByLabelText("Open navigation menu");
    fireEvent.click(hamburger);

    // After click, menu is visible
    expect(mobileMenu).toHaveAttribute("aria-hidden", "false");
    expect(mobileMenu).not.toHaveAttribute("inert");
  });

  it("clicking a route nav link does not prevent default navigation", () => {
    render(<Navbar />);
    const servicesLinks = screen.getAllByText("Services");
    const desktopLink = servicesLinks[0];

    const clickEvent = new MouseEvent("click", { bubbles: true, cancelable: true });
    const prevented = !desktopLink.dispatchEvent(clickEvent);
    expect(prevented).toBe(false);
  });

  it("has a navigation landmark with correct aria-label", () => {
    render(<Navbar />);
    const nav = screen.getByRole("navigation", { name: "Main navigation" });
    expect(nav).toBeInTheDocument();
  });

  it("locks body scroll when mobile menu is open", () => {
    render(<Navbar />);
    const hamburger = screen.getByLabelText("Open navigation menu");
    fireEvent.click(hamburger);
    expect(document.body.style.overflow).toBe("hidden");
  });

  it("unlocks body scroll when mobile menu is closed", () => {
    render(<Navbar />);
    const hamburger = screen.getByLabelText("Open navigation menu");
    // Open
    fireEvent.click(hamburger);
    expect(document.body.style.overflow).toBe("hidden");
    // Close via the hamburger (now labeled "Close navigation menu")
    const closeHamburger = screen.getByLabelText("Close navigation menu", { selector: "button[aria-expanded]" });
    fireEvent.click(closeHamburger);
    expect(document.body.style.overflow).toBe("");
  });

  it("serves the brand logo directly from the public asset path", () => {
    render(<Navbar />);
    const logo = screen.getByRole("img", { name: "Guru Technology" });
    expect(logo).toHaveAttribute("src", "/guru-logo.png");
    expect(logo).toHaveAttribute("width", "328");
    expect(logo).toHaveAttribute("height", "135");
  });
});
