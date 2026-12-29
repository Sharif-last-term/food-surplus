"use client";

import Link from "next/link";
import { useEffect, useRef, useState, type FormEvent } from "react";
import { api, ApiError } from "../../lib/api";
import { Brand, Icon } from "../ui";
import { showInvalidField } from "../validation";
import styles from "./account.module.css";

const roles = {
  institution: "مؤسسه دریافت‌کننده",
  donor: "اهداکننده",
  reviewer: "کارشناس کنترل سلامت غذا",
  coordinator: "هماهنگ‌کننده",
  driver: "راننده",
  admin: "مدیر سامانه",
};

type Account = { id: number; role: keyof typeof roles };

function message(error: unknown) {
  return error instanceof ApiError ? error.message : "ارتباط با سرور برقرار نشد. دوباره تلاش کنید.";
}

export default function AccountForm() {
  const [account, setAccount] = useState<Account | null>(null);
  const [register, setRegister] = useState(false);
  const display = useRef<HTMLInputElement>(null);
  const [role, setRole] = useState("");
  const [visible, setVisible] = useState(false);

  const [busy, setBusy] = useState(true);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");

  function switchMode(signUp: boolean, selectedRole = "") {
    setRegister(signUp);
    setRole(selectedRole);
    setVisible(false);
    setError("");
    setNotice("");
  }

  useEffect(() => {
    let ignore = false;
    api<Account>("/me")
      .then((user) => {
        if (!ignore) setAccount(user);
      })
      .catch((reason) => {
        if (!ignore && !(reason instanceof ApiError && reason.status === 401)) setError(message(reason));
      })
      .finally(() => {
        if (!ignore) setBusy(false);
      });
    return () => {
      ignore = true;
    };
  }, []);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = event.currentTarget;
    const data = Object.fromEntries(new FormData(form));
    setBusy(true);
    setError("");
    setNotice("");
    try {
      if (account) {
        await api("/sign-out", {});
        setAccount(null);
        setNotice("از حساب خارج شدید.");
      } else if (register) {
        const created = await api<Account>("/accounts", data);
        if (!created) throw new Error();
        form.reset();
        switchMode(false);
        setNotice("حساب ساخته شد. با ایمیل و گذرواژه وارد شوید.");
      } else {
        const user = await api<Account>("/sessions", data);
        if (!user) throw new Error();
        setVisible(false);
        setAccount(user);
      }
    } catch (reason) {
      if (account && reason instanceof ApiError && reason.status === 401) {
        setAccount(null);
        setNotice("نشست شما پایان یافته است.");
      } else {
        setError(message(reason));
      }
    } finally {
      setBusy(false);
    }
  }

  function chooseRole(value: string) {
    switchMode(true, value);
    requestAnimationFrame(() => display.current?.focus());
  }

  return (
    <main className={styles.entry}>
      <div className={styles.welcome}>
        <Brand />
        <h1>یک سفره، سهم همه</h1>
        <p>در هم‌سفره، غذای مازاد خود را اهدا کنید یا برای مؤسسه‌تان به اندازهٔ نیاز غذا درخواست کنید.</p>
        {!account && (
          <div className={styles.paths}>
            <button disabled={busy} aria-pressed={role === "donor"} onClick={() => chooseRole("donor")}>
              <Icon name="bowl" />
              <span>
                غذا اهدا می‌کنم<small>ثبت‌نام به‌عنوان اهداکننده</small>
              </span>
              <Icon name="arrow" />
            </button>
            <button
              disabled={busy}
              aria-pressed={role === "institution"}
              onClick={() => chooseRole("institution")}
            >
              <Icon name="org" />
              <span>
                برای مؤسسه غذا می‌خواهم<small>ثبت‌نام به‌عنوان مؤسسه</small>
              </span>
              <Icon name="arrow" />
            </button>
          </div>
        )}
      </div>
      <section className={`surface ${styles.account}`} aria-busy={busy}>
        <h2>حساب کاربری</h2>
        {!account && (
          <div className="segments" role="group" aria-label="حساب کاربری">
            <button disabled={busy} aria-pressed={!register} onClick={() => register && switchMode(false)}>
              ورود
            </button>
            <button disabled={busy} aria-pressed={register} onClick={() => !register && switchMode(true)}>
              ثبت‌نام
            </button>
          </div>
        )}
        <form
          onInvalid={(event) => showInvalidField(event, setError)}
          onInput={() => setError("")}
          onSubmit={submit}
          key={account ? "account" : register ? "register" : "login"}
        >
          {account ? (
            <>
              <strong>{roles[account.role]}</strong>
              {(account.role === "institution" || account.role === "coordinator") && (
                <Link className="primary" href="/requests/">
                  {account.role === "institution" ? "ثبت و پیگیری درخواست‌های غذا" : "درخواست‌های باز"}
                  <Icon name="arrow" />
                </Link>
              )}
              <button className="secondary" disabled={busy}>
                خروج از حساب
              </button>
            </>
          ) : (
            <fieldset disabled={busy}>
              {register && (
                <>
                  <label>
                    نام نمایشی
                    <input
                      ref={display}
                      name="display_name"
                      required
                      maxLength={500}
                      autoComplete="nickname"
                    />
                  </label>
                  <label>
                    نوع حساب
                    <select
                      name="role"
                      required
                      value={role}
                      onChange={(event) => setRole(event.target.value)}
                    >
                      <option value="" disabled>
                        انتخاب کنید
                      </option>
                      <option value="donor">{roles.donor}</option>
                      <option value="institution">{roles.institution}</option>
                    </select>
                  </label>
                </>
              )}
              <div>
                <label htmlFor="email">ایمیل</label>
                <div className={styles.control}>
                  <Icon name="mail" />
                  <input
                    id="email"
                    type="email"
                    name="email"
                    dir="ltr"
                    spellCheck={false}
                    placeholder="name@example.com"
                    autoComplete="username"
                    required
                    maxLength={254}
                  />
                </div>
              </div>
              <div>
                <label htmlFor="password">گذرواژه</label>
                <div className={styles.control}>
                  <Icon name="lock" />
                  <input
                    id="password"
                    type={visible ? "text" : "password"}
                    dir="auto"
                    name="password"
                    autoComplete={register ? "new-password" : "current-password"}
                    required
                    minLength={15}
                    maxLength={256}
                    aria-describedby={register ? "hint" : undefined}
                  />
                  <button
                    type="button"
                    aria-label="نمایش گذرواژه"
                    aria-pressed={visible}
                    onClick={() => setVisible(!visible)}
                  >
                    <Icon name="eye" />
                  </button>
                </div>
                {register && <small id="hint">گذرواژه باید بین ۱۵ و ۲۵۶ نویسه باشد.</small>}
              </div>
            </fieldset>
          )}
          {error && <p role="alert">{error}</p>}
          {notice && <p role="status">{notice}</p>}
          {!account && (
            <button className="primary" disabled={busy}>
              {register ? "ساخت حساب" : "ورود به حساب"}
              <Icon name="arrow" />
            </button>
          )}
        </form>
        {!account && (
          <small className={styles.note}>
            <Icon name="shield" />
            فقط غذای تأییدشده توسط کارشناس تخصیص می‌یابد.
          </small>
        )}
      </section>
    </main>
  );
}
