import { WorkspaceHeader } from "../ui";

export const metadata = { title: "پیشنهادهای اهدا · هم‌سفره" };

export default function OffersPage() {
  return (
    <main>
      <WorkspaceHeader />
      <section className="surface message">
        <h1>پیشنهادهای اهدا</h1>
        <p>اهداکنندگان غذای مازاد را ثبت می‌کنند و نتیجه بررسی و پرس‌های باقی‌مانده را پیگیری می‌کنند.</p>
        <p>این بخش هنوز آماده نیست.</p>
      </section>
    </main>
  );
}
