import { createPageMetadata } from "@/lib/metadata";
import { PageShell } from "@/components/layout/PageShell";
import { caseStudies } from "@/lib/data/case-studies";

export const metadata = createPageMetadata({
  title: "Projects",
  description:
    "Explore our portfolio of AI and technology projects spanning computer vision, data analytics, IoT, and custom software development across multiple sectors.",
  path: "/projects",
});

export default function ProjectsListingPage() {
  return (
    <PageShell
      eyebrow="Projects"
      title="Proof that looks good in a boardroom and survives the field."
      intro="A portfolio of deployed AI, training, data, and smart infrastructure projects across municipalities, development organizations, agriculture, education, and public safety."
    >
      <section className="px-4 py-16 sm:px-6 lg:px-8" style={{ background: "#FFFFFF" }}>
        <div className="mx-auto max-w-[1200px]">
          <div className="grid gap-5 lg:grid-cols-2">
            {caseStudies.map((study) => (
              <article
                key={study.id}
                className="rounded-[8px] border p-6 transition-all duration-300 hover:-translate-y-1 hover:shadow-[var(--shadow-hover)]"
                style={{
                  borderColor: "var(--color-border)",
                  background: "linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 100%)",
                }}
              >
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <span className="text-sm font-semibold" style={{ color: "var(--color-red)" }}>
                    {study.year}
                  </span>
                  <span
                    className="rounded-[8px] px-2.5 py-1 text-[11px] font-semibold uppercase tracking-[0.14em]"
                    style={{
                      backgroundColor: study.status === "DEPLOYED" ? "rgba(31,106,90,0.09)" : "rgba(11,46,79,0.08)",
                      color: study.status === "DEPLOYED" ? "var(--color-green)" : "var(--color-blue)",
                    }}
                  >
                    {study.status}
                  </span>
                </div>
                <h2 className="mt-4 text-2xl font-semibold leading-tight" style={{ color: "var(--color-text-primary)" }}>
                  {study.client}
                </h2>
                <p className="mt-1 text-sm font-medium" style={{ color: "var(--color-text-muted)" }}>
                  {study.sector}
                </p>
                <div className="mt-6 grid gap-4 sm:grid-cols-2">
                  <div>
                    <p className="text-xs font-semibold uppercase tracking-[0.14em]" style={{ color: "var(--color-blue)" }}>Challenge</p>
                    <p className="mt-2 text-sm leading-relaxed" style={{ color: "var(--color-text-secondary)" }}>{study.problem}</p>
                  </div>
                  <div>
                    <p className="text-xs font-semibold uppercase tracking-[0.14em]" style={{ color: "var(--color-blue)" }}>Solution</p>
                    <p className="mt-2 text-sm leading-relaxed" style={{ color: "var(--color-text-secondary)" }}>{study.solution}</p>
                  </div>
                </div>
                <p
                  className="mt-6 rounded-[8px] border px-4 py-3 text-sm font-semibold"
                  style={{
                    borderColor: "rgba(183,29,55,0.14)",
                    backgroundColor: "rgba(183,29,55,0.05)",
                    color: "var(--color-red)",
                  }}
                >
                  {study.outcome}
                </p>
              </article>
            ))}
          </div>
        </div>
      </section>
    </PageShell>
  );
}
