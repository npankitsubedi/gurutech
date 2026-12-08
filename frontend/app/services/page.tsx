import { createPageMetadata } from "@/lib/metadata";
import { PageShell } from "@/components/layout/PageShell";
import { services } from "@/lib/data/services";

export const metadata = createPageMetadata({
  title: "Services",
  description:
    "Explore our full range of technology services including AI Strategy consulting, Custom Software Development, Computer Vision, Professional Training, IoT solutions, and Data Analytics.",
  path: "/services",
});

export default function ServicesPage() {
  return (
    <PageShell
      eyebrow="Services"
      title="AI services with enough polish to ship and enough rigor to trust."
      intro="Strategy, custom development, computer vision, data platforms, training, and IoT systems, structured around practical delivery rather than slideware."
    >
      <section className="px-4 py-16 sm:px-6 lg:px-8" style={{ background: "#FFFFFF" }}>
        <div className="mx-auto grid max-w-[1200px] gap-5 md:grid-cols-2 xl:grid-cols-3">
          {services.map((service) => (
            <article
              key={service.id}
              className="rounded-[8px] border p-6 transition-all duration-300 hover:-translate-y-1 hover:shadow-[var(--shadow-hover)]"
              style={{
                borderColor: "var(--color-border)",
                background: "linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 100%)",
              }}
            >
              <p className="text-[11px] font-semibold uppercase tracking-[0.16em]" style={{ color: "var(--color-red)" }}>
                {service.icon.replace(/([A-Z])/g, " $1").trim()}
              </p>
              <h2 className="mt-4 text-2xl font-semibold leading-tight" style={{ color: "var(--color-text-primary)" }}>
                {service.title}
              </h2>
              <p className="mt-3 text-sm leading-relaxed" style={{ color: "var(--color-text-secondary)" }}>
                {service.description}
              </p>
              <div className="mt-6 border-t pt-5" style={{ borderColor: "var(--color-border)" }}>
                <p className="text-xs font-semibold uppercase tracking-[0.14em]" style={{ color: "var(--color-blue)" }}>
                  Deliverables
                </p>
                <ul className="mt-3 space-y-2">
                  {service.deliverables.slice(0, 4).map((item) => (
                    <li key={item} className="text-sm" style={{ color: "var(--color-text-secondary)" }}>
                      {item}
                    </li>
                  ))}
                </ul>
              </div>
            </article>
          ))}
        </div>
      </section>
    </PageShell>
  );
}
