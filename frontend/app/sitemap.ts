import type { MetadataRoute } from "next";
import { BASE_URL } from "@/lib/metadata";

export const dynamic = "force-dynamic";

interface BlogEntry {
  slug: string;
  updated_at: string;
}

interface ProjectEntry {
  slug: string;
  updated_at: string;
}

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const baseUrl = BASE_URL;
  const apiBaseUrl =
    process.env.API_SERVICE_URL || process.env.NEXT_PUBLIC_API_URL;

  // Fetch published blogs and projects from the API Gateway
  let blogs: BlogEntry[] = [];
  let projects: ProjectEntry[] = [];

  try {
    if (!apiBaseUrl) throw new Error("API service URL is not configured");
    const response = await fetch(new URL("/api/v1/blogs", apiBaseUrl));
    if (!response.ok) throw new Error(`Blog sitemap request failed: ${response.status}`);
    blogs = await response.json();
  } catch {
    // If API is unavailable, proceed with static pages only
    blogs = [];
  }

  try {
    if (!apiBaseUrl) throw new Error("API service URL is not configured");
    const response = await fetch(new URL("/api/v1/projects", apiBaseUrl));
    if (!response.ok) throw new Error(`Project sitemap request failed: ${response.status}`);
    projects = await response.json();
  } catch {
    // If API is unavailable, proceed with static pages only
    projects = [];
  }

  // Static pages with priority values
  const staticPages: MetadataRoute.Sitemap = [
    {
      url: baseUrl,
      lastModified: new Date(),
      changeFrequency: "weekly",
      priority: 1.0,
    },
    {
      url: `${baseUrl}/blog`,
      lastModified: new Date(),
      changeFrequency: "daily",
      priority: 0.9,
    },
    {
      url: `${baseUrl}/services`,
      lastModified: new Date(),
      changeFrequency: "monthly",
      priority: 0.8,
    },
    {
      url: `${baseUrl}/sectors`,
      lastModified: new Date(),
      changeFrequency: "monthly",
      priority: 0.8,
    },
    {
      url: `${baseUrl}/projects`,
      lastModified: new Date(),
      changeFrequency: "weekly",
      priority: 0.8,
    },
    {
      url: `${baseUrl}/research`,
      lastModified: new Date(),
      changeFrequency: "monthly",
      priority: 0.8,
    },
    {
      url: `${baseUrl}/about`,
      lastModified: new Date(),
      changeFrequency: "monthly",
      priority: 0.7,
    },
    {
      url: `${baseUrl}/contact`,
      lastModified: new Date(),
      changeFrequency: "monthly",
      priority: 0.7,
    },
  ];

  // Dynamic blog post pages
  const blogPages: MetadataRoute.Sitemap = blogs.map((blog) => ({
    url: `${baseUrl}/blog/${blog.slug}`,
    lastModified: new Date(blog.updated_at),
    changeFrequency: "weekly" as const,
    priority: 0.6,
  }));

  // Dynamic project pages
  const projectPages: MetadataRoute.Sitemap = projects.map((project) => ({
    url: `${baseUrl}/projects/${project.slug}`,
    lastModified: new Date(project.updated_at),
    changeFrequency: "monthly" as const,
    priority: 0.6,
  }));

  return [...staticPages, ...blogPages, ...projectPages];
}
