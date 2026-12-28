"use client";

import { useEffect, useRef, useState, type FormEvent, type ReactNode } from "react";
import { api, ApiError } from "../../lib/api";
import { summarize } from "../../lib/portions";
import { Icon } from "../ui";
import { showInvalidField } from "../validation";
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

const date = new Intl.DateTimeFormat("fa-IR", { timeZone: "Asia/Tehran", dateStyle: "medium" });
const time = new Intl.DateTimeFormat("fa-IR", { timeZone: "Asia/Tehran", timeStyle: "short" });
const number = (value: number) => value.toLocaleString("fa-IR");
const states = { all: "همه", submitted: "ثبت‌شده", allocated: "تخصیص‌یافته" };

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

  const [filter, setFilter] = useState("all");
  const [saved, setSaved] = useState(false);
  const dialog = useRef<HTMLDialogElement>(null);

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

  if (error)
    return (
      <div className="surface message">
        <p role="alert">{error}</p>
        <a href="/sign-in/">حساب کاربری</a>
      </div>
    );
  if (!data)
    return (
      <p className="surface message" role="status">
        در حال دریافت اطلاعات…
      </p>
    );

  const { institution, profile, items } = data;
  const { total, remaining, allocated, percent } = summarize(items);
  const shown = items.filter((item) => filter === "all" || item.status === filter);
  return (
    <>
      <div className={`bar ${styles.title}`}>
        <h1>{institution ? "درخواست‌های غذا" : "درخواست‌های باز"}</h1>
        {institution && (
          <button
            className="primary"
            onClick={() => {
              setSaved(false);
              dialog.current?.showModal();
            }}
          >
            <Icon name="plus" />
            درخواست جدید
          </button>
        )}
      </div>
      {institution && (
        <>
          <ProfileForm profile={profile} />
          <dialog ref={dialog} aria-labelledby="request-title">
            <div className="bar">
              <h2 id="request-title">درخواست جدید</h2>
              <button className={styles.close} aria-label="بستن" onClick={() => dialog.current?.close()}>
                ×
              </button>
            </div>
            <RequestForm
              onSave={(request) => {
                setData({ ...data, items: [request, ...items] });
                setFilter("all");
                dialog.current?.close();
                setSaved(true);
              }}
            />
          </dialog>
        </>
      )}
      {saved && <p role="status">درخواست غذا ثبت شد.</p>}
      <section className={`surface ${styles.totals}`} aria-label="خلاصهٔ همهٔ درخواست‌ها">
        <div
          className={styles.ring}
          style={{ background: `conic-gradient(var(--accent) ${percent}%,var(--tint) 0)` }}
        >
          <strong aria-label={`درصد تخصیص ${number(percent)}`}>{number(percent)}٪</strong>
        </div>
        <div>
          <small>کل درخواست‌ها</small>
          <b>{number(total)}</b> پرس
        </div>
        <div>
          <small>تخصیص‌یافته</small>
          <b>{number(allocated)}</b> پرس
        </div>
        <div>
          <small>نیاز باقی‌مانده</small>
          <b>{number(remaining)}</b> پرس
        </div>
      </section>
      <section
        className={`surface ${styles.list}`}
        aria-label={institution ? "درخواست‌های مؤسسه" : "درخواست‌های باز"}
      >
        <div className={`bar ${styles.tools}`}>
          {institution && (
            <div className="segments" role="group" aria-label="وضعیت درخواست">
              {Object.entries(states).map(([key, title]) => (
                <button key={key} aria-pressed={key === filter} onClick={() => setFilter(key)}>
                  {title}
                </button>
              ))}
            </div>
          )}
          <small>
            <Icon name="clock" />
            به وقت تهران
          </small>
        </div>
        <div aria-live="polite">
          {shown.length ? (
            <>
              <div className={styles.head} aria-hidden="true">
                <span>نوع غذا</span>
                <span>بازهٔ دریافت</span>
                <span>میزان تخصیص</span>
                <span>وضعیت</span>
              </div>
              {shown.map((item) => (
                <RequestRow key={item.id} item={item} />
              ))}
            </>
          ) : (
            <p className={styles.empty}>
              {items.length
                ? "درخواستی با این وضعیت پیدا نشد."
                : institution
                  ? "برای ثبت اولین درخواست، «درخواست جدید» را انتخاب کنید."
                  : "درخواست بازی وجود ندارد."}
            </p>
          )}
        </div>
      </section>
    </>
  );
}

function RequestRow({ item }: { item: FoodRequest }) {
  const start = new Date(item.receive_from);
  const end = new Date(item.receive_until);
  const filled = item.portions - item.outstanding_portions;
  return (
    <article className={styles.row}>
      <strong>
        <Icon name="bowl" />
        <bdi>{item.food_type}</bdi>
      </strong>
      <div>
        {date.format(start)}
        <small>
          {time.format(start)} تا {date.format(start) !== date.format(end) && date.format(end) + "، "}
          {time.format(end)}
        </small>
      </div>
      <div>
        <span>
          {number(filled)} از {number(item.portions)} پرس
        </span>
        <small>نیاز باقی‌مانده: {number(item.outstanding_portions)} پرس</small>
      </div>
      <span className={item.status === "submitted" ? "badge pending" : "badge"}>{states[item.status]}</span>
    </article>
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
    <form
      className={styles.form}
      name={name}
      onInvalid={(event) => showInvalidField(event, setError)}
      onInput={() => setError("")}
      onSubmit={submit}
    >
      <fieldset disabled={busy}>{children}</fieldset>
      <button className="primary" disabled={busy}>
        {busy ? "در حال ذخیره…" : label}
      </button>
      {error && <p role="alert">{error}</p>}
      {notice && <p role="status">{notice}</p>}
    </form>
  );
}

function ProfileForm({ profile }: { profile: Profile | null }) {
  return (
    <details className={styles.profile} open={!profile}>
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
        return "";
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
          <input type="datetime-local" dir="ltr" name="receive_from" required />
        </label>
        <label>
          پایان
          <input type="datetime-local" dir="ltr" name="receive_until" required />
        </label>
      </fieldset>
    </SaveForm>
  );
}
