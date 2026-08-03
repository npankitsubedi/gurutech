import { createPageMetadata } from "@/lib/metadata";

export const metadata = createPageMetadata({
  title: "Blog",
  description:
    "Read the latest insights, technical articles, case studies, and industry updates from the Guru Technology team on AI, machine learning, and software development.",
  path: "/blog",
});

export default function BlogListingPage() {
  return (
    <main id="main-content">
      <h1>Blog</h1>
    </main>
  );
}
