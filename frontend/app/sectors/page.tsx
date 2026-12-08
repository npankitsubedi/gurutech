import { createPageMetadata } from "@/lib/metadata";
import { PageShell } from "@/components/layout/PageShell";
import { sectors } from "@/lib/data/sectors";

export const metadata = createPageMetadata({
  title: "Sectors",
  description:
    "Delivering tailored AI and technology solutions for Government, Agriculture, Healthcare, Education, Enterprise, and Environmental sectors across Nepal and the region.",
  path: "/sectors",
});

export default function SectorsPage() {
  return (
    <PageShell
      eyebrow="Sectors"
      title="Built for real-world sectors where generic AI falls apart."
      intro="Each vertical has different data, risk, field conditions, and users. Guru Technology designs around those realities from day one."
    >
      <section className="px-4 py-16 sm:px-6 lg:px-8" style={{ background: "#FFFFFF" }}>
        <div className="mx-auto grid max-w-[1200px] gap-5 md:grid-cols-2 lg:grid-cols-3">
          {sectors.map((sector) => (
            <article
              key={sector.id}
              className="rounded-[8px] border p-6 transition-all duration-300 hover:-translate-y-1 hover:shadow-[var(--shadow-hover)]"
              style={{ borderColor: "var(--color-border)", backgroundColor: "var(--color-surface-1)" }}
            >
              <div className="flex items-center justify-between gap-3">
                <span
                  className="rounded-[8px] px-2.5 py-1 text-[11px] font-semibold uppercase tracking-[0.14em]"
                  style={{
                    backgroundColor: sector.status === "Active" ? "rgba(31,106,90,0.09)" : "rgba(199,134,44,0.11)",
                    color: sector.status === "Active" ? "var(--color-green)" : "var(--color-amber)",
                  }}
                >
                  {sector.status}
                </span>
                <span className="text-sm" style={{ color: "var(--color-text-muted)" }}>
                  {sector.projects.length || "New"} projects
                </span>
              </div>
              <h2 className="mt-5 text-xl font-semibold leading-tight" style={{ color: "var(--color-text-primary)" }}>
                {sector.name}
              </h2>
              <p className="mt-3 text-sm leading-relaxed" style={{ color: "var(--color-text-secondary)" }}>
                {sector.description}
              </p>
              <ul className="mt-6 space-y-3 border-t pt-5" style={{ borderColor: "var(--color-border)" }}>
                {(sector.projects.length ? sector.projects : [{ name: "Opportunity mapping and research", year: "Now" }]).map((project) => (
                  <li key={project.name} className="flex items-baseline justify-between gap-4 text-sm">
                    <span style={{ color: "var(--color-text-primary)" }}>{project.name}</span>
                    <span className="shrink-0" style={{ color: "var(--color-text-muted)" }}>{project.year}</span>
                  </li>
                ))}
              </ul>
            </article>
          ))}
        </div>
      </section>
    </PageShell>
  );
}
