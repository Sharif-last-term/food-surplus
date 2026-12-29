import { WorkspaceHeader } from "../ui";

export const metadata = { title: "تخصیص · هم‌سفره" };

export default function AllocationsPage() {
  return (
    <main>
      <WorkspaceHeader />
      <section className="surface message">
        <h1>تخصیص</h1>
        <p>هماهنگ‌کنندگان، پیشنهادهای تأییدشده را به درخواست‌های باز تخصیص می‌دهند.</p>
        <p>این بخش هنوز آماده نیست.</p>
      </section>
    </main>
  );
}
