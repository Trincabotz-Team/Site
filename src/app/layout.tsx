import type { Metadata } from "next";
import { Inter, Orbitron, JetBrains_Mono } from "next/font/google";
import "./globals.css";
import SmoothScroll from "@/components/SmoothScroll";
import Navbar from "@/components/Navbar";
import Footer from "@/components/Footer";
import WebGLCanvas from "@/components/WebGLCanvas";
import { Analytics } from "@vercel/analytics/next";
import { SpeedInsights } from "@vercel/speed-insights/next";

const inter = Inter({
  subsets: ["latin"],
  variable: "--font-inter",
  display: "swap",
});

const orbitron = Orbitron({
  subsets: ["latin"],
  variable: "--font-orbitron",
  display: "swap",
});

const jetbrainsMono = JetBrains_Mono({
  subsets: ["latin"],
  variable: "--font-jetbrains",
  display: "swap",
});

export const metadata: Metadata = {
  title: "Trincabotz CEFET-MG | Equipe de Robótica de Competição",
  description:
    "Equipe oficial de robótica de competição do CEFET-MG. Projetando e pilotando robôs de combate e autônomos de alta performance desde 2004. Beware of the dog!",
  keywords: [
    "Trincabotz",
    "CEFET-MG",
    "Robótica de Combate",
    "BattleBots",
    "RoboCore",
    "Seguidor de Linha",
    "Celeritas",
    "Asterion",
    "Engenharia",
  ],
  authors: [{ name: "Trincabotz CEFET-MG" }],
  icons: {
    icon: "/assets/logos/favicon.png",
  },
  openGraph: {
    title: "Trincabotz CEFET-MG | Robótica de Competição",
    description: "Duas décadas de aço, fogo e engenharia de combate. Beware of the dog!",
    url: "https://trincabotz.com.br",
    siteName: "Trincabotz CEFET-MG",
    locale: "pt_BR",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="pt-BR"
      className={`${inter.variable} ${orbitron.variable} ${jetbrainsMono.variable} dark`}
    >
      <body className="bg-background text-titanium-100 antialiased selection:bg-primary selection:text-white font-sans min-h-screen relative">
        <SmoothScroll>
          {/* THREE.JS WEBGL CANVAS PARTICLES & SHOCKWAVES IN BACKGROUND */}
          <WebGLCanvas />

          {/* TOP HUD NAVIGATION */}
          <Navbar />

          {/* MAIN PAGE CONTENT */}
          <main className="relative z-10">{children}</main>

          {/* FOOTER */}
          <Footer />
        </SmoothScroll>
        <Analytics />
        <SpeedInsights />
      </body>
    </html>
  );
}
