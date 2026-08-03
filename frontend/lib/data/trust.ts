export interface Testimonial {
  quote: string;
  attribution: string;
  organization: string;
}

export interface TrustIndicator {
  label: string;
  description: string;
}

export interface TrustPartner {
  name: string;
  logoUrl?: string;
  international: boolean;
}

export const trustPartners: TrustPartner[] = [
  {
    name: "ICIMOD",
    logoUrl: "/partners/icimod.png",
    international: true,
  },
  {
    name: "FAO Nepal",
    logoUrl: "/partners/fao.png",
    international: true,
  },
  {
    name: "Bedkot Municipality",
    logoUrl: "/partners/bedkot.png",
    international: false,
  },
  {
    name: "Kathmandu University",
    logoUrl: "/partners/ku.png",
    international: false,
  },
];

export const testimonials: Testimonial[] = [
  {
    quote:
      "Guru Technology delivered a forecasting system that our farmers actually use daily. Their team understood agriculture challenges and built practical AI tools for the field.",
    attribution: "Program Coordinator",
    organization: "ICIMOD",
  },
  {
    quote:
      "The AI training program transformed how our staff approach administrative tasks. The workshop was structured, progressive, and immediately applicable to our workflows.",
    attribution: "Administrative Officer",
    organization: "FAO Nepal",
  },
  {
    quote:
      "Their digital profile solution gave us data-driven planning capabilities we never had before. We now make evidence-based decisions across all municipal departments.",
    attribution: "Chief Administrative Officer",
    organization: "Bedkot Municipality",
  },
];

export const trustIndicators: TrustIndicator[] = [
  {
    label: "Research-Led Development",
    description:
      "Every solution is grounded in peer-reviewed research and validated methodologies from our PhD-led team.",
  },
  {
    label: "Field-Validated Deployments",
    description:
      "Our systems are tested in real conditions across rural and urban Nepal before full deployment.",
  },
  {
    label: "International Partnerships",
    description:
      "We collaborate with UN agencies and regional research institutions on multi-country projects.",
  },
  {
    label: "Community Impact Focus",
    description:
      "We prioritize solutions that deliver measurable social impact alongside technical excellence.",
  },
];
