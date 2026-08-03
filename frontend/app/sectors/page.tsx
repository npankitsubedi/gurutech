import { createPageMetadata } from "@/lib/metadata";

export const metadata = createPageMetadata({
  title: "Sectors",
  description:
    "Delivering tailored AI and technology solutions for Government, Agriculture, Healthcare, Education, Enterprise, and Environmental sectors across Nepal and the region.",
  path: "/sectors",
});

export default function SectorsPage() {
  return (
    <main id="main-content">
      <h1>Sectors</h1>
    </main>
  );
}
