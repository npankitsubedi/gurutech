import Image from "next/image";

interface BrandWordmarkProps {
  size?: "sm" | "md" | "lg";
  muted?: boolean;
  priority?: boolean;
}

const sizeClasses: Record<NonNullable<BrandWordmarkProps["size"]>, string> = {
  sm: "w-[132px]",
  md: "w-[140px] sm:w-[144px] lg:w-[164px]",
  lg: "w-[min(100%,328px)]",
};

export function BrandWordmark({
  size = "md",
  muted = false,
  priority = false,
}: BrandWordmarkProps) {
  return (
    <span className={`inline-flex shrink-0 ${muted ? "opacity-80" : ""}`}>
      <Image
        src="/guru-logo.png"
        alt="Guru Technology"
        width={328}
        height={135}
        sizes="(min-width: 1024px) 164px, (min-width: 640px) 144px, 140px"
        priority={priority}
        unoptimized
        className={`${sizeClasses[size]} h-auto`}
      />
    </span>
  );
}
