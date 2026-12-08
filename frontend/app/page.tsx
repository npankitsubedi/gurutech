import type { Metadata } from "next";
import Link from "next/link";
import { ArrowRight } from "lucide-react";
import { createPageMetadata } from "@/lib/metadata";
import { Navbar } from "@/components/navbar/Navbar";
import { HeroSection } from "@/components/hero/HeroSection";
import { TechnologySection } from "@/components/technology/TechnologySection";
import { ResearchSection } from "@/components/research/ResearchSection";
import { CTASection } from "@/components/cta/CTASection";
import { Footer } from "@/components/footer/Footer";
import { services } from "@/lib/data/services";
import { caseStudies } from "@/lib/data/case-studies";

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
  const featuredServices = services.slice(0, 3);
  const featuredProject = caseStudies.find((study) => study.status === "DEPLOYED") ?? caseStudies[0];

  return (
    <>
      <Navbar />
      <main id="main-content">
        <HeroSection />
        <section className="px-4 py-16 sm:px-6 lg:px-8" style={{ background: "#FFFFFF" }}>
          <div className="mx-auto max-w-[1200px]">
            <div className="grid gap-8 lg:grid-cols-[0.78fr_1.22fr] lg:items-end">
              <div>
                <p className="text-[11px] font-semibold uppercase tracking-[0.16em]" style={{ color: "var(--color-red)" }}>
                  Built for meaningful progress
                </p>
                <h2 className="mt-3 text-[clamp(28px,3.6vw,42px)] font-medium leading-tight" style={{ color: "var(--color-text-primary)" }}>
                  Intelligent technology. Measurable impact.
                </h2>
              </div>
              <p className="text-[16px] leading-[1.75]" style={{ color: "var(--color-text-secondary)" }}>
                From strategy to deployment, we bring research, engineering, and practical experience together to solve the challenges that matter.
              </p>
            </div>

            <div className="mt-10 grid gap-5 md:grid-cols-3">
              {featuredServices.map((service) => (
                <Link
                  key={service.id}
                  href="/services"
                  className="group rounded-[8px] border p-5 transition-all duration-300 hover:-translate-y-1 hover:shadow-[var(--shadow-hover)]"
                  style={{ borderColor: "var(--color-border)", background: "linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 100%)" }}
                >
                  <p className="text-[11px] font-semibold uppercase tracking-[0.16em]" style={{ color: "var(--color-red)" }}>
                    Service
                  </p>
                  <h3 className="mt-3 text-xl font-semibold" style={{ color: "var(--color-text-primary)" }}>
                    {service.title}
                  </h3>
                  <p className="mt-3 text-sm leading-relaxed" style={{ color: "var(--color-text-secondary)" }}>
                    {service.description}
                  </p>
                  <span className="mt-5 inline-flex items-center gap-2 text-sm font-semibold" style={{ color: "var(--color-blue)" }}>
                    Explore services
                    <ArrowRight size={15} aria-hidden="true" />
                  </span>
                </Link>
              ))}
            </div>

            {featuredProject && (
              <div
                className="mt-6 grid gap-5 rounded-[8px] border p-6 lg:grid-cols-[0.8fr_1.2fr] lg:items-center"
                style={{ borderColor: "var(--color-border)", backgroundColor: "rgba(11,46,79,0.04)" }}
              >
                <div>
                  <p className="text-[11px] font-semibold uppercase tracking-[0.16em]" style={{ color: "var(--color-red)" }}>
                    Featured proof
                  </p>
                  <h3 className="mt-3 text-2xl font-semibold" style={{ color: "var(--color-text-primary)" }}>
                    {featuredProject.client}
                  </h3>
                  <p className="mt-2 text-sm" style={{ color: "var(--color-text-muted)" }}>
                    {featuredProject.sector} · {featuredProject.year}
                  </p>
                </div>
                <div>
                  <p className="text-base leading-relaxed" style={{ color: "var(--color-text-secondary)" }}>
                    {featuredProject.solution}
                  </p>
                  <Link href="/projects" className="mt-5 inline-flex items-center gap-2 rounded-[8px] px-4 py-2 text-sm font-semibold text-white" style={{ background: "var(--gradient-brand)" }}>
                    See project work
                    <ArrowRight size={15} aria-hidden="true" />
                  </Link>
                </div>
              </div>
            )}
          </div>
        </section>
        <TechnologySection />
        <ResearchSection limit={3} compact />
        <CTASection />
      </main>
      <Footer />
    </>
  );
}
