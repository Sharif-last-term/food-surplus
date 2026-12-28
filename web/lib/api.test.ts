import assert from "node:assert/strict";
import { afterEach, mock, test } from "node:test";
import { api, ApiError } from "./api.ts";

afterEach(() => mock.restoreAll());

function respond(response: () => Promise<Response>) {
  return mock.method(globalThis, "fetch", response);
}

function fails(status: number, message: string) {
  return (error: unknown) => {
    assert.ok(error instanceof ApiError);
    assert.deepEqual([error.status, error.message], [status, message]);
    return true;
  };
}

test("sends the body as JSON and returns the data", async () => {
  const fetch = respond(async () => Response.json({ id: 41 }, { status: 201 }));
  assert.deepEqual(await api("/offers", { portions: 30 }), { id: 41 });
  const [url, options] = fetch.mock.calls[0].arguments as unknown as [string, RequestInit];
  assert.deepEqual([url, options.method, options.body], ["/api/offers", "POST", '{"portions":30}']);
});

test("accepts an empty response", async () => {
  respond(async () => new Response(null, { status: 204 }));
  assert.equal(await api("/sign-out", {}), null);
});

test("shows the server's message", async () => {
  respond(async () => Response.json({ detail: "ابتدا وارد شوید." }, { status: 401 }));
  await assert.rejects(api("/me"), fails(401, "ابتدا وارد شوید."));
});

test("replaces English field errors", async () => {
  respond(async () => Response.json({ detail: [{ msg: "Field required" }] }, { status: 422 }));
  await assert.rejects(api("/offers", {}), fails(422, "اطلاعات واردشده معتبر نیست."));
});

test("handles an error that is not JSON", async () => {
  respond(async () => new Response("Internal Server Error", { status: 500 }));
  await assert.rejects(api("/me"), fails(500, "مشکلی پیش آمد. دوباره تلاش کنید."));
});

test("explains a lost connection in Persian", async () => {
  respond(async () => {
    throw new TypeError("Failed to fetch");
  });
  await assert.rejects(api("/me"), fails(0, "ارتباط با سرور برقرار نشد. اتصال خود را بررسی کنید."));
});

test("explains a timeout in Persian, also while the body is loading", async () => {
  const timeout = new DOMException("signal timed out", "TimeoutError");
  respond(async () => new Response(new ReadableStream({ start: (stream) => stream.error(timeout) })));
  await assert.rejects(api("/me"), fails(0, "پاسخ سرور طول کشید. دوباره تلاش کنید."));
});
