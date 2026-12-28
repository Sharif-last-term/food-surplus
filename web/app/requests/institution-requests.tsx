"use client";

import { useEffect, useState, type FormEvent, type ReactNode } from "react";
import { api, ApiError } from "../../lib/api";
import styles from "./requests.module.css";

type Profile = { address: string; contact: string };
type FoodRequest = {
  id: number;
  food_type: string;
  portions: number;
  outstanding_portions: number;
  receive_from: string;
  receive_until: string;
  status: "submitted" | "allocated";
};

const tehran = new Intl.DateTimeFormat("fa-IR", {
  timeZone: "Asia/Tehran",
  dateStyle: "medium",
  timeStyle: "short",
});

function message(error: unknown) {
  return error instanceof ApiError ? error.message : "ارتباط با سرور برقرار نشد. دوباره تلاش کنید.";
}

async function loadRequests() {
  const account = await api<{ role: string }>("/me");
  const institution = account.role === "institution";
  const [items, profile] = await Promise.all([
    api<FoodRequest[]>("/requests"),
    institution
      ? api<Profile>("/institution").catch((error) => {
          if (error instanceof ApiError && error.status === 404) return null;
          throw error;
        })
      : null,
  ]);
  if (!Array.isArray(items)) throw new Error();
  return { institution, items, profile };
}

export default function InstitutionRequests() {
  const [data, setData] = useState<Awaited<ReturnType<typeof loadRequests>> | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    let ignore = false;
    loadRequests()
      .then((result) => {
        if (!ignore) setData(result);
      })
      .catch((reason) => {
        if (!ignore) setError(message(reason));
      });
    return () => {
      ignore = true;
    };
  }, []);

  if (error) return <p role="alert">{error}</p>;
  if (!data) return <p role="status">در حال دریافت اطلاعات…</p>;

  const { institution, profile, items: requests } = data;
  return (
    <div className={styles.workspace}>
      {institution && (
        <>
          <ProfileForm profile={profile} />
          <RequestForm onSave={(saved) => setData({ ...data, items: [saved, ...requests] })} />
        </>
      )}
      <h2>{institution ? "درخواست‌های مؤسسه" : "درخواست‌های باز"}</h2>
      {!requests.length && <p>درخواستی برای نمایش وجود ندارد.</p>}
      {requests.map((item) => (
        <article key={item.id}>
          <strong>
            {item.food_type} · {item.portions.toLocaleString("fa-IR")} پرس
          </strong>
          <div>نیاز باقی‌مانده: {item.outstanding_portions.toLocaleString("fa-IR")} پرس</div>
          <div>{item.status === "allocated" ? "تخصیص‌یافته" : "ثبت‌شده"}</div>
          <div>
            {tehran.format(new Date(item.receive_from))} تا {tehran.format(new Date(item.receive_until))}
          </div>
        </article>
      ))}
    </div>
  );
}

function SaveForm({
  children,
  label,
  save,
  name,
}: {
  children: ReactNode;
  name: "profile" | "request";
  label: string;
  save: (data: Record<string, FormDataEntryValue>) => Promise<string>;
}) {
  const [busy, setBusy] = useState(false);
  const [notice, setNotice] = useState("");
  const [error, setError] = useState("");

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = event.currentTarget;
    setNotice("");
    setError("");
    setBusy(true);
    try {
      setNotice(await save(Object.fromEntries(new FormData(form))));
      if (form.name === "request") form.reset();
    } catch (reason) {
      setError(message(reason));
    } finally {
      setBusy(false);
    }
  }

  return (
    <form name={name} onSubmit={submit}>
      <fieldset disabled={busy}>{children}</fieldset>
      <button disabled={busy}>{label}</button>
      {error && <p role="alert">{error}</p>}
      {notice && <p role="status">{notice}</p>}
    </form>
  );
}

function ProfileForm({ profile }: { profile: Profile | null }) {
  return (
    <details open={!profile}>
      <summary>اطلاعات مؤسسه</summary>
      <SaveForm
        name="profile"
        label="ذخیره اطلاعات"
        save={async (data) => {
          const saved = await api<Profile>("/institution", data);
          if (!saved) throw new Error();

          return "اطلاعات مؤسسه ذخیره شد.";
        }}
      >
        <label>
          نشانی
          <input name="address" defaultValue={profile?.address} required maxLength={500} />
        </label>
        <label>
          راه ارتباطی
          <input name="contact" defaultValue={profile?.contact} required maxLength={500} />
        </label>
      </SaveForm>
    </details>
  );
}

function RequestForm({ onSave }: { onSave: (request: FoodRequest) => void }) {
  return (
    <>
      <h2>درخواست جدید</h2>
      <SaveForm
        name="request"
        label="ثبت درخواست"
        save={async (data) => {
          const { receive_from, receive_until } = data;
          if (receive_until <= receive_from) {
            throw new ApiError(422, "پایان بازه باید بعد از شروع آن باشد.");
          }
          // shortcut: Tehran is UTC+03:30 for current bookings, revisit if Iran changes its clock rules.
          const saved = await api<FoodRequest>("/requests", {
            ...data,
            receive_from: receive_from + "+03:30",
            receive_until: receive_until + "+03:30",
          });
          if (!saved) throw new Error();
          onSave(saved);
          return "درخواست غذا ثبت شد.";
        }}
      >
        <label>
          نوع غذا
          <input name="food_type" required maxLength={500} />
        </label>
        <label>
          تعداد پرس
          <input name="portions" inputMode="numeric" pattern="[0-9۰-۹٠-٩]+" required />
        </label>
        <fieldset>
          <legend>بازه دریافت به وقت تهران (تاریخ میلادی)</legend>
          <label>
            شروع
            <input type="datetime-local" name="receive_from" required />
          </label>
          <label>
            پایان
            <input type="datetime-local" name="receive_until" required />
          </label>
        </fieldset>
      </SaveForm>
    </>
  );
}
