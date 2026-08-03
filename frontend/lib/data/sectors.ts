export interface ProjectReference {
  name: string;
  year: string;
}

export interface Sector {
  id: string;
  name: string;
  description: string;
  status: "Active" | "Emerging";
  projects: ProjectReference[];
}

export const sectors: Sector[] = [
  {
    id: "government-public-sector",
    name: "Government & Public Sector",
    description: "AI-driven citizen service delivery and digital governance solutions",
    status: "Active",
    projects: [
      { name: "Analytical Digital Profile Solution (ADPS)", year: "2019" },
      { name: "IT and Smart System Enhancement for Bedkot Municipality", year: "2024-2026" },
    ],
  },
  {
    id: "agriculture-food-security",
    name: "Agriculture & Food Security",
    description: "Yield forecasting and crop disease detection with AI",
    status: "Active",
    projects: [
      { name: "Late-Blight Forecasting System with ICIMOD", year: "2023" },
      { name: "Deep Learning Vegetable Disease Detection", year: "2022" },
    ],
  },
  {
    id: "healthcare",
    name: "Healthcare",
    description: "Clinical decision support and diagnostic AI research",
    status: "Emerging",
    projects: [],
  },
  {
    id: "education",
    name: "Education",
    description: "Professional AI training and workforce development programs",
    status: "Active",
    projects: [
      { name: "Bedkot Municipality AI Education Program", year: "2024" },
      { name: "AI Training for FAO Nepal", year: "2026" },
    ],
  },
  {
    id: "enterprise-manufacturing",
    name: "Enterprise & Manufacturing",
    description: "Operational efficiency through automation and smart systems",
    status: "Active",
    projects: [
      { name: "Fire Detection and Management System", year: "2023" },
    ],
  },
  {
    id: "environment-wildlife",
    name: "Environment & Wildlife",
    description: "AI-powered wildlife monitoring and conflict mitigation",
    status: "Active",
    projects: [
      { name: "Human-Wildlife Conflict Management System", year: "2023" },
    ],
  },
];
