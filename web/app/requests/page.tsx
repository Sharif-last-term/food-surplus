import { WorkspaceHeader } from "../ui";
import InstitutionRequests from "./institution-requests";

export const metadata = { title: "درخواست‌های غذا · هم‌سفره" };

export default function RequestsPage() {
  return (
    <main>
      <WorkspaceHeader />
      <InstitutionRequests />
    </main>
  );
}
