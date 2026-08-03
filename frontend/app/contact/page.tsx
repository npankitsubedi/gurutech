import { createPageMetadata } from "@/lib/metadata";

export const metadata = createPageMetadata({
  title: "Contact",
  description:
    "Get in touch with Guru Technology for project inquiries, partnership opportunities, or to discuss how AI and technology solutions can transform your organization.",
  path: "/contact",
});

export default function ContactPage() {
  return (
    <main id="main-content">
      <h1>Contact Us</h1>
    </main>
  );
}
