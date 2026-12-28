import { WorkspaceHeader } from "./ui";
import Link from "next/link";

export const metadata = { title: "صفحه پیدا نشد · هم‌سفره" };

export default function NotFound() {
  return (
    <main>
      <WorkspaceHeader />
      <section className="surface message">
        <h1>صفحه پیدا نشد</h1>
        <p>نشانی را بررسی کنید یا به صفحه اصلی برگردید.</p>
        <Link href="/">بازگشت به صفحه اصلی</Link>
      </section>
    </main>
  );
}
