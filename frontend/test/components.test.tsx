import { describe, it, expect } from "vitest";
import { render, screen } from "@testing-library/react";
import { SectionLabel } from "@/components/ui/SectionLabel";
import { StatusBadge } from "@/components/ui/StatusBadge";

describe("SectionLabel", () => {
  it("renders the correct text content", () => {
    render(<SectionLabel text="TEST LABEL" />);
    expect(screen.getByText("TEST LABEL")).toBeInTheDocument();
  });

  it("applies uppercase styling via class", () => {
    render(<SectionLabel text="TEST LABEL" />);
    const el = screen.getByText("TEST LABEL");
    expect(el).toHaveClass("uppercase");
  });

  it("uses mono font and muted text color", () => {
    render(<SectionLabel text="WHAT WE SOLVE" />);
    const el = screen.getByText("WHAT WE SOLVE");
    expect(el).toHaveClass("text-text-muted");
    expect(el).toHaveStyle({ fontFamily: "var(--font-jetbrains-mono)" });
  });
});

describe("StatusBadge", () => {
  const statuses = [
    "ACTIVE",
    "COMPLETED",
    "ONGOING",
    "DEPLOYED",
    "ONLINE",
  ] as const;

  it.each(statuses)("renders '%s' status text", (status) => {
    render(<StatusBadge status={status} />);
    expect(screen.getByText(status)).toBeInTheDocument();
  });

  it("renders a dot element when withDot is true", () => {
    const { container } = render(
      <StatusBadge status="ACTIVE" withDot={true} />
    );
    const dot = container.querySelector(".pulse-dot");
    expect(dot).toBeInTheDocument();
  });

  it("does not render a dot element when withDot is false", () => {
    const { container } = render(
      <StatusBadge status="ACTIVE" withDot={false} />
    );
    const dot = container.querySelector(".pulse-dot");
    expect(dot).not.toBeInTheDocument();
  });

  it("applies green color for ACTIVE status", () => {
    render(<StatusBadge status="ACTIVE" />);
    const el = screen.getByText("ACTIVE");
    expect(el).toHaveStyle({ color: "#00E57A" });
  });

  it("applies blue color for COMPLETED status", () => {
    render(<StatusBadge status="COMPLETED" />);
    const el = screen.getByText("COMPLETED");
    expect(el).toHaveStyle({ color: "#0080FF" });
  });

  it("applies amber color for ONGOING status", () => {
    render(<StatusBadge status="ONGOING" />);
    const el = screen.getByText("ONGOING");
    expect(el).toHaveStyle({ color: "#FFB800" });
  });
});
