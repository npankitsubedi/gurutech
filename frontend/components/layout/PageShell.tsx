import Link from "next/link";
import { ArrowRight } from "lucide-react";
import { Footer } from "@/components/footer/Footer";
import { Navbar } from "@/components/navbar/Navbar";

interface PageShellProps {
  eyebrow: string;
  title: string;
  intro: string;
  children: React.ReactNode;
}

export function PageShell({ eyebrow, title, intro, children }: PageShellProps) {
  return (
    <>
      <Navbar />
      <main id="main-content">
        <section
          className="relative overflow-hidden px-4 pb-16 pt-32 sm:px-6 lg:px-8 lg:pb-20"
          style={{ background: "linear-gradient(180deg, #F5F7FA 0%, #FFFFFF 100%)" }}
        >
          <div
            className="absolute inset-0 pointer-events-none"
            style={{ background: "var(--gradient-hero-glow)" }}
            aria-hidden="true"
          />
          <div className="relative mx-auto max-w-[1200px]">
            <p
              className="mb-4 text-[11px] font-semibold uppercase tracking-[0.16em]"
              style={{ color: "var(--color-red)" }}
            >
              {eyebrow}
            </p>
            <div className="grid gap-6 lg:grid-cols-[0.9fr_1.1fr] lg:items-end">
              <h1
                className="max-w-3xl text-[clamp(38px,6vw,76px)] font-bold leading-[0.96]"
                style={{ color: "var(--color-text-primary)" }}
              >
                {title}
              </h1>
              <p
                className="max-w-2xl text-[18px] leading-relaxed lg:justify-self-end"
                style={{ color: "var(--color-text-secondary)" }}
              >
                {intro}
              </p>
            </div>
          </div>
        </section>
        {children}
        <section
          className="px-4 py-16 sm:px-6 lg:px-8"
          style={{ background: "#FFFFFF" }}
        >
          <div
            className="mx-auto flex max-w-[1200px] flex-col gap-6 rounded-[8px] border p-6 sm:p-8 lg:flex-row lg:items-center lg:justify-between"
            style={{
              borderColor: "var(--color-border)",
              background: "linear-gradient(135deg, #0B2E4F 0%, #153E66 58%, #B71D37 100%)",
              boxShadow: "var(--shadow-panel)",
            }}
          >
            <div>
              <p className="text-[12px] font-semibold uppercase tracking-[0.16em] text-white/60">
                Start here
              </p>
              <h2 className="mt-2 text-[clamp(24px,3vw,40px)] font-semibold leading-tight text-white">
                Let&apos;s turn your challenge into a dependable system.
              </h2>
            </div>
            <Link
              href="/contact"
              className="inline-flex min-h-[46px] items-center justify-center gap-2 rounded-[8px] bg-white px-5 py-3 text-sm font-semibold text-[var(--color-blue)] transition-all duration-200 hover:-translate-y-0.5"
            >
              Talk to the team
              <ArrowRight size={16} aria-hidden="true" />
            </Link>
          </div>
        </section>
      </main>
      <Footer />
    </>
  );
}
