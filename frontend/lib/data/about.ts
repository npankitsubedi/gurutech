export interface CredibilityMetric {
  value: number;
  label: string;
}

export interface Partner {
  name: string;
  logoUrl?: string;
  international: boolean;
}

export interface FounderInfo {
  name: string;
  title: string;
  qualification: string;
  researchDomains: string[];
}

export interface CompanyInfo {
  name: string;
  legalName: string;
  registrationNumber: string;
  vatNumber: string;
  foundingYear: number;
  foundingDate: string;
  address: string;
  email: string;
  phone: string[];
  website: string;
}

export const companyInfo: CompanyInfo = {
  name: "Guru Technology",
  legalName: "Guru Technology Pvt. Ltd.",
  registrationNumber: "192424/74/075",
  vatNumber: "606673657",
  foundingYear: 2018,
  foundingDate: "26th June 2018",
  address: "New Baneshwor, Kathmandu, Nepal",
  email: "gurutechnology.ai@gmail.com",
  phone: ["+977-9848542617", "9701002605"],
  website: "https://gurutech.com.np/",
};

export const companyOverview: string =
  "Founded in 2018, Guru Technology is a Kathmandu-based AI services company delivering intelligent systems across government, agriculture, education, and environmental sectors in Nepal. Our team combines doctoral-level research expertise with hands-on engineering to solve real-world challenges through custom AI solutions. We partner with international organizations and local municipalities to bring data-driven decision-making to communities that need it most.";

export function getYearsOfExperience(): number {
  return new Date().getFullYear() - companyInfo.foundingYear;
}

export const founder: FounderInfo = {
  name: "Dr. Yagya Raj Pandeya",
  title: "Founder & CEO",
  qualification: "PhD",
  researchDomains: [
    "Computer Vision",
    "Deep Learning",
    "Music Emotion Analysis",
    "Applied AI for Social Impact",
  ],
};

export const partnerships: Partner[] = [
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

export const credibilityMetrics: CredibilityMetric[] = [
  { value: 52, label: "Municipalities Served" },
  { value: 6, label: "Sectors of Expertise" },
  { value: 30, label: "Engineers Trained" },
  { value: 9, label: "AI Systems Deployed" },
  { value: 4, label: "Research Publications" },
];
