import "./globals.css";
import type { ReactNode } from "react";

export const metadata = {
  title: "PR Agency RAG",
  description: "Find best-fit media and influencer profiles",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body className="min-h-screen">{children}</body>
    </html>
  );
}
