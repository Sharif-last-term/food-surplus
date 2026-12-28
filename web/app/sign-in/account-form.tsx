"use client";

import Link from "next/link";
import { useEffect, useState, type FormEvent } from "react";
import { api, ApiError } from "../../lib/api";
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
  const [busy, setBusy] = useState(true);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");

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
        setRegister(false);
        setNotice("حساب ساخته شد. با ایمیل و گذرواژه وارد شوید.");
      } else {
        const user = await api<Account>("/sessions", data);
        if (!user) throw new Error();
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

  return (
    <div className={styles.account}>
      <h1>{account ? "حساب کاربری" : register ? "ثبت‌نام" : "ورود"}</h1>
      <form onSubmit={submit} key={account ? "account" : register ? "register" : "login"}>
        <fieldset disabled={busy}>
          {account ? (
            <>
              <strong>{roles[account.role]}</strong>
              {account.role === "institution" && <Link href="/requests/">ثبت و پیگیری درخواست‌های غذا</Link>}
              <button>خروج از حساب</button>
            </>
          ) : (
            <>
              {register && (
                <>
                  <label>
                    نام نمایشی
                    <input name="display_name" required maxLength={500} />
                  </label>
                  <label>
                    نوع حساب
                    <select name="role" required defaultValue="">
                      <option value="" disabled>
                        انتخاب کنید
                      </option>
                      <option value="donor">{roles.donor}</option>
                      <option value="institution">{roles.institution}</option>
                    </select>
                  </label>
                </>
              )}
              <label>
                ایمیل
                <input type="email" name="email" dir="ltr" autoComplete="username" required maxLength={254} />
              </label>
              <label>
                گذرواژه
                <input
                  type="password"
                  dir="auto"
                  name="password"
                  autoComplete={register ? "new-password" : "current-password"}
                  required
                  minLength={15}
                  maxLength={256}
                  aria-describedby="hint"
                />
              </label>
              <small id="hint">گذرواژه باید بین ۱۵ و ۲۵۶ نویسه باشد.</small>
              <button>{register ? "ساخت حساب" : "ورود به حساب"}</button>
              <button
                type="button"
                onClick={() => {
                  setRegister(!register);
                  setError("");
                  setNotice("");
                }}
              >
                {register ? "بازگشت به ورود" : "ثبت‌نام"}
              </button>
            </>
          )}
        </fieldset>
      </form>
      {error && <p role="alert">{error}</p>}
      <p role="status">{notice}</p>
    </div>
  );
}
