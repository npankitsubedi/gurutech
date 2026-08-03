interface SectionLabelProps {
  text: string;
}

export function SectionLabel({ text }: SectionLabelProps) {
  return (
    <span
      className="text-[11px] uppercase tracking-[0.14em] text-text-muted"
      style={{ fontFamily: "var(--font-jetbrains-mono)" }}
    >
      {text}
    </span>
  );
}
