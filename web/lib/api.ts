export class ApiError extends Error {
  readonly status: number;

  constructor(status: number, message: string) {
    super(message);
    this.status = status;
  }
}

/** fetch rejects with English browser errors. Status 0 means no complete response arrived. */
function connectionError(error: unknown) {
  const timedOut = error instanceof DOMException && error.name === "TimeoutError";
  return new ApiError(
    0,
    timedOut
      ? "پاسخ سرور طول کشید. دوباره تلاش کنید."
      : "ارتباط با سرور برقرار نشد. اتصال خود را بررسی کنید.",
  );
}

function parse(text: string) {
  try {
    return JSON.parse(text);
  } catch {
    return null;
  }
}

/** Call the API with the session cookie. Throws ApiError with a message that can be shown to the user. */
export async function api<T>(path: string, body?: unknown): Promise<T> {
  let response: Response;
  let text: string;
  try {
    response = await fetch(`/api${path}`, {
      method: body === undefined ? "GET" : "POST",
      headers: body === undefined ? undefined : { "Content-Type": "application/json" },
      body: body === undefined ? undefined : JSON.stringify(body),
      cache: "no-store",
      signal: AbortSignal.timeout(8000),
    });
    text = await response.text();
  } catch (error) {
    throw connectionError(error);
  }
  const data = parse(text);
  if (!response.ok) {
    // FastAPI sends a string for our errors and a list for field validation.
    const detail = data?.detail;
    // shortcut: field errors are English, so show one Persian message; name the field when forms arrive (P06)
    const message = Array.isArray(detail) ? "اطلاعات واردشده معتبر نیست." : detail;
    throw new ApiError(response.status, message ?? "مشکلی پیش آمد. دوباره تلاش کنید.");
  }
  return data as T;
}
