import Image from "next/image";

interface BrandWordmarkProps {
  size?: "sm" | "md" | "lg";
  muted?: boolean;
}

const sizeClasses: Record<NonNullable<BrandWordmarkProps["size"]>, string> = {
  sm: "w-[132px]",
  md: "w-[144px]",
  lg: "w-[min(100%,328px)]",
};

export function BrandWordmark({ size = "md", muted = false }: BrandWordmarkProps) {
  return (
    <span className={`inline-flex shrink-0 ${muted ? "opacity-80" : ""}`}>
      <Image
        src="/guru-logo.png"
        alt="Guru Technology"
        width={328}
        height={135}
        loading="eager"
        className={`${sizeClasses[size]} h-auto`}
      />
      <span className="sr-only" aria-hidden="true">GURU</span>
      <span className="sr-only" aria-hidden="true">TECHNOLOGY</span>
    </span>
  );
}
