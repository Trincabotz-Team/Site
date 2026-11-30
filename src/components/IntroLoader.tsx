"use client";

import { useEffect, useState } from "react";

export default function IntroLoader() {
  const [fading, setFading] = useState(false);
  const [removed, setRemoved] = useState(false);

  useEffect(() => {
    const startFade = () => {
      setFading(true);
      setTimeout(() => setRemoved(true), 580);
    };

    const timer = setTimeout(startFade, 850);
    return () => clearTimeout(timer);
  }, []);

  if (removed) return null;

  return (
    <div
      aria-hidden="true"
      className={`fixed inset-0 z-[9999] bg-background flex flex-col items-center justify-center gap-6 transition-all duration-500 ease-[cubic-bezier(0.16,1,0.3,1)] ${
        fading ? "opacity-0 scale-[1.03] pointer-events-none" : "opacity-100 scale-100"
      }`}
    >
      <div className="relative flex items-center justify-center animate-in fade-in zoom-in-95 duration-500">
        <div className="absolute w-64 h-28 rounded-full bg-primary/25 blur-2xl animate-pulse pointer-events-none" />
        <img
          src="/assets/logos/logo_inline.png"
          alt="Trincabotz CEFET-MG"
          className="relative h-14 w-auto object-contain drop-shadow-[0_0_18px_rgba(236,49,54,0.25)]"
        />
      </div>

      <div className="w-44 h-0.5 bg-white/10 rounded-full overflow-hidden">
        <div
          className="h-full bg-gradient-to-r from-primary to-primary-hover shadow-[0_0_10px_rgba(236,49,54,0.6)] transition-all duration-700 ease-out"
          style={{ width: fading ? "100%" : "85%" }}
        />
      </div>
    </div>
  );
}
