export interface CaseStudy {
  id: string;
  client: string;
  sector: string;
  problem: string;
  solution: string;
  outcome: string;
  year: number;
  status: "COMPLETED" | "DEPLOYED";
  publicationUrl?: string;
}

/**
 * Truncates text to a maximum length, appending "…" if truncated.
 * Cuts at 277 characters + ellipsis to stay within 280 total.
 */
export function truncateText(text: string, maxLength: number = 280): string {
  if (text.length <= maxLength) return text;
  return text.slice(0, maxLength - 3) + "…";
}

export const caseStudies: CaseStudy[] = [
  {
    id: "fao-ai-training",
    client: "Food and Agriculture Organization (FAO) Nepal",
    sector: "Education",
    problem:
      "FAO Nepal staff needed practical AI skills to enhance productivity in communication and data management workflows, including techniques like LLMs, RAG, and prompt engineering.",
    solution:
      "We designed and delivered a structured AI training program covering foundational concepts through advanced techniques — enabling staff to leverage LLMs, RAG systems, and prompt engineering for daily productivity.",
    outcome: "30 professionals trained in advanced AI techniques",
    year: 2026,
    status: "COMPLETED",
  },
  {
    id: "bedkot-ai-education",
    client: "Bedkot Municipality",
    sector: "Education",
    problem:
      "Local youth in Kanchanpur lacked access to structured AI education, limiting their ability to apply technology to community challenges.",
    solution:
      "We built a three-month online program progressing from Python fundamentals to advanced deep learning, with each student developing an AI project addressing local issues.",
    outcome: "30 students trained with real-world AI projects",
    year: 2024,
    status: "COMPLETED",
  },
  {
    id: "bedkot-it-enhancement",
    client: "Bedkot Municipality",
    sector: "Government & Public Sector",
    problem:
      "Municipal ICT infrastructure was outdated, lacking modern security protocols and digital service capabilities for citizen-facing operations.",
    solution:
      "We modernized the ICT infrastructure with hardware configuration, cybersecurity hardening, and capacity building through staff training — ensuring secure and efficient citizen-facing digital services.",
    outcome: "Full municipal ICT system modernized (2024-2026)",
    year: 2024,
    status: "DEPLOYED",
  },
  {
    id: "late-blight-forecasting",
    client: "ICIMOD",
    sector: "Agriculture & Food Security",
    problem:
      "Nepali farmers faced unpredictable late blight outbreaks threatening tomato and potato crops, with no accessible early-warning system available.",
    solution:
      "We developed a GNN-powered mobile app trained on 43 years of NASA satellite data, generating 5-day localized blight risk forecasts for 320 weather stations — giving farmers early warnings to protect their crops.",
    outcome: "320 weather stations covered across 2 provinces",
    year: 2023,
    status: "DEPLOYED",
    publicationUrl:
      "http://ijictdc.kasdc.or.kr/journal/article.php?code=92101&vol=9",
  },
  {
    id: "wildlife-conflict-detection",
    client: "Kanchanpur District Administration",
    sector: "Environment & Wildlife",
    problem:
      "Communities in Kanchanpur faced safety risks from wild and stray animals entering populated areas, with no automated early-detection system in place.",
    solution:
      "We integrated AI-powered object detection with existing CCTV infrastructure to monitor and identify vulnerable animals in real-time, triggering alerts for authorities.",
    outcome: "Real-time detection system deployed across district",
    year: 2023,
    status: "DEPLOYED",
  },
  {
    id: "fire-detection-system",
    client: "Nepal Fire Safety Program",
    sector: "Enterprise & Manufacturing",
    problem:
      "Urban fire incidents caused significant loss of life and property due to delayed detection and uncoordinated emergency response across agencies.",
    solution:
      "We built a comprehensive fire detection system using computer vision on CCTV feeds, with dedicated apps for citizens, authorities, and firefighters enabling coordinated response.",
    outcome: "Multi-channel detection and response system deployed",
    year: 2023,
    status: "DEPLOYED",
  },
  {
    id: "vegetable-disease-detection",
    client: "Kathmandu University",
    sector: "Agriculture & Food Security",
    problem:
      "Millions of Nepali farmers lacked the expertise to identify crop diseases early, resulting in preventable yield losses across vegetable cultivation.",
    solution:
      "We developed a deep learning image recognition system enabling farmers to photograph crops and receive instant disease identification with treatment recommendations.",
    outcome: "Automated identification across multiple disease categories",
    year: 2022,
    status: "COMPLETED",
    publicationUrl: "https://arxiv.org/abs/2310.05929",
  },
  {
    id: "digital-profile-municipalities",
    client: "Government of Nepal — 52 Municipalities",
    sector: "Government & Public Sector",
    problem:
      "Municipalities relied on paper-based planning with no centralized data system, preventing evidence-based development decisions at the local level.",
    solution:
      "We designed and deployed the Analytical Digital Profile Solution with GPS-integrated Android data collection, central server sync, and real-time dashboards — enabling evidence-based development planning at scale.",
    outcome: "52 municipalities served with digital governance tools",
    year: 2019,
    status: "DEPLOYED",
  },
];
