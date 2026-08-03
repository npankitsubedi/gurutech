import type { Metadata } from "next";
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
  title: "AI Consulting & Custom Development in Nepal",
  description:
    "Guru Technology delivers AI consulting, custom development, and training solutions for government, agriculture, healthcare, and enterprise sectors from Kathmandu, Nepal.",
  openGraph: {
    title: "AI Consulting & Custom Development in Nepal",
    description:
      "Guru Technology delivers AI consulting, custom development, and training solutions for government, agriculture, healthcare, and enterprise sectors from Kathmandu, Nepal.",
    url: "https://gurutechnology.com.np",
  },
  twitter: {
    title: "AI Consulting & Custom Development in Nepal",
    description:
      "Guru Technology delivers AI consulting, custom development, and training solutions for government, agriculture, healthcare, and enterprise sectors from Kathmandu, Nepal.",
  },
  alternates: {
    canonical: "https://gurutechnology.com.np",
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
