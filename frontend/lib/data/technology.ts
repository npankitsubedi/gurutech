export interface TechCategory {
  id: string;
  name: string;
  methodologies: string[];
}

export interface PipelineStage {
  order: number;
  label: string;
  description: string;
}

export const techCategories: TechCategory[] = [
  {
    id: "deep-learning",
    name: "Deep Learning Frameworks",
    methodologies: [
      "PyTorch model training for faster iteration and reduced development costs",
      "TensorFlow deployment pipelines for reliable production delivery",
      "Transfer learning for rapid domain adaptation with less training data",
      "Graph Neural Networks for accurate spatial forecasting and localized predictions",
    ],
  },
  {
    id: "computer-vision",
    name: "Computer Vision",
    methodologies: [
      "Object detection for real-time monitoring and early threat response",
      "Image classification for rapid disease identification and reduced crop loss",
      "Video analytics for automated surveillance and improved safety outcomes",
      "Edge-optimized inference for field deployment in low-connectivity areas",
    ],
  },
  {
    id: "nlp-llms",
    name: "NLP & LLMs",
    methodologies: [
      "Retrieval-Augmented Generation (RAG) for accurate, context-aware information delivery",
      "Prompt engineering to streamline enterprise workflows and boost productivity",
      "Transformer model fine-tuning for domain-specific accuracy improvements",
      "Document analysis and extraction to automate manual data processing",
    ],
  },
  {
    id: "edge-ai",
    name: "Edge AI",
    methodologies: [
      "Mobile deployment on Android platforms for broad accessibility",
      "On-device inference optimization for instant results without connectivity",
      "Low-connectivity operation with offline sync for rural reach",
    ],
  },
  {
    id: "data-engineering",
    name: "Data Engineering",
    methodologies: [
      "ETL pipeline design and automation for consistent, reliable data flow",
      "MongoDB data architecture for scalable and flexible storage",
      "Data annotation and labeling workflows for high-quality training datasets",
      "Satellite and GPS data integration for geospatial intelligence",
    ],
  },
  {
    id: "cybersecurity",
    name: "Cybersecurity & Infrastructure",
    methodologies: [
      "Network security hardening to protect organizational data and operations",
      "Digital forensic analysis for incident investigation and risk mitigation",
      "Infrastructure modernization to improve system reliability and performance",
    ],
  },
];

export const pipelineStages: PipelineStage[] = [
  {
    order: 1,
    label: "Data Collection",
    description:
      "We gather domain-specific datasets through field collection, sensor networks, satellite feeds, and annotation workflows.",
  },
  {
    order: 2,
    label: "Model Development",
    description:
      "We train and validate AI models using state-of-the-art architectures, iterating with domain experts to ensure accuracy.",
  },
  {
    order: 3,
    label: "Deployment",
    description:
      "We deploy models to production environments — cloud, mobile, or edge devices — with API integration and user interfaces.",
  },
  {
    order: 4,
    label: "Monitoring",
    description:
      "We track model performance, detect drift, and maintain systems with continuous feedback loops and retraining schedules.",
  },
];
