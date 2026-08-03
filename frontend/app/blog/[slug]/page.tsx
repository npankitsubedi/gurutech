import type { Metadata } from "next";
import { createArticleMetadata, createPageMetadata, BASE_URL } from "@/lib/metadata";
import { apiGet } from "@/lib/api-client";
import { ArticleJsonLd } from "@/components/seo/ArticleJsonLd";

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

  return (
    <main id="main-content">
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
            logo: `${BASE_URL}/logo.png`,
          }}
        />
      )}
      <h1>Blog Post: {slug}</h1>
    </main>
  );
}
