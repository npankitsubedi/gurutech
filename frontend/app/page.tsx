import type { Metadata } from "next";
import { createPageMetadata } from "@/lib/metadata";
import { Navbar } from "@/components/navbar/Navbar";
import { HeroSection } from "@/components/hero/HeroSection";
import { ServicesSection } from "@/components/services/ServicesSection";
import { SectorsSection } from "@/components/sectors/SectorsSection";
import { CaseStudiesSection } from "@/components/case-studies/CaseStudiesSection";
import { AboutSection } from "@/components/about/AboutSection";
import { TechnologySection } from "@/components/technology/TechnologySection";
import { TrustSection } from "@/components/trust/TrustSection";
import { CTASection } from "@/components/cta/CTASection";
import { Footer } from "@/components/footer/Footer";

export const metadata: Metadata = {
  ...createPageMetadata({
    title: "AI & Technology Solutions for Nepal and Beyond",
    description:
      "Guru Technology delivers end-to-end AI consulting, custom software development, computer vision, IoT, and data analytics solutions across government, agriculture, healthcare, and enterprise sectors.",
    path: "/",
  }),
  title: {
    absolute: "Guru Technology | AI Solutions & Services",
  },
};

export default function HomePage() {
  return (
    <>
      <Navbar />
      <main id="main-content">
        <HeroSection />
        <ServicesSection />
        <SectorsSection />
        <CaseStudiesSection />
        <AboutSection />
        <TechnologySection />
        <TrustSection />
        <CTASection />
      </main>
      <Footer />
    </>
  );
}
