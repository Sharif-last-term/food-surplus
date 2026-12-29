import Link from "next/link";

const icons = {
  arrow: "M20 12H4m7-7-7 7 7 7",
  mail: "M5 4h14a3 3 0 0 1 3 3v10a3 3 0 0 1-3 3H5a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3ZM3 6l9 7 9-7",
  lock: "M6 10h12a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2Zm1 0V7a5 5 0 1 1 10 0v3m-5 5v2",
  eye: "M2 12Q12-4 22 12Q12 28 2 12ZM9 12a3 3 0 1 0 6 0 3 3 0 1 0-6 0",
  bowl: "M2 12h20a10 10 0 0 1-20 0Zm6 10h8M7 8c2-2-2-3 0-5m5 5c2-2-2-3 0-6m5 6c2-2-2-3 0-5",
  org: "M2 21h20M4 21V8l8-5 8 5v13M10 21v-6h4v6M9 10h.3m5.4 0h.3",
  plus: "M4 12h16M12 4v16",
  clock: "M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0M12 7v5l3 2",
  shield: "M12 2 3.5 5.5V11c0 5 4 9 8.5 11 4.5-2 8.5-6 8.5-11V5.5ZM8.5 12l2.5 2.5 5-5",
  person: "M8 7a4 4 0 1 0 8 0 4 4 0 1 0-8 0M4 21a8 7 0 0 1 16 0",
};

export function Icon({ name }: { name: keyof typeof icons }) {
  return (
    <svg className="icon" viewBox="0 0 24 24" aria-hidden="true">
      <path d={icons[name]} />
    </svg>
  );
}

export function Brand() {
  return (
    <Link href="/" className="brand">
      <svg viewBox="0 0 44 44" aria-hidden="true">
        <path fill="currentColor" d="M1 22h42a21 21 0 0 1-42 0M21 19Q3 20 5 4q16 0 16 15" />
        <path fill="#28ac81" d="M23 19Q22 1 40 1q0 18-17 18" />
      </svg>
      هم‌سفره
    </Link>
  );
}

export function WorkspaceHeader() {
  return (
    <header className="bar">
      <Brand />
      <Link className="secondary" href="/sign-in/">
        <Icon name="person" />
        حساب کاربری
      </Link>
    </header>
  );
}
