"use client";

import { useEffect, useState } from "react";
import { api } from "../lib/api";

type Status = "checking" | "ready" | "offline";

const message = {
  checking: "در حال بررسی اتصال…",
  ready: "همه سرویس‌ها متصل‌اند",
  offline: "اتصال برقرار نیست",
};

export default function Home() {
  const [status, setStatus] = useState<Status>("checking");

  async function check() {
    setStatus("checking");
    try {
      const health = await api<{ status: string }>("/health");
      setStatus(health.status === "ready" ? "ready" : "offline");
    } catch {
      setStatus("offline");
    }
  }

  useEffect(() => {
    void check();
  }, []);

  return (
    <main>
      <section>
        <p className="label">وضعیت سرویس</p>
        <h1 className={`status ${status}`} role="status">
          {message[status]}
        </h1>
        <p>
          {status === "offline"
            ? "اتصال API و PostgreSQL را بررسی کنید و دوباره تلاش کنید."
            : "این صفحه اتصال برنامه وب به پایگاه داده را از مسیر API بررسی می‌کند."}
        </p>
        <button disabled={status === "checking"} onClick={check}>
          بررسی دوباره
        </button>
      </section>
      <a href="/docs">مستندات API ↖</a>
    </main>
  );
}
