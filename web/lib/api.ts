export class ApiError extends Error {
  constructor(
    readonly status: number,
    message: string,
  ) {
    super(message);
  }
}

/** Call the API with the session cookie. Throws ApiError with a message that can be shown to the user. */
export async function api<T>(path: string, body?: unknown): Promise<T> {
  const response = await fetch(`/api${path}`, {
    method: body === undefined ? "GET" : "POST",
    headers: body === undefined ? undefined : { "Content-Type": "application/json" },
    body: body === undefined ? undefined : JSON.stringify(body),
    cache: "no-store",
    signal: AbortSignal.timeout(8000),
  });
  const data = await response.json().catch(() => null);
  if (!response.ok) {
    // FastAPI sends a string for our errors and a list for field validation.
    const detail = data?.detail;
    // shortcut: field errors are English, so show one Persian message; name the field when forms arrive (P06)
    const message = Array.isArray(detail) ? "اطلاعات واردشده معتبر نیست." : detail;
    throw new ApiError(response.status, message ?? "مشکلی پیش آمد. دوباره تلاش کنید.");
  }
  return data as T;
}
