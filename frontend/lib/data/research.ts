export interface Publication {
  title: string;
  venue: string;
  year: string;
  doi: string;
  summary: string;
  focus: string;
}

export const publications: Publication[] = [
  {
    title:
      "Deep Dive Into Music Videos: Hierarchical Emotion Recognition With Rich Audio and Visual Features",
    venue: "International Journal of Intelligent Systems",
    year: "2025",
    doi: "https://doi.org/10.1155/int/5621651",
    summary:
      "A hierarchical benchmark and multimodal learning pipeline for recognizing music-video emotion across coarse and fine-grained labels.",
    focus: "Multimodal AI",
  },
  {
    title:
      "GlocalEmoNet: An optimized neural network for music emotion classification and segmentation using timbre and chroma features",
    venue: "Multimedia Tools and Applications",
    year: "2024",
    doi: "https://doi.org/10.1007/s11042-024-18246-4",
    summary:
      "An optimized neural network that combines timbre and chroma features to classify and segment emotion in music.",
    focus: "Audio intelligence",
  },
  {
    title:
      "Recent advances in electrical engineering: exploring graph neural networks for weather prediction in data-scarce environments",
    venue: "Environmental Research Communications",
    year: "2024",
    doi: "https://doi.org/10.1088/2515-7620/ad8108",
    summary:
      "A graph-based approach to imputing and predicting weather variables across Nepal's complex geography and sparse observation network.",
    focus: "Climate intelligence",
  },
  {
    title: "Tracking the Rhythm: Pansori Rhythm Segmentation and Classification Methods and Datasets",
    venue: "Applied Sciences",
    year: "2022",
    doi: "https://doi.org/10.3390/app12199571",
    summary:
      "New datasets and end-to-end neural methods for segmenting and classifying rhythmic patterns in Korean Pansori music.",
    focus: "Computer vision & audio",
  },
  {
    title:
      "High-Resolution Representation Learning and Recurrent Neural Network for Singing Voice Separation",
    venue: "Circuits, Systems, and Signal Processing",
    year: "2023",
    doi: "https://doi.org/10.1007/s00034-022-02166-5",
    summary:
      "An HRNet-LSTM architecture that preserves high-resolution harmonic patterns while separating singing voice from accompaniment.",
    focus: "Signal processing",
  },
  {
    title: "SARS-Escape Network for Escape Prediction of SARS-CoV-2",
    venue: "Briefings in Bioinformatics",
    year: "2023",
    doi: "https://doi.org/10.1093/bib/bbad140",
    summary:
      "A network-based framework for predicting viral escape and understanding how mutations can compromise host immune recognition.",
    focus: "Bioinformatics",
  },
  {
    title:
      "Unveiling Viral Escape Mechanisms With Machine Learning: A Transformative Approach to Mutation Analysis for SARS-CoV-2 and Beyond",
    venue: "IEEE Transactions on Computational Biology and Bioinformatics",
    year: "2026",
    doi: "https://doi.org/10.1109/TCBBIO.2026.3695225",
    summary:
      "A machine learning approach to mutation analysis that helps reveal escape patterns across viral variants and predictive immunology.",
    focus: "Machine learning",
  },
];
