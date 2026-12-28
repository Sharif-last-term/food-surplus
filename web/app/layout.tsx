import Link from "next/link";
import type { ReactNode } from "react";
import "@fontsource-variable/vazirmatn";
import "./style.css";

export const metadata = { title: "هماهنگی غذای مازاد" };

const pages = [
  ["/offers/", "پیشنهادهای اهدا"],
  ["/requests/", "درخواست‌های غذا"],
  ["/reviews/", "بررسی غذا"],
  ["/allocations/", "تخصیص"],
  ["/sign-in/", "حساب کاربری"],
];

export default function Layout({ children }: { children: ReactNode }) {
  return (
    <html lang="fa" dir="rtl">
      <body>
        <header>
          <Link href="/">هماهنگی غذای مازاد</Link>
          <nav aria-label="منوی اصلی">
            {pages.map(([href, label]) => (
              <Link key={href} href={href}>
                {label}
              </Link>
            ))}
          </nav>
        </header>
        {children}
      </body>
    </html>
  );
}
