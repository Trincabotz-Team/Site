"use client";

import { useState, useEffect } from "react";
import Link from "next/link";
import Image from "next/image";
import { Volume2, VolumeX, Menu, X, Cpu, Home, Info, Trophy, Handshake, Sun, Moon, Contrast, Globe } from "lucide-react";

type AppTheme = "dark" | "midnight" | "light";
type AppLang = "pt" | "en" | "es";

export default function Navbar() {
  const [scrolled, setScrolled] = useState(false);
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [soundEnabled, setSoundEnabled] = useState(false);
  const [activeSection, setActiveSection] = useState("hero");
  const [theme, setTheme] = useState<AppTheme>("dark");
  const [lang, setLang] = useState<AppLang>("pt");

  useEffect(() => {
    // Read saved theme
    try {
      const saved = (localStorage.getItem("tb_theme") as AppTheme) || "dark";
      setTheme(saved);
      applyThemeClasses(saved);
    } catch {}

    // Read saved lang
    try {
      const savedLang = (localStorage.getItem("tb_lang") as AppLang) || "pt";
      setLang(savedLang);
    } catch {}

    const handleScroll = () => {
      setScrolled(window.scrollY > 40);
    };
    window.addEventListener("scroll", handleScroll);

    // Track active section for mobile dock
    const sectionIds = ["hero", "sobre", "projetos", "acoes", "parcerias"];
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            setActiveSection(entry.target.id);
          }
        });
      },
      { threshold: 0.25 }
    );

    sectionIds.forEach((id) => {
      const el = document.getElementById(id);
      if (el) observer.observe(el);
    });

    return () => {
      window.removeEventListener("scroll", handleScroll);
      observer.disconnect();
    };
  }, []);

  const applyThemeClasses = (t: AppTheme) => {
    const d = document.documentElement;
    const b = document.body;
    d.classList.remove("theme-dark", "theme-midnight", "theme-light", "dark");
    b.classList.remove("theme-dark", "theme-midnight", "theme-light", "dark");

    if (t === "midnight") {
      d.classList.add("dark", "theme-dark", "theme-midnight");
      b.classList.add("dark", "theme-dark", "theme-midnight");
    } else if (t === "light") {
      d.classList.add("theme-light");
      b.classList.add("theme-light");
    } else {
      d.classList.add("dark", "theme-dark");
      b.classList.add("dark", "theme-dark");
    }
  };

  const cycleTheme = () => {
    const cycle: Record<AppTheme, AppTheme> = {
      dark: "midnight",
      midnight: "light",
      light: "dark",
    };
    const next = cycle[theme] || "dark";
    setTheme(next);
    applyThemeClasses(next);
    try {
      localStorage.setItem("tb_theme", next);
    } catch {}
    playMechanicalClick();
  };

  // Web Audio subtle mechanical feedback on click
  const playMechanicalClick = () => {
    if (!soundEnabled) return;
    try {
      const audioCtx = new (
        window.AudioContext ||
        (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext
      )();
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = "sawtooth";
      osc.frequency.setValueAtTime(140, audioCtx.currentTime);
      osc.frequency.exponentialRampToValueAtTime(40, audioCtx.currentTime + 0.08);
      gain.gain.setValueAtTime(0.12, audioCtx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + 0.08);
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start();
      osc.stop(audioCtx.currentTime + 0.08);
    } catch {
      // AudioContext not allowed
    }
  };

  const navLinks = [
    { label: "Início", href: "#hero" },
    { label: "Sobre", href: "#sobre" },
    { label: "Projetos", href: "#projetos" },
    { label: "Ações & Eventos", href: "#acoes" },
    { label: "Parcerias", href: "#parcerias" },
    { label: "Equipe & PS", href: "#equipe" },
  ];

  const cycleLang = () => {
    const cycle: Record<AppLang, AppLang> = {
      pt: "en",
      en: "es",
      es: "pt",
    };
    const next = cycle[lang] || "pt";
    setLang(next);
    try {
      localStorage.setItem("tb_lang", next);
    } catch {}
    playMechanicalClick();
  };

  const langLabels: Record<AppLang, string> = {
    pt: "PT",
    en: "EN",
    es: "ES",
  };

  const langTitles: Record<AppLang, string> = {
    pt: "Idioma: Português (Clique para alternar)",
    en: "Language: English (Click to toggle)",
    es: "Idioma: Español (Haga clic para cambiar)",
  };

  const themeLabels: Record<AppTheme, string> = {
    dark: "Noite",
    midnight: "OLED",
    light: "Claro",
  };

  return (
    <>
      <header
        className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${
          scrolled
            ? "bg-background/90 backdrop-blur-md border-b border-surface-border py-2.5 shadow-2xl"
            : "bg-transparent py-4"
        }`}
      >
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between">
            {/* LOGO */}
            <Link
              href="#hero"
              onClick={playMechanicalClick}
              className="flex items-center gap-3 group"
            >
              <div className="relative h-10 w-28 sm:w-36 transition-transform duration-300 group-hover:scale-105">
                <Image
                  src="/assets/logos/logo_inline.png"
                  alt="Logo Trincabotz CEFET-MG"
                  fill
                  className="object-contain filter drop-shadow-[0_0_12px_rgba(236,49,54,0.4)]"
                  priority
                />
              </div>
            </Link>

            {/* DESKTOP NAV LINKS */}
            <nav className="hidden md:flex items-center gap-1 lg:gap-2">
              {navLinks.map((item) => (
                <a
                  key={item.label}
                  href={item.href}
                  onClick={playMechanicalClick}
                  className="touch-target px-3 py-2 text-xs font-mono uppercase tracking-wider text-titanium-300 hover:text-white transition-colors relative group"
                >
                  {item.label}
                  <span className="absolute bottom-1 left-3 right-3 h-[2px] bg-primary scale-x-0 group-hover:scale-x-100 transition-transform origin-left duration-200" />
                </a>
              ))}
            </nav>

            {/* RIGHT ACTIONS */}
            <div className="flex items-center gap-2 sm:gap-3">
              {/* LANGUAGE TOGGLE BUTTON (TRILINGUAL: PT, EN, ES) */}
              <button
                type="button"
                onClick={cycleLang}
                title={langTitles[lang]}
                aria-label="Alternar Idioma"
                className="px-2.5 py-1.5 rounded-lg border border-surface-border bg-surface-raised/80 hover:border-titanium-400 text-titanium-300 hover:text-white transition-all flex items-center gap-1.5 text-xs font-mono active:scale-95"
              >
                <Globe className="w-3.5 h-3.5" />
                <span className="text-[11px] uppercase tracking-wider font-semibold">
                  {langLabels[lang]}
                </span>
              </button>

              {/* THEME TOGGLE BUTTON (CYCLIC THEME ENGINE SPEC) */}
              <button
                type="button"
                onClick={cycleTheme}
                title={`Tema atual: ${themeLabels[theme]} (Clique para alternar)`}
                aria-label="Alternar Tema de Visualização"
                className="px-2.5 py-1.5 rounded-lg border border-surface-border bg-surface-raised/80 hover:border-titanium-400 text-titanium-300 hover:text-white transition-all flex items-center gap-1.5 text-xs font-mono active:scale-95"
              >
                {theme === "light" && <Sun className="w-3.5 h-3.5 text-primary" />}
                {theme === "dark" && <Moon className="w-3.5 h-3.5" />}
                {theme === "midnight" && <Contrast className="w-3.5 h-3.5 text-white" />}
                <span className="hidden sm:inline text-[11px] uppercase tracking-wider font-semibold">
                  {themeLabels[theme]}
                </span>
              </button>

              {/* AUDIO SFX TOGGLE */}
              <button
                type="button"
                onClick={() => {
                  const nextState = !soundEnabled;
                  setSoundEnabled(nextState);
                  if (nextState) playMechanicalClick();
                }}
                title={soundEnabled ? "Desativar áudio mecânico" : "Ativar áudio mecânico"}
                className={`p-2 rounded border transition-all ${
                  soundEnabled
                    ? "bg-primary/20 border-primary text-primary shadow-[0_0_10px_rgba(236,49,54,0.3)]"
                    : "bg-surface-raised border-surface-border text-titanium-400 hover:text-white hover:border-titanium-400"
                }`}
              >
                {soundEnabled ? (
                  <Volume2 className="w-4 h-4" />
                ) : (
                  <VolumeX className="w-4 h-4" />
                )}
              </button>

              {/* SEJA PARCEIRO CTA */}
              <a
                href="#parcerias"
                onClick={playMechanicalClick}
                className="hidden sm:inline-flex items-center gap-2 px-4 py-2 rounded text-xs font-mono font-bold uppercase tracking-wider bg-primary hover:bg-primary-hover text-white transition-all shadow-[0_0_20px_rgba(236,49,54,0.4)] hover:shadow-[0_0_30px_rgba(236,49,54,0.6)] active:scale-95"
              >
                <Cpu className="w-3.5 h-3.5" />
                <span>Seja Parceiro</span>
              </a>

              {/* MOBILE MENU TOGGLE */}
              <button
                type="button"
                onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
                className="md:hidden p-2 text-titanium-300 hover:text-white active:scale-95"
                aria-label="Abrir menu"
              >
                {mobileMenuOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
              </button>
            </div>
          </div>

          {/* MOBILE DROPDOWN */}
          {mobileMenuOpen && (
            <div className="md:hidden mt-4 pt-4 border-t border-surface-border bg-surface/95 backdrop-blur-xl rounded-lg p-4 space-y-3">
              {navLinks.map((item) => (
                <a
                  key={item.label}
                  href={item.href}
                  onClick={() => {
                    playMechanicalClick();
                    setMobileMenuOpen(false);
                  }}
                  className="block text-sm font-mono uppercase tracking-wider text-titanium-300 hover:text-primary py-1.5"
                >
                  {item.label}
                </a>
              ))}
              <div className="pt-2">
                <a
                  href="#parcerias"
                  onClick={() => setMobileMenuOpen(false)}
                  className="block text-center py-2.5 rounded bg-primary text-white font-mono font-bold text-xs uppercase active:scale-95"
                >
                  Seja Parceiro
                </a>
              </div>
            </div>
          )}
        </div>
      </header>

      {/* MOBILE FLOATING THUMB DOCK (DIRETRIZ 2.3 · ZONA DO POLEGAR · 44x44px) */}
      <nav
        id="mobile-dock"
        aria-label="Navegação rápida móvel"
        className="md:hidden fixed bottom-3 inset-x-3 z-40 flex items-center justify-around px-2 py-1.5 rounded-2xl bg-[#0D0E12]/90 backdrop-blur-xl border border-white/10 shadow-[0_12px_32px_rgba(0,0,0,0.85)] pb-[calc(0.4rem+env(safe-area-inset-bottom,0px))]"
      >
        <a
          href="#hero"
          onClick={playMechanicalClick}
          className={`flex flex-col items-center justify-center w-14 h-11 text-titanium-400 hover:text-white transition-all active:scale-95 ${
            activeSection === "hero" ? "text-white bg-primary/20 border border-primary/40 rounded-xl" : ""
          }`}
        >
          <Home className={`w-4 h-4 ${activeSection === "hero" ? "text-primary" : ""}`} />
          <span className="text-[9px] font-mono uppercase tracking-wider mt-0.5">Início</span>
        </a>

        <a
          href="#sobre"
          onClick={playMechanicalClick}
          className={`flex flex-col items-center justify-center w-14 h-11 text-titanium-400 hover:text-white transition-all active:scale-95 ${
            activeSection === "sobre" ? "text-white bg-primary/20 border border-primary/40 rounded-xl" : ""
          }`}
        >
          <Info className={`w-4 h-4 ${activeSection === "sobre" ? "text-primary" : ""}`} />
          <span className="text-[9px] font-mono uppercase tracking-wider mt-0.5">Sobre</span>
        </a>

        <a
          href="#projetos"
          onClick={playMechanicalClick}
          className={`flex flex-col items-center justify-center w-14 h-11 text-titanium-400 hover:text-white transition-all active:scale-95 ${
            activeSection === "projetos" ? "text-white bg-primary/20 border border-primary/40 rounded-xl" : ""
          }`}
        >
          <Cpu className={`w-4 h-4 ${activeSection === "projetos" ? "text-primary" : ""}`} />
          <span className="text-[9px] font-mono uppercase tracking-wider mt-0.5">Robôs</span>
        </a>

        <a
          href="#acoes"
          onClick={playMechanicalClick}
          className={`flex flex-col items-center justify-center w-14 h-11 text-titanium-400 hover:text-white transition-all active:scale-95 ${
            activeSection === "acoes" ? "text-white bg-primary/20 border border-primary/40 rounded-xl" : ""
          }`}
        >
          <Trophy className={`w-4 h-4 ${activeSection === "acoes" ? "text-primary" : ""}`} />
          <span className="text-[9px] font-mono uppercase tracking-wider mt-0.5">Ações</span>
        </a>

        <a
          href="#parcerias"
          onClick={playMechanicalClick}
          className={`flex flex-col items-center justify-center w-14 h-11 text-titanium-400 hover:text-white transition-all active:scale-95 ${
            activeSection === "parcerias" ? "text-white bg-primary/20 border border-primary/40 rounded-xl" : ""
          }`}
        >
          <Handshake className={`w-4 h-4 ${activeSection === "parcerias" ? "text-primary" : ""}`} />
          <span className="text-[9px] font-mono uppercase tracking-wider mt-0.5">Apoio</span>
        </a>
      </nav>
    </>
  );
}
