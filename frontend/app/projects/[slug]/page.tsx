import type { Metadata } from "next";
import Link from "next/link";
import { createPageMetadata } from "@/lib/metadata";
import { apiGet } from "@/lib/api-client";
import { PageShell } from "@/components/layout/PageShell";

interface Project {
  id: string;
  title: string;
  slug: string;
  description: string;
  client?: string;
  sector?: string;
  technologies: string[];
  images: string[];
  created_at: string;
  updated_at?: string;
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string }>;
}): Promise<Metadata> {
  const { slug } = await params;

  try {
    const project = await apiGet<Project>(`/api/v1/projects/slug/${slug}`);

    return createPageMetadata({
      title: project.title,
      description: project.description.slice(0, 160),
      path: `/projects/${project.slug}`,
      type: "article",
    });
  } catch {
    return createPageMetadata({
      title: "Project",
      description: "Explore this project from Guru Technology's portfolio.",
      path: `/projects/${slug}`,
    });
  }
}

export default async function ProjectDetailPage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  let project: Project | null = null;

  try {
    project = await apiGet<Project>(`/api/v1/projects/slug/${slug}`);
  } catch {
    // Keep the page navigable when the content API is unavailable.
  }

  return (
    <PageShell
      eyebrow={project?.sector || "Project"}
      title={project?.title || "Project details"}
      intro={
        project?.description ||
        "This project is not available right now. Explore our portfolio for more of our work."
      }
    >
      <section className="px-4 py-14 sm:px-6 lg:px-8" style={{ background: "#FFFFFF" }}>
        <div className="mx-auto max-w-3xl">
          {project ? (
            <article
              className="rounded-2xl border bg-white p-6 shadow-[var(--shadow-card)] sm:p-9"
              style={{ borderColor: "var(--color-border)" }}
            >
              <div className="flex flex-wrap gap-x-8 gap-y-3 border-b pb-5" style={{ borderColor: "var(--color-border)" }}>
                {project.client && (
                  <div>
                    <p className="text-xs uppercase tracking-[0.12em]" style={{ color: "var(--color-text-muted)" }}>Client</p>
                    <p className="mt-1 text-sm font-medium" style={{ color: "var(--color-text-primary)" }}>{project.client}</p>
                  </div>
                )}
                {project.sector && (
                  <div>
                    <p className="text-xs uppercase tracking-[0.12em]" style={{ color: "var(--color-text-muted)" }}>Sector</p>
                    <p className="mt-1 text-sm font-medium" style={{ color: "var(--color-text-primary)" }}>{project.sector}</p>
                  </div>
                )}
              </div>
              <h2 className="mt-7 text-2xl" style={{ color: "var(--color-text-primary)" }}>Technology</h2>
              {project.technologies.length > 0 ? (
                <ul className="mt-4 flex flex-wrap gap-2">
                  {project.technologies.map((technology) => (
                    <li
                      key={technology}
                      className="rounded-full border px-3 py-1.5 text-sm"
                      style={{
                        borderColor: "var(--color-border)",
                        backgroundColor: "var(--color-surface-2)",
                        color: "var(--color-text-secondary)",
                      }}
                    >
                      {technology}
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="mt-3 text-sm" style={{ color: "var(--color-text-secondary)" }}>
                  Project details are being updated.
                </p>
              )}
            </article>
          ) : (
            <div
              className="rounded-2xl border bg-white p-6 shadow-[var(--shadow-card)] sm:p-9"
              style={{ borderColor: "var(--color-border)" }}
            >
              <p className="text-base leading-relaxed" style={{ color: "var(--color-text-secondary)" }}>
                We couldn&apos;t load this project at the moment. Please return to the portfolio to explore other work.
              </p>
            </div>
          )}
          <Link
            href="/projects"
            className="mt-7 inline-flex min-h-[44px] items-center text-sm font-medium transition-colors hover:text-[var(--color-red)]"
            style={{ color: "var(--color-blue)" }}
          >
            Back to projects
          </Link>
        </div>
      </section>
    </PageShell>
  );
}
