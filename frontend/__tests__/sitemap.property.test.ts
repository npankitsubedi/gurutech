import { describe, it, expect, vi, beforeEach, afterEach } from "vitest";
import * as fc from "fast-check";

/**
 * Property 1: Sitemap Completeness
 * **Validates: Requirements 2.4, 2.9**
 *
 * For any set of published blog posts and projects returned by the Backend,
 * the generated sitemap SHALL contain a URL entry for every blog post slug
 * and every project slug, in addition to all static page URLs.
 */

import sitemap from "@/app/sitemap";
import { BASE_URL } from "@/lib/metadata";

// Arbitrary for generating blog entries with valid slugs
const blogEntryArb = fc.record({
  slug: fc.string({ minLength: 1, maxLength: 50 }).filter((s) => {
    // Ensure slugs are URL-safe and non-empty after trim
    return /^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(s);
  }),
  updated_at: fc
    .date({
      min: new Date("2020-01-01"),
      max: new Date("2030-01-01"),
      noInvalidDate: true,
    })
    .map((date) => date.toISOString()),
});

// Arbitrary for generating project entries with valid slugs
const projectEntryArb = fc.record({
  slug: fc.string({ minLength: 1, maxLength: 50 }).filter((s) => {
    return /^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(s);
  }),
  updated_at: fc
    .date({
      min: new Date("2020-01-01"),
      max: new Date("2030-01-01"),
      noInvalidDate: true,
    })
    .map((date) => date.toISOString()),
});

// Static pages that should always be present in the sitemap
const EXPECTED_STATIC_PAGES = [
  BASE_URL,
  `${BASE_URL}/blog`,
  `${BASE_URL}/services`,
  `${BASE_URL}/sectors`,
  `${BASE_URL}/projects`,
  `${BASE_URL}/research`,
  `${BASE_URL}/about`,
  `${BASE_URL}/contact`,
];

describe("Property 1: Sitemap Completeness", () => {
  beforeEach(() => {
    vi.clearAllMocks();
    vi.stubEnv("API_SERVICE_URL", "https://api.example.test");
    vi.stubGlobal("fetch", vi.fn());
  });

  afterEach(() => {
    vi.unstubAllEnvs();
    vi.unstubAllGlobals();
  });

  it("sitemap contains URL for every blog slug, project slug, and all static pages", async () => {
    await fc.assert(
      fc.asyncProperty(
        fc.array(blogEntryArb, { maxLength: 20 }),
        fc.array(projectEntryArb, { maxLength: 20 }),
        async (blogs, projects) => {
          // Ensure unique slugs within each category
          const uniqueBlogs = blogs.filter(
            (b, i, arr) => arr.findIndex((x) => x.slug === b.slug) === i
          );
          const uniqueProjects = projects.filter(
            (p, i, arr) => arr.findIndex((x) => x.slug === p.slug) === i
          );

          vi.mocked(fetch).mockImplementation(async (input) => {
            const path = new URL(input.toString()).pathname;
            const data = path === "/api/v1/blogs" ? uniqueBlogs : uniqueProjects;
            return new Response(JSON.stringify(data), {
              status: 200,
              headers: { "Content-Type": "application/json" },
            });
          });

          // Call sitemap function
          const result = await sitemap();
          const urls = result.map((entry) => entry.url);

          // Assert all static pages are present
          for (const staticUrl of EXPECTED_STATIC_PAGES) {
            expect(urls).toContain(staticUrl);
          }

          // Assert every blog slug has a corresponding URL
          for (const blog of uniqueBlogs) {
            const expectedUrl = `${BASE_URL}/blog/${blog.slug}`;
            expect(urls).toContain(expectedUrl);
          }

          // Assert every project slug has a corresponding URL
          for (const project of uniqueProjects) {
            const expectedUrl = `${BASE_URL}/projects/${project.slug}`;
            expect(urls).toContain(expectedUrl);
          }
        }
      ),
      { numRuns: 100 }
    );
  });
});
