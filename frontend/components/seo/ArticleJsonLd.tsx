import { JsonLd } from "./JsonLd";

interface ArticleJsonLdProps {
  headline: string;
  author: string;
  datePublished: string;
  description: string;
  dateModified?: string;
  image?: string;
  publisher?: {
    name: string;
    logo?: string;
  };
  url?: string;
}

/**
 * Renders Schema.org Article structured data as JSON-LD.
 * Required fields: headline, author, datePublished, description.
 * Optional: dateModified, image, publisher, url.
 */
export function ArticleJsonLd({
  headline,
  author,
  datePublished,
  description,
  dateModified,
  image,
  publisher,
  url,
}: ArticleJsonLdProps) {
  const data: Record<string, unknown> = {
    "@context": "https://schema.org",
    "@type": "Article",
    headline,
    author: {
      "@type": "Person",
      name: author,
    },
    datePublished,
    description,
  };

  if (dateModified) {
    data.dateModified = dateModified;
  }

  if (image) {
    data.image = image;
  }

  if (publisher) {
    data.publisher = {
      "@type": "Organization",
      name: publisher.name,
      ...(publisher.logo && {
        logo: {
          "@type": "ImageObject",
          url: publisher.logo,
        },
      }),
    };
  }

  if (url) {
    data.url = url;
  }

  return <JsonLd data={data} />;
}
