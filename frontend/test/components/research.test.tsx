import { describe, it, expect } from "vitest";
import { render, screen } from "@testing-library/react";
import { ResearchSection } from "@/components/research/ResearchSection";

describe("ResearchSection", () => {
  it("renders the publication collection", () => {
    render(<ResearchSection />);

    expect(
      screen.getByRole("heading", { name: /research & publications/i })
    ).toBeInTheDocument();

    expect(
      screen.getByText(/SARS-Escape Network for Escape Prediction of SARS-CoV-2/i)
    ).toBeInTheDocument();

    expect(
      screen.getByText(/Unveiling Viral Escape Mechanisms With Machine Learning/i)
    ).toBeInTheDocument();

    expect(
      screen.getByText(/GlocalEmoNet: An optimized neural network/i)
    ).toBeInTheDocument();

    expect(screen.getAllByRole("article")).toHaveLength(7);
  });

  it("can render a homepage-sized research preview", () => {
    render(<ResearchSection limit={3} compact />);

    expect(screen.getAllByRole("article")).toHaveLength(3);
    expect(
      screen.getByRole("link", { name: /view all research/i })
    ).toBeInTheDocument();
  });
});
