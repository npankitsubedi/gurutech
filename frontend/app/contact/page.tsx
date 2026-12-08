import { createPageMetadata } from "@/lib/metadata";
import { PageShell } from "@/components/layout/PageShell";
import { companyInfo } from "@/lib/data/about";
import { ContactForm } from "@/components/contact/ContactForm";

export const metadata = createPageMetadata({
  title: "Contact",
  description:
    "Get in touch with Guru Technology for project inquiries, partnership opportunities, or to discuss how AI and technology solutions can transform your organization.",
  path: "/contact",
});

export default function ContactPage() {
  return (
    <PageShell
      eyebrow="Contact"
      title="Tell us what is messy, urgent, or weirdly specific."
      intro="The best AI projects start with a stubborn operational problem. Send the context and we will help shape the smartest next move."
    >
      <section className="px-4 py-16 sm:px-6 lg:px-8" style={{ background: "#FFFFFF" }}>
        <div className="mx-auto grid max-w-[1200px] gap-6 lg:grid-cols-[0.8fr_1.2fr]">
          <div
            className="rounded-[8px] border p-6 sm:p-8"
            style={{
              borderColor: "var(--color-border)",
              background: "linear-gradient(135deg, #0B2E4F 0%, #153E66 58%, #B71D37 100%)",
              boxShadow: "var(--shadow-panel)",
            }}
          >
            <p className="text-[11px] font-semibold uppercase tracking-[0.16em] text-white/60">
              Direct line
            </p>
            <h2 className="mt-4 text-3xl font-semibold text-white">
              Start the conversation.
            </h2>
            <div className="mt-8 space-y-4">
              <a className="block rounded-[8px] bg-white/10 p-4 text-white transition-colors hover:bg-white/15" href={`mailto:${companyInfo.email}`}>
                <span className="block text-xs uppercase tracking-[0.14em] text-white/60">Email</span>
                <span className="mt-1 block font-semibold">{companyInfo.email}</span>
              </a>
              <a className="block rounded-[8px] bg-white/10 p-4 text-white transition-colors hover:bg-white/15" href={`tel:${companyInfo.phone[0]}`}>
                <span className="block text-xs uppercase tracking-[0.14em] text-white/60">Phone</span>
                <span className="mt-1 block font-semibold">{companyInfo.phone[0]}</span>
              </a>
              <div className="rounded-[8px] bg-white/10 p-4 text-white">
                <span className="block text-xs uppercase tracking-[0.14em] text-white/60">Office</span>
                <span className="mt-1 block font-semibold">{companyInfo.address}</span>
              </div>
            </div>
          </div>
          <div className="space-y-5">
            <ContactForm />
            <div className="grid gap-4 sm:grid-cols-2">
            {[
              ["AI strategy", "Roadmaps, readiness, feasibility, and executive decision support."],
              ["Product build", "Custom AI, software platforms, dashboards, and workflow automation."],
              ["Computer vision", "Detection, classification, video analytics, and field-ready models."],
              ["Training", "Practical AI upskilling for teams, students, and public institutions."],
            ].map(([title, copy]) => (
              <article key={title} className="rounded-[8px] border p-5" style={{ borderColor: "var(--color-border)", backgroundColor: "var(--color-surface-1)" }}>
                <h2 className="text-xl font-semibold" style={{ color: "var(--color-text-primary)" }}>{title}</h2>
                <p className="mt-3 text-sm leading-relaxed" style={{ color: "var(--color-text-secondary)" }}>{copy}</p>
              </article>
            ))}
            </div>
          </div>
        </div>
      </section>
    </PageShell>
  );
}
