import assert from "node:assert/strict";
import { test } from "node:test";
import { summarize } from "./portions.ts";

test("totals count portions across requests and round the allocated percentage", () => {
  assert.deepEqual(
    summarize([
      { portions: 60, outstanding_portions: 20 },
      { portions: 35, outstanding_portions: 35 },
      { portions: 120, outstanding_portions: 0 },
    ]),
    { total: 215, remaining: 55, allocated: 160, percent: 74 },
  );
});

test("an empty list has no allocation or invalid percentage", () => {
  assert.deepEqual(summarize([]), { total: 0, remaining: 0, allocated: 0, percent: 0 });
});
