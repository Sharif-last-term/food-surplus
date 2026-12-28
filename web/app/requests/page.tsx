import InstitutionRequests from "./institution-requests";

export const metadata = { title: "درخواست‌های غذا · هماهنگی غذای مازاد" };

export default function RequestsPage() {
  return (
    <main>
      <h1>درخواست‌های غذا</h1>
      <InstitutionRequests />
    </main>
  );
}
