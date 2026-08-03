import { createPageMetadata } from "@/lib/metadata";

export const metadata = createPageMetadata({
  title: "Projects",
  description:
    "Explore our portfolio of AI and technology projects spanning computer vision, data analytics, IoT, and custom software development across multiple sectors.",
  path: "/projects",
});

export default function ProjectsListingPage() {
  return (
    <main id="main-content">
      <h1>Projects</h1>
    </main>
  );
}
