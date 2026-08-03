import type { Metadata } from "next";
import { Space_Grotesk, Inter, JetBrains_Mono } from "next/font/google";
import { LenisProvider } from "@/components/providers/LenisProvider";
import { JsonLd } from "@/components/seo/JsonLd";
import { ChatWidget } from "@/components/chatbot/ChatWidget";
import "./globals.css";

const spaceGrotesk = Space_Grotesk({
  variable: "--font-space-grotesk",
  subsets: ["latin"],
  weight: ["500", "600", "700"],
  display: "swap",
});

const inter = Inter({
  variable: "--font-inter",
  subsets: ["latin"],
  weight: ["400", "500", "600"],
  display: "swap",
});

const jetbrainsMono = JetBrains_Mono({
  variable: "--font-jetbrains-mono",
  subsets: ["latin"],
  weight: ["400", "500"],
  display: "swap",
});

export const metadata: Metadata = {
  metadataBase: new URL("https://gurutechnology.com.np"),
  title: {
    default: "Guru Technology | AI Solutions & Services",
    template: "%s | Guru Technology",
  },
  description:
    "End-to-end AI consulting, custom development, and training solutions for government, agriculture, healthcare, and enterprise sectors. Founded in 2018 in Kathmandu, Nepal.",
  openGraph: {
    type: "website",
    locale: "en_US",
    url: "https://gurutechnology.com.np",
    siteName: "Guru Technology",
    title: "Guru Technology | AI Solutions & Services",
    description:
      "End-to-end AI consulting, custom development, and training solutions for government, agriculture, healthcare, and enterprise sectors.",
    images: [{ url: "/og-image.png", width: 1200, height: 630 }],
  },
  twitter: {
    card: "summary_large_image",
    title: "Guru Technology | AI Solutions & Services",
    description:
      "End-to-end AI consulting, custom development, and training solutions for government, agriculture, healthcare, and enterprise sectors.",
    images: ["/og-image.png"],
  },
  alternates: {
    canonical: "https://gurutechnology.com.np",
  },
  robots: {
    index: true,
    follow: true,
  },
};

const organizationSchema = {
  "@context": "https://schema.org",
  "@type": "Organization",
  name: "Guru Technology",
  url: "https://gurutechnology.com.np",
  logo: "https://gurutechnology.com.np/logo.png",
  foundingDate: "2018",
  description:
    "AI consulting, custom development, and training solutions for government, agriculture, healthcare, and enterprise sectors.",
  contactPoint: {
    "@type": "ContactPoint",
    contactType: "customer service",
    url: "https://gurutechnology.com.np/contact",
  },
  address: {
    "@type": "PostalAddress",
    addressLocality: "Kathmandu",
    addressCountry: "NP",
  },
};

const webSiteSchema = {
  "@context": "https://schema.org",
  "@type": "WebSite",
  name: "Guru Technology",
  url: "https://gurutechnology.com.np",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className={`dark ${spaceGrotesk.variable} ${inter.variable} ${jetbrainsMono.variable} antialiased`}
    >
      <body className={`${inter.className} min-h-full flex flex-col`}>
        {/* Skip to main content link for keyboard navigation */}
        <a
          href="#main-content"
          className="skip-to-content"
        >
          Skip to main content
        </a>
        <JsonLd data={organizationSchema} />
        <JsonLd data={webSiteSchema} />
        <LenisProvider>{children}</LenisProvider>
        <ChatWidget />
      </body>
    </html>
  );
}
