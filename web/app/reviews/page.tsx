import { WorkspaceHeader } from "../ui";

export const metadata = { title: "بررسی غذا · هم‌سفره" };

export default function ReviewsPage() {
  return (
    <main>
      <WorkspaceHeader />
      <section className="surface message">
        <h1>بررسی غذا</h1>
        <p>کارشناسان، پیشنهادهای در انتظار را تأیید یا با ذکر دلیل رد می‌کنند.</p>
        <p>این بخش هنوز آماده نیست.</p>
      </section>
    </main>
  );
}
