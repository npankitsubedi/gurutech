import type { Metadata } from "next";
import { createPageMetadata } from "@/lib/metadata";
import { apiGet } from "@/lib/api-client";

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

  return (
    <main id="main-content">
      <h1>Project: {slug}</h1>
    </main>
  );
}
