export interface Service {
  id: string;
  title: string;
  description: string;
  deliverables: string[];
  methodology: string;
  differentiators: string[];
  icon: string;
}

export const services: Service[] = [
  {
    id: "ai-strategy-consulting",
    title: "AI Strategy & Consulting",
    description:
      "We guide organizations through AI adoption with tailored roadmaps aligned to business goals and sector needs.",
    deliverables: [
      "AI readiness assessment",
      "Implementation roadmap",
      "Technology stack recommendations",
      "ROI projection and risk analysis",
    ],
    methodology:
      "Our team conducts stakeholder interviews, audits existing systems, and delivers phased adoption plans with measurable milestones.",
    differentiators: [
      "Domain expertise across 6 sectors in Nepal",
      "Research-backed recommendations from PhD-level leadership",
      "End-to-end support from strategy through deployment",
    ],
    icon: "Lightbulb",
  },
  {
    id: "custom-ai-development",
    title: "Custom AI Development",
    description:
      "We build bespoke AI systems tailored to your operational challenges, from prototype to production deployment.",
    deliverables: [
      "Custom trained ML models",
      "API integration layer",
      "Deployment pipeline setup",
      "Performance monitoring dashboard",
      "Technical documentation",
    ],
    methodology:
      "We follow an iterative development cycle: data audit, model prototyping, validation with domain experts, and staged rollout with continuous monitoring — ensuring each deployment delivers reliable results from day one.",
    differentiators: [
      "Proven deployment track record across municipalities and enterprises",
      "Full-stack capability from data engineering to mobile delivery",
    ],
    icon: "Code",
  },
  {
    id: "computer-vision-solutions",
    title: "Computer Vision Solutions",
    description:
      "We deliver image and video analysis systems for detection, classification, and monitoring across industries.",
    deliverables: [
      "Object detection models",
      "Image classification pipelines",
      "Video analytics dashboards",
      "Edge-optimized inference modules",
    ],
    methodology:
      "We annotate domain-specific datasets, train state-of-the-art architectures, validate in field conditions, and optimize for target hardware — delivering accurate visual intelligence ready for real-world use.",
    differentiators: [
      "Published research in crop disease detection and wildlife monitoring",
      "Field-validated systems deployed in real-world conditions across Nepal",
      "Expertise in edge deployment for low-connectivity environments",
    ],
    icon: "Eye",
  },
  {
    id: "ai-training-education",
    title: "AI Training & Education",
    description:
      "We equip engineers and professionals with practical AI skills through structured programs and hands-on projects.",
    deliverables: [
      "Structured curriculum design",
      "Hands-on workshop delivery",
      "Capstone project mentorship",
      "Certification and assessment",
    ],
    methodology:
      "Our programs progress from fundamentals to advanced deep learning, with each participant building an AI project addressing a real community challenge.",
    differentiators: [
      "Training delivered to FAO Nepal, municipalities, and university partners",
      "Programs designed by PhD researchers with international experience",
    ],
    icon: "GraduationCap",
  },
  {
    id: "smart-systems-iot",
    title: "Smart Systems & IoT",
    description:
      "We design connected intelligent systems that automate monitoring, detection, and response for organizations.",
    deliverables: [
      "CCTV analytics integration",
      "IoT sensor network design",
      "Real-time alert systems",
      "Infrastructure modernization plans",
      "Cybersecurity configuration",
    ],
    methodology:
      "We assess existing infrastructure, design sensor and camera networks, integrate AI analytics layers, and establish monitoring protocols with human-in-the-loop oversight — creating connected systems that improve safety and operational awareness.",
    differentiators: [
      "Active deployments in municipal security and wildlife monitoring",
      "Combined hardware and software expertise for complete system delivery",
    ],
    icon: "Cpu",
  },
  {
    id: "data-analytics",
    title: "Data Analytics",
    description:
      "We transform raw data into actionable insights through ETL pipelines, predictive models, and visual dashboards.",
    deliverables: [
      "Data pipeline architecture",
      "Predictive analytics models",
      "Interactive dashboards",
      "Data quality assessment reports",
    ],
    methodology:
      "We ingest multi-source data, clean and structure it through automated pipelines, apply statistical and ML models, and deliver insights via accessible visualizations — turning raw information into clear, actionable decisions.",
    differentiators: [
      "Experience with national-scale datasets across 52 municipalities",
      "Integration of satellite data, GPS, and ground-truth collection",
    ],
    icon: "BarChart3",
  },
];
