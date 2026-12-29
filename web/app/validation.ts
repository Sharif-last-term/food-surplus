import type { FormEvent } from "react";

// Keep the browser's constraint checks, but report the first error in Persian.
export function showInvalidField(event: FormEvent<HTMLFormElement>, report: (message: string) => void) {
  event.preventDefault();
  const field = event.target;
  if (
    field !== event.currentTarget.querySelector("input:invalid, select:invalid, textarea:invalid") ||
    !(field instanceof HTMLElement)
  )
    return;
  field.focus();
  if (field instanceof HTMLSelectElement) return report("یک گزینه را انتخاب کنید.");
  if (field instanceof HTMLInputElement) {
    if (field.validity.typeMismatch) return report("ایمیل معتبر وارد کنید.");
    if (field.validity.tooShort) return report("گذرواژه باید دست‌کم ۱۵ نویسه باشد.");
    if (field.validity.patternMismatch) return report("تعداد پرس را با رقم وارد کنید.");
  }
  report("این قسمت را کامل کنید.");
}
