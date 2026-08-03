import { describe, it, expect } from "vitest";
import {
  BASE_URL,
  SITE_NAME,
  DEFAULT_OG_IMAGE,
  createBaseMetadata,
  createOpenGraphMetadata,
  createTwitterMetadata,
  createPageMetadata,
  createArticleMetadata,
} from "./metadata";

describe("metadata helpers", () => {
  describe("constants", () => {
    it("BASE_URL defaults to gurutechnology.com.np", () => {
      expect(BASE_URL).toBe("https://gurutechnology.com.np");
    });

    it("SITE_NAME is Guru Technology", () => {
      expect(SITE_NAME).toBe("Guru Technology");
    });

    it("DEFAULT_OG_IMAGE is /og-image.png", () => {
      expect(DEFAULT_OG_IMAGE).toBe("/og-image.png");
    });
  });

  describe("createBaseMetadata", () => {
    it("returns title and description", () => {
      const result = createBaseMetadata("My Title", "My description");
      expect(result).toEqual({
        title: "My Title",
        description: "My description",
      });
    });
  });

  describe("createOpenGraphMetadata", () => {
    it("generates OG metadata with defaults", () => {
      const result = createOpenGraphMetadata(
        "OG Title",
        "OG Description",
        "https://gurutechnology.com.np/about"
      );
      expect(result).toEqual({
        title: "OG Title",
        description: "OG Description",
        url: "https://gurutechnology.com.np/about",
        type: "website",
        siteName: "Guru Technology",
        images: [
          {
            url: "/og-image.png",
            width: 1200,
            height: 630,
            alt: "OG Title",
          },
        ],
      });
    });

    it("uses article type when specified", () => {
      const result = createOpenGraphMetadata(
        "Blog Post",
        "Post desc",
        "https://gurutechnology.com.np/blog/test",
        "article"
      );
      expect((result as Record<string, unknown>)?.type).toBe("article");
    });

    it("uses custom image when provided", () => {
      const result = createOpenGraphMetadata(
        "Title",
        "Desc",
        "https://example.com",
        "website",
        "/custom-image.png"
      );
      expect(result?.images).toEqual([
        {
          url: "/custom-image.png",
          width: 1200,
          height: 630,
          alt: "Title",
        },
      ]);
    });
  });

  describe("createTwitterMetadata", () => {
    it("generates Twitter card metadata with defaults", () => {
      const result = createTwitterMetadata("Twitter Title", "Twitter Desc");
      expect(result).toEqual({
        card: "summary_large_image",
        title: "Twitter Title",
        description: "Twitter Desc",
        images: ["/og-image.png"],
      });
    });

    it("uses custom image when provided", () => {
      const result = createTwitterMetadata(
        "Title",
        "Desc",
        "/custom-twitter.png"
      );
      expect(result?.images).toEqual(["/custom-twitter.png"]);
    });
  });

  describe("createPageMetadata", () => {
    it("creates complete page metadata with all fields", () => {
      const result = createPageMetadata({
        title: "About Us",
        description: "Learn about Guru Technology",
        path: "/about",
      });

      expect(result.title).toBe("About Us");
      expect(result.description).toBe("Learn about Guru Technology");
      expect(result.openGraph).toMatchObject({
        title: "About Us",
        description: "Learn about Guru Technology",
        url: "https://gurutechnology.com.np/about",
        type: "website",
      });
      expect(result.twitter).toMatchObject({
        card: "summary_large_image",
        title: "About Us",
        description: "Learn about Guru Technology",
      });
      expect(result.alternates?.canonical).toBe(
        "https://gurutechnology.com.np/about"
      );
    });

    it("defaults path to empty string (root URL)", () => {
      const result = createPageMetadata({
        title: "Home",
        description: "Welcome",
      });
      expect(result.openGraph).toMatchObject({
        url: "https://gurutechnology.com.np",
      });
      expect(result.alternates?.canonical).toBe(
        "https://gurutechnology.com.np"
      );
    });
  });

  describe("createArticleMetadata", () => {
    it("creates article metadata with blog-specific fields", () => {
      const result = createArticleMetadata({
        title: "AI in Healthcare",
        description: "How AI is transforming healthcare in Nepal",
        slug: "ai-in-healthcare",
        publishedTime: "2024-01-15T00:00:00Z",
        author: "Guru Team",
      });

      expect(result.title).toBe("AI in Healthcare");
      expect(result.description).toBe(
        "How AI is transforming healthcare in Nepal"
      );
      expect(result.openGraph).toMatchObject({
        title: "AI in Healthcare",
        type: "article",
        url: "https://gurutechnology.com.np/blog/ai-in-healthcare",
        publishedTime: "2024-01-15T00:00:00Z",
        authors: ["Guru Team"],
      });
      expect(result.twitter).toMatchObject({
        card: "summary_large_image",
        title: "AI in Healthcare",
      });
      expect(result.alternates?.canonical).toBe(
        "https://gurutechnology.com.np/blog/ai-in-healthcare"
      );
    });

    it("omits authors when not provided", () => {
      const result = createArticleMetadata({
        title: "Test Post",
        description: "Test",
        slug: "test-post",
      });
      expect(result.openGraph).toMatchObject({
        authors: undefined,
      });
    });
  });
});
