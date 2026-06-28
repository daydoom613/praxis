"use client";

import { DomainProvider } from "@/lib/domain";

export function Providers({ children }: { children: React.ReactNode }) {
  return <DomainProvider>{children}</DomainProvider>;
}
