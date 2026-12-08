"use client";

import { FormEvent, useState } from "react";
import { ArrowRight, CheckCircle2 } from "lucide-react";
import { apiPost } from "@/lib/api-client";

interface ContactFormResponse {
  success: boolean;
  message: string;
}

export function ContactForm() {
  const [status, setStatus] = useState<"idle" | "sending" | "success" | "error">("idle");
  const [message, setMessage] = useState("");

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setStatus("sending");
    setMessage("");
    const form = event.currentTarget;
    const formData = new FormData(form);

    try {
      const result = await apiPost<ContactFormResponse>("/api/v1/contact/", {
        name: formData.get("name"),
        email: formData.get("email"),
        subject: formData.get("subject"),
        message: formData.get("message"),
      });
      form.reset();
      setStatus("success");
      setMessage(result.message);
    } catch (error) {
      setStatus("error");
      setMessage(error instanceof Error ? error.message : "Unable to send your message.");
    }
  }

  return (
    <form
      onSubmit={handleSubmit}
      className="rounded-[8px] border p-6 sm:p-8"
      style={{ borderColor: "var(--color-border)", background: "var(--color-surface-1)" }}
    >
      <div className="mb-6">
        <p className="text-[11px] font-semibold uppercase tracking-[0.16em]" style={{ color: "var(--color-red)" }}>
          Send a brief
        </p>
        <h2 className="mt-3 text-3xl font-semibold" style={{ color: "var(--color-text-primary)" }}>
          Put the problem on the table.
        </h2>
      </div>
      <div className="grid gap-4 sm:grid-cols-2">
        <label className="text-sm font-medium" style={{ color: "var(--color-text-primary)" }}>
          Name
          <input required name="name" maxLength={100} className="mt-2 w-full rounded-[8px] border px-3 py-3 text-sm" style={{ borderColor: "var(--color-border)" }} />
        </label>
        <label className="text-sm font-medium" style={{ color: "var(--color-text-primary)" }}>
          Work email
          <input required type="email" name="email" className="mt-2 w-full rounded-[8px] border px-3 py-3 text-sm" style={{ borderColor: "var(--color-border)" }} />
        </label>
      </div>
      <label className="mt-4 block text-sm font-medium" style={{ color: "var(--color-text-primary)" }}>
        Subject
        <input required name="subject" maxLength={200} className="mt-2 w-full rounded-[8px] border px-3 py-3 text-sm" style={{ borderColor: "var(--color-border)" }} />
      </label>
      <label className="mt-4 block text-sm font-medium" style={{ color: "var(--color-text-primary)" }}>
        Message
        <textarea required name="message" maxLength={5000} rows={6} className="mt-2 w-full resize-y rounded-[8px] border px-3 py-3 text-sm" style={{ borderColor: "var(--color-border)" }} />
      </label>
      <div className="mt-5 flex flex-wrap items-center gap-4">
        <button disabled={status === "sending"} type="submit" className="inline-flex items-center gap-2 rounded-[8px] px-5 py-3 text-sm font-semibold text-white disabled:opacity-60" style={{ background: "var(--gradient-brand)" }}>
          {status === "sending" ? "Sending..." : "Send message"}
          <ArrowRight size={15} aria-hidden="true" />
        </button>
        {status === "success" && <p className="inline-flex items-center gap-2 text-sm font-medium" style={{ color: "var(--color-green)" }}><CheckCircle2 size={16} />{message}</p>}
        {status === "error" && <p role="alert" className="text-sm font-medium" style={{ color: "var(--color-red)" }}>{message}</p>}
      </div>
    </form>
  );
}
