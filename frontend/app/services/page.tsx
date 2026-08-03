import { createPageMetadata } from "@/lib/metadata";

export const metadata = createPageMetadata({
  title: "Services",
  description:
    "Explore our full range of technology services including AI Strategy consulting, Custom Software Development, Computer Vision, Professional Training, IoT solutions, and Data Analytics.",
  path: "/services",
});

export default function ServicesPage() {
  return (
    <main id="main-content">
      <h1>Services</h1>
    </main>
  );
}
