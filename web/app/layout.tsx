import type { ReactNode } from "react";
import "@fontsource-variable/vazirmatn";
import "./style.css";

export const metadata = { title: "هم‌سفره · هماهنگی غذای مازاد" };

export default function Layout({ children }: { children: ReactNode }) {
  return (
    <html lang="fa" dir="rtl">
      <body>{children}</body>
    </html>
  );
}
