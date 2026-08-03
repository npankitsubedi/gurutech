import { createPageMetadata } from "@/lib/metadata";

export const metadata = createPageMetadata({
  title: "About Us",
  description:
    "Learn about Guru Technology — founded in 2018 in Kathmandu, Nepal. Discover our mission, founding team, strategic partnerships, and commitment to advancing AI solutions across South Asia.",
  path: "/about",
});

export default function AboutPage() {
  return (
    <main id="main-content">
      <h1>About Us</h1>
    </main>
  );
}
