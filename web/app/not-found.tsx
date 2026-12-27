import Link from "next/link";

export const metadata = { title: "صفحه پیدا نشد · هماهنگی غذای مازاد" };

export default function NotFound() {
  return (
    <main>
      <h1>صفحه پیدا نشد</h1>
      <p>نشانی را بررسی کنید یا به صفحه اصلی برگردید.</p>
      <Link href="/">بازگشت به صفحه اصلی</Link>
    </main>
  );
}
