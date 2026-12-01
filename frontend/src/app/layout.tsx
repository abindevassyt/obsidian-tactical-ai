import type { Metadata } from "next";
import { Inter, JetBrains_Mono } from "next/font/google";
import "./globals.css";

const inter = Inter({ subsets: ["latin"], variable: "--font-inter" });
const jetbrains = JetBrains_Mono({ subsets: ["latin"], variable: "--font-mono" });

export const metadata: Metadata = {
  title: "Obsidian — Tactical Strength Assured",
  description: "Obsidian: Tactical Strength Assured — Football Intelligence & Commercial Strategy AI.",
  icons: {
    icon: "obsidian-logo.jpg",
  },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${inter.variable} ${jetbrains.variable} dark`}>
      <body className="min-h-screen bg-[#090D16] text-[#F8FAFC] antialiased obsidian-grid-bg">
        {children}
      </body>
    </html>
  );
}
