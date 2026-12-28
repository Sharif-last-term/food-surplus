"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import AccountForm from "./sign-in/account-form";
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
    <div className="home">
      <AccountForm />
      <footer>
        <div>
          <span className={`status ${status}`} role="status">
            {message[status]}
          </span>
          <button disabled={status === "checking"} onClick={check}>
            بررسی دوباره
          </button>
        </div>
        <nav aria-label="منوی اصلی">
          <Link href="/offers/">پیشنهادهای اهدا</Link>
          <Link href="/requests/">درخواست‌های غذا</Link>
          <Link href="/reviews/">بررسی غذا</Link>
          <Link href="/allocations/">تخصیص</Link>
          <Link href="/sign-in/">حساب کاربری</Link>
          <a href="/docs">مستندات API</a>
        </nav>
      </footer>
    </div>
  );
}
