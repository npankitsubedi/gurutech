import { createPageMetadata } from "@/lib/metadata";
import { PageShell } from "@/components/layout/PageShell";
import { ResearchSection } from "@/components/research/ResearchSection";

export const metadata = createPageMetadata({
  title: "Research",
  description:
    "Explore Guru Technology's peer-reviewed research across multimodal AI, music intelligence, climate prediction, signal processing, and bioinformatics.",
  path: "/research",
});

export default function ResearchPage() {
  return (
    <PageShell
      eyebrow="Research"
      title="Peer-reviewed thinking, built for the real world."
      intro="Our research connects rigorous machine learning with the messy signals that matter: sound, weather, images, genomes, and the decisions people make around them."
    >
      <ResearchSection />
    </PageShell>
  );
}
