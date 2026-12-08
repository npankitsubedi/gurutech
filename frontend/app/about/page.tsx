import { createPageMetadata } from "@/lib/metadata";
import { PageShell } from "@/components/layout/PageShell";
import {
  companyInfo,
  companyOverview,
  credibilityMetrics,
  founder,
  partnerships,
} from "@/lib/data/about";

export const metadata = createPageMetadata({
  title: "About Us",
  description:
    "Learn about Guru Technology — founded in 2018 in Kathmandu, Nepal. Discover our mission, founding team, strategic partnerships, and commitment to advancing AI solutions across South Asia.",
  path: "/about",
});

export default function AboutPage() {
  return (
    <PageShell
      eyebrow="About"
      title="Kathmandu-born AI craft with serious research muscle."
      intro={companyOverview}
    >
      <section className="px-4 py-16 sm:px-6 lg:px-8" style={{ background: "#FFFFFF" }}>
        <div className="mx-auto grid max-w-[1200px] gap-6 lg:grid-cols-[0.9fr_1.1fr]">
          <article
            className="rounded-[8px] border p-6 sm:p-8"
            style={{ borderColor: "var(--color-border)", backgroundColor: "var(--color-surface-1)" }}
          >
            <p className="text-[11px] font-semibold uppercase tracking-[0.16em]" style={{ color: "var(--color-red)" }}>
              Leadership
            </p>
            <h2 className="mt-4 text-3xl font-semibold" style={{ color: "var(--color-text-primary)" }}>
              {founder.name}
            </h2>
            <p className="mt-2 text-base" style={{ color: "var(--color-text-secondary)" }}>
              {founder.title} · {founder.qualification}
            </p>
            <div className="mt-6 flex flex-wrap gap-2">
              {founder.researchDomains.map((domain) => (
                <span
                  key={domain}
                  className="rounded-[8px] border px-3 py-1.5 text-sm font-medium"
                  style={{ borderColor: "var(--color-border)", color: "var(--color-blue)", backgroundColor: "rgba(11,46,79,0.04)" }}
                >
                  {domain}
                </span>
              ))}
            </div>
          </article>
          <div className="grid gap-4 sm:grid-cols-2">
            {credibilityMetrics.map((metric) => (
              <div
                key={metric.label}
                className="rounded-[8px] border p-5"
                style={{ borderColor: "var(--color-border)", background: "linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 100%)" }}
              >
                <p className="text-4xl font-bold" style={{ color: "var(--color-blue)" }}>{metric.value}+</p>
                <p className="mt-2 text-sm" style={{ color: "var(--color-text-secondary)" }}>{metric.label}</p>
              </div>
            ))}
          </div>
        </div>
      </section>
      <section className="px-4 py-16 sm:px-6 lg:px-8" style={{ background: "#F8FAFC" }}>
        <div className="mx-auto max-w-[1200px]">
          <div className="mb-8 flex flex-col gap-2">
            <p className="text-[11px] font-semibold uppercase tracking-[0.16em]" style={{ color: "var(--color-red)" }}>
              Company
            </p>
            <h2 className="text-3xl font-semibold" style={{ color: "var(--color-text-primary)" }}>
              Registered, grounded, and building for Nepal and beyond.
            </h2>
          </div>
          <div className="grid gap-4 md:grid-cols-3">
            {[
              ["Founded", companyInfo.foundingDate],
              ["Headquarters", companyInfo.address],
              ["Registration", companyInfo.registrationNumber],
            ].map(([label, value]) => (
              <div key={label} className="rounded-[8px] border bg-white p-5" style={{ borderColor: "var(--color-border)" }}>
                <p className="text-xs font-semibold uppercase tracking-[0.14em]" style={{ color: "var(--color-text-muted)" }}>{label}</p>
                <p className="mt-3 text-lg font-semibold" style={{ color: "var(--color-text-primary)" }}>{value}</p>
              </div>
            ))}
          </div>
          <div className="mt-6 grid gap-4 md:grid-cols-4">
            {partnerships.map((partner) => (
              <div key={partner.name} className="rounded-[8px] border bg-white p-5 text-center" style={{ borderColor: "var(--color-border)" }}>
                <p className="font-semibold" style={{ color: "var(--color-text-primary)" }}>{partner.name}</p>
                <p className="mt-1 text-xs uppercase tracking-[0.14em]" style={{ color: "var(--color-text-muted)" }}>
                  {partner.international ? "International" : "Local"} partner
                </p>
              </div>
            ))}
          </div>
        </div>
      </section>
    </PageShell>
  );
}
