import { createPageMetadata } from "@/lib/metadata";
import { PageShell } from "@/components/layout/PageShell";

const insightTracks = [
  {
    title: "Field AI Notes",
    description: "What it actually takes to make models work in municipal offices, farms, training rooms, and low-connectivity environments.",
  },
  {
    title: "Research Briefs",
    description: "Readable summaries of Guru Technology's work across computer vision, viral genomics, and decision intelligence.",
  },
  {
    title: "Build Logs",
    description: "Behind-the-scenes thinking on data pipelines, dashboards, deployment tradeoffs, and production monitoring.",
  },
];

export const metadata = createPageMetadata({
  title: "Blog",
  description:
    "Read the latest insights, technical articles, case studies, and industry updates from the Guru Technology team on AI, machine learning, and software development.",
  path: "/blog",
});

export default function BlogListingPage() {
  return (
    <PageShell
      eyebrow="Insights"
      title="Sharp notes from the edge of applied AI."
      intro="A cleaner home for technical writing, field lessons, research explainers, and the kind of practical AI thinking that does not hide behind buzzwords."
    >
      <section className="px-4 py-16 sm:px-6 lg:px-8" style={{ background: "#FFFFFF" }}>
        <div className="mx-auto max-w-[1200px]">
          <div className="grid gap-5 md:grid-cols-3">
            {insightTracks.map((track) => (
              <article
                key={track.title}
                className="rounded-[8px] border p-6 transition-all duration-300 hover:-translate-y-1 hover:shadow-[var(--shadow-hover)]"
                style={{ borderColor: "var(--color-border)", background: "linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 100%)" }}
              >
                <p className="text-[11px] font-semibold uppercase tracking-[0.16em]" style={{ color: "var(--color-red)" }}>
                  Editorial track
                </p>
                <h2 className="mt-4 text-2xl font-semibold" style={{ color: "var(--color-text-primary)" }}>
                  {track.title}
                </h2>
                <p className="mt-3 text-sm leading-relaxed" style={{ color: "var(--color-text-secondary)" }}>
                  {track.description}
                </p>
              </article>
            ))}
          </div>
          <div
            className="mt-8 rounded-[8px] border p-6"
            style={{ borderColor: "var(--color-border)", backgroundColor: "rgba(11,46,79,0.04)" }}
          >
            <p className="text-sm font-semibold" style={{ color: "var(--color-blue)" }}>
              Published articles will appear here as soon as they are connected through the content API.
            </p>
          </div>
        </div>
      </section>
    </PageShell>
  );
}
