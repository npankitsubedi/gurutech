"use client";

import { cn } from "@/lib/utils";

interface StatusBadgeProps {
  status: "ACTIVE" | "COMPLETED" | "ONGOING" | "DEPLOYED" | "ONLINE";
  withDot?: boolean;
}

const statusStyles: Record<
  StatusBadgeProps["status"],
  { bg: string; border: string; text: string; dotColor: string }
> = {
  ACTIVE: {
    bg: "rgba(0,229,122,0.1)",
    border: "rgba(0,229,122,0.3)",
    text: "#00E57A",
    dotColor: "#00E57A",
  },
  ONLINE: {
    bg: "rgba(0,229,122,0.1)",
    border: "rgba(0,229,122,0.3)",
    text: "#00E57A",
    dotColor: "#00E57A",
  },
  COMPLETED: {
    bg: "rgba(0,128,255,0.1)",
    border: "rgba(0,128,255,0.3)",
    text: "#0080FF",
    dotColor: "#0080FF",
  },
  DEPLOYED: {
    bg: "rgba(0,128,255,0.1)",
    border: "rgba(0,128,255,0.3)",
    text: "#0080FF",
    dotColor: "#0080FF",
  },
  ONGOING: {
    bg: "rgba(255,184,0,0.1)",
    border: "rgba(255,184,0,0.3)",
    text: "#FFB800",
    dotColor: "#FFB800",
  },
};

export function StatusBadge({ status, withDot = false }: StatusBadgeProps) {
  const styles = statusStyles[status];

  return (
    <span
      className={cn(
        "inline-flex items-center gap-[6px] rounded-full px-[10px] py-[3px] text-[11px] font-medium uppercase tracking-[0.06em]",
      )}
      style={{
        background: styles.bg,
        border: `1px solid ${styles.border}`,
        color: styles.text,
        fontFamily: "var(--font-jetbrains-mono)",
      }}
    >
      {withDot && (
        <span
          className="pulse-dot inline-block h-[6px] w-[6px] rounded-full"
          style={{ backgroundColor: styles.dotColor }}
        />
      )}
      {status}
    </span>
  );
}
