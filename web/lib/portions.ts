export function summarize(requests: { portions: number; outstanding_portions: number }[]) {
  let total = 0;
  let remaining = 0;
  for (const request of requests) {
    total += request.portions;
    remaining += request.outstanding_portions;
  }
  const allocated = total - remaining;
  return { total, remaining, allocated, percent: total ? Math.round((allocated / total) * 100) : 0 };
}
