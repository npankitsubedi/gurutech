import type { Metadata } from "next";
import Link from "next/link";
import { createArticleMetadata, createPageMetadata, BASE_URL } from "@/lib/metadata";
import { apiGet } from "@/lib/api-client";
import { ArticleJsonLd } from "@/components/seo/ArticleJsonLd";
import { PageShell } from "@/components/layout/PageShell";

interface BlogPost {
  id: string;
  title: string;
  slug: string;
  content: string;
  author: string;
  published_at: string;
  updated_at?: string;
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string }>;
}): Promise<Metadata> {
  const { slug } = await params;

  try {
    const blog = await apiGet<BlogPost>(`/api/v1/blogs/slug/${slug}`);

    return createArticleMetadata({
      title: blog.title,
      description: blog.content.slice(0, 160),
      slug: blog.slug,
      publishedTime: blog.published_at,
      modifiedTime: blog.updated_at,
      author: blog.author,
    });
  } catch {
    return createPageMetadata({
      title: "Blog Post",
      description: "Read this article from Guru Technology.",
      path: `/blog/${slug}`,
    });
  }
}

export default async function BlogPostPage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;

  let blog: BlogPost | null = null;
  try {
    blog = await apiGet<BlogPost>(`/api/v1/blogs/slug/${slug}`);
  } catch {
    // Blog post not found, render without JSON-LD
  }

  const description =
    blog?.content.replace(/\s+/g, " ").slice(0, 180) ||
    "The article could not be loaded right now. Browse our latest insights and research.";

  return (
    <PageShell
      eyebrow="Insights"
      title={blog?.title || "Article not available"}
      intro={description}
    >
      {blog && (
        <ArticleJsonLd
          headline={blog.title}
          author={blog.author}
          datePublished={blog.published_at}
          description={blog.content.slice(0, 160)}
          dateModified={blog.updated_at}
          url={`${BASE_URL}/blog/${blog.slug}`}
          publisher={{
            name: "Guru Technology",
            logo: `${BASE_URL}/guru-logo.png`,
          }}
        />
      )}
      <section className="px-4 py-14 sm:px-6 lg:px-8" style={{ background: "#FFFFFF" }}>
        <div className="mx-auto max-w-3xl">
          {blog ? (
            <article
              className="rounded-2xl border bg-white p-6 shadow-[var(--shadow-card)] sm:p-9"
              style={{ borderColor: "var(--color-border)" }}
            >
              <div className="flex flex-wrap items-center gap-x-6 gap-y-2 border-b pb-5 text-sm" style={{ borderColor: "var(--color-border)", color: "var(--color-text-muted)" }}>
                <span>{blog.author}</span>
                <time dateTime={blog.published_at}>
                  {new Date(blog.published_at).toLocaleDateString("en", {
                    year: "numeric",
                    month: "long",
                    day: "numeric",
                  })}
                </time>
              </div>
              <div className="mt-7 whitespace-pre-line text-base leading-[1.85]" style={{ color: "var(--color-text-secondary)" }}>
                {blog.content}
              </div>
            </article>
          ) : (
            <div
              className="rounded-2xl border bg-white p-6 shadow-[var(--shadow-card)] sm:p-9"
              style={{ borderColor: "var(--color-border)" }}
            >
              <p className="text-base leading-relaxed" style={{ color: "var(--color-text-secondary)" }}>
                We couldn&apos;t load this article at the moment. Browse our insights for more research and field notes.
              </p>
            </div>
          )}
          <Link
            href="/blog"
            className="mt-7 inline-flex min-h-[44px] items-center text-sm font-medium transition-colors hover:text-[var(--color-red)]"
            style={{ color: "var(--color-blue)" }}
          >
            Back to insights
          </Link>
        </div>
      </section>
    </PageShell>
  );
}
