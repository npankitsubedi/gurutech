import type { Metadata } from "next";

/**
 * Base URL for the website, configurable via environment variable.
 */
export const BASE_URL =
  process.env.NEXT_PUBLIC_BASE_URL || "https://gurutechnology.com.np";

/**
 * Default site name used across all metadata.
 */
export const SITE_NAME = "Guru Technology";

/**
 * Default OG image path (relative to base URL).
 */
export const DEFAULT_OG_IMAGE = "/og-image.png";

/**
 * Creates base metadata with consistent title and description patterns.
 * Uses Next.js Metadata API types for type safety.
 */
export function createBaseMetadata(
  title: string,
  description: string
): Metadata {
  return {
    title,
    description,
  };
}

/**
 * Creates Open Graph metadata for social sharing.
 * Generates og:title, og:description, og:image, og:url, and og:type tags.
 */
export function createOpenGraphMetadata(
  title: string,
  description: string,
  url: string,
  type: "website" | "article" = "website",
  image?: string
): Metadata["openGraph"] {
  return {
    title,
    description,
    url,
    type,
    siteName: SITE_NAME,
    images: [
      {
        url: image || DEFAULT_OG_IMAGE,
        width: 1200,
        height: 630,
        alt: title,
      },
    ],
  };
}

/**
 * Creates Twitter Card metadata for Twitter/X sharing.
 * Generates twitter:card, twitter:title, twitter:description, and twitter:image tags.
 */
export function createTwitterMetadata(
  title: string,
  description: string,
  image?: string
): Metadata["twitter"] {
  return {
    card: "summary_large_image",
    title,
    description,
    images: [image || DEFAULT_OG_IMAGE],
  };
}

/**
 * Creates a complete page metadata object combining base, OG, and Twitter metadata.
 * This is the primary helper for static pages that have known title/description/path.
 */
export function createPageMetadata(options: {
  title: string;
  description: string;
  path?: string;
  type?: "website" | "article";
  image?: string;
}): Metadata {
  const { title, description, path = "", type = "website", image } = options;
  const url = `${BASE_URL}${path}`;

  return {
    ...createBaseMetadata(title, description),
    openGraph: createOpenGraphMetadata(title, description, url, type, image),
    twitter: createTwitterMetadata(title, description, image),
    alternates: {
      canonical: url,
    },
  };
}

/**
 * Creates metadata for an article/blog post page with published time.
 * Includes article-specific OG properties like publishedTime and author.
 */
export function createArticleMetadata(options: {
  title: string;
  description: string;
  slug: string;
  publishedTime?: string;
  modifiedTime?: string;
  author?: string;
  image?: string;
}): Metadata {
  const {
    title,
    description,
    slug,
    publishedTime,
    modifiedTime,
    author,
    image,
  } = options;
  const url = `${BASE_URL}/blog/${slug}`;

  return {
    ...createBaseMetadata(title, description),
    openGraph: {
      type: "article" as const,
      title,
      description,
      url,
      siteName: SITE_NAME,
      images: [
        {
          url: image || DEFAULT_OG_IMAGE,
          width: 1200,
          height: 630,
          alt: title,
        },
      ],
      publishedTime,
      modifiedTime,
      authors: author ? [author] : undefined,
    },
    twitter: createTwitterMetadata(title, description, image),
    alternates: {
      canonical: url,
    },
  };
}
