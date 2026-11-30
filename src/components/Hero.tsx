"use client";

import { useRef, useState, useEffect } from "react";
import { ArrowRight, ArrowUpRight, Play, Pause, Volume2, VolumeX, Instagram } from "lucide-react";
import { TEAM_DATA } from "@/data/teamData";

const GLITCH_WORDS = [
  { text: "DOG", type: "red" },
  { text: "HEAVY", type: "red" },
  { text: "ROAR", type: "red" },
  { text: "BRs", type: "brasil" },
  { text: "TRINCA", type: "red" },
];

export default function Hero() {
  const heroRef = useRef<HTMLDivElement>(null);
  const videoRef = useRef<HTMLVideoElement>(null);
  const [isPlaying, setIsPlaying] = useState(true);
  const [isMuted, setIsMuted] = useState(false);
  const [progress, setProgress] = useState(0);

  const [wordIdx, setWordIdx] = useState(0);
  const [isGlitching, setIsGlitching] = useState(false);
  const [displayText, setDisplayText] = useState("DOG");

  useEffect(() => {
    const GLYPHS = "#!?/X90%&@DOG8317<>*[]_";
    const interval = setInterval(() => {
      if (typeof document !== "undefined" && document.hidden) return;
      setIsGlitching(true);

      const nextIdx = (wordIdx + 1) % GLITCH_WORDS.length;
      const target = GLITCH_WORDS[nextIdx];
      const prevText = GLITCH_WORDS[wordIdx].text;
      const duration = 300;
      const startTime = Date.now();
      const maxLen = Math.max(prevText.length, target.text.length);

      const scramble = setInterval(() => {
        const elapsed = Date.now() - startTime;
        const progress = Math.min(elapsed / duration, 1);

        if (progress < 1) {
          let scrambleStr = "";
          for (let i = 0; i < maxLen; i++) {
            if (Math.random() < progress) {
              scrambleStr += target.text[i] || "";
            } else {
              scrambleStr += GLYPHS[Math.floor(Math.random() * GLYPHS.length)];
            }
          }
          setDisplayText(scrambleStr);
        } else {
          clearInterval(scramble);
          setWordIdx(nextIdx);
          setDisplayText(target.text);
          setTimeout(() => setIsGlitching(false), 60);
        }
      }, 30);
    }, 3500);

    return () => clearInterval(interval);
  }, [wordIdx]);

  useEffect(() => {
    const video = videoRef.current;
    if (!video) return;

    const handleTimeUpdate = () => {
      if (video.duration) {
        setProgress((video.currentTime / video.duration) * 100);
      }
    };

    video.addEventListener("timeupdate", handleTimeUpdate);

    // Desired state: Sound ON ("deve ter som e um botao pra desativar")
    video.muted = false;
    const playPromise = video.play();
    if (playPromise !== undefined) {
      playPromise.then(() => {
        setIsMuted(false);
      }).catch(() => {
        // Autoplay policy fallback: start muted then unmute on first gesture
        video.muted = true;
        setIsMuted(true);
        video.play().catch(() => {});

        const activateAudio = () => {
          if (videoRef.current) {
            videoRef.current.muted = false;
            setIsMuted(false);
          }
          window.removeEventListener("click", activateAudio);
          window.removeEventListener("keydown", activateAudio);
          window.removeEventListener("touchstart", activateAudio);
        };
        window.addEventListener("click", activateAudio, { once: true });
        window.addEventListener("keydown", activateAudio, { once: true });
        window.addEventListener("touchstart", activateAudio, { once: true });
      });
    }

    return () => {
      video.removeEventListener("timeupdate", handleTimeUpdate);
    };
  }, []);

  const togglePlay = () => {
    const video = videoRef.current;
    if (!video) return;
    if (video.paused) {
      video.play();
      setIsPlaying(true);
    } else {
      video.pause();
      setIsPlaying(false);
    }
  };

  const toggleMute = () => {
    const video = videoRef.current;
    if (!video) return;
    video.muted = !video.muted;
    setIsMuted(video.muted);
  };

  const handleSeek = (e: React.MouseEvent<HTMLDivElement>) => {
    const video = videoRef.current;
    if (!video || !video.duration) return;
    const rect = e.currentTarget.getBoundingClientRect();
    const pos = (e.clientX - rect.left) / rect.width;
    video.currentTime = pos * video.duration;
  };

  return (
    <section
      id="hero"
      ref={heroRef}
      className="relative min-h-[calc(100vh-4rem)] flex flex-col justify-center pt-16 sm:pt-20 pb-4 sm:pb-6 px-4 sm:px-6 lg:px-8 overflow-hidden z-10"
    >
      <div className="max-w-7xl mx-auto w-full">
        {/* HERO GRID: 2 COLUMNS (COPY & CTAS LEFT, REEL PLAYER RIGHT) */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 lg:gap-10 items-center mb-6 sm:mb-8">
          {/* LEFT COLUMN: IDENTIDADE & CTAs */}
          <div className="lg:col-span-7">
            {/* IDENTIFIER PILL */}
            <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-surface border border-surface-border mb-3 sm:mb-4">
              <span className="w-1.5 h-1.5 rounded-full bg-primary" />
              <span className="text-[11px] font-mono uppercase tracking-widest text-titanium-300">
                CEFET-MG · Núcleo de Engenharia Aplicada a Competições · Desde 2004
              </span>
            </div>

            {/* HERO TITLE */}
            <div className="space-y-2 mb-3 sm:mb-4">
              <p className="font-mono text-xs sm:text-sm text-titanium-400 uppercase tracking-[0.25em]">
                Robótica de Alta Performance
              </p>

              <h1 className="font-display font-black text-3xl sm:text-5xl lg:text-[4.2rem] xl:text-[4.75rem] tracking-tight uppercase leading-[0.95]">
                <span className="text-white">BEWARE OF THE</span>
                <br />
                <span
                  className={`hero-glitch-word ${
                    GLITCH_WORDS[wordIdx].type === "brasil" ? "word-brasil" : "word-red"
                  } ${isGlitching ? "is-glitching" : ""}`}
                  data-text={displayText}
                >
                  {GLITCH_WORDS[wordIdx].type === "brasil" ? (
                    <span className="text-brasil">BRs</span>
                  ) : (
                    displayText
                  )}
                </span>
              </h1>
            </div>

            {/* SUBTITLE */}
            <p className="max-w-xl text-sm sm:text-base text-titanium-300 font-sans font-normal leading-relaxed mb-5 sm:mb-6">
              Equipe de robótica de competição do CEFET-MG. Projetamos e construímos robôs de combate em ligas balísticas e veículos autônomos de precisão milimétrica, unindo pesquisa aplicada, manufatura avançada e formação técnica.
            </p>

            {/* CALL TO ACTION BUTTONS */}
            <div className="flex flex-wrap items-center gap-3 sm:gap-4">
              <a
                href="#projetos"
                className="touch-target inline-flex items-center justify-center gap-2 px-6 sm:px-8 py-3 rounded font-mono font-bold text-xs uppercase tracking-wider text-white bg-primary transition-all duration-200 hover:bg-primary-hover active:scale-[0.98]"
              >
                <span>Ver Projetos</span>
                <ArrowRight className="w-4 h-4" />
              </a>

              <a
                href="#parcerias"
                className="touch-target inline-flex items-center justify-center gap-2 px-6 sm:px-8 py-3 rounded font-mono font-bold text-xs uppercase tracking-wider text-titanium-200 bg-surface border border-surface-border hover:border-titanium-400 hover:text-white transition-all duration-200 active:scale-[0.98]"
              >
                <span>Proposta de Parceria</span>
              </a>

              <a
                href={TEAM_DATA.socials.youtube}
                target="_blank"
                rel="noopener noreferrer"
                className="touch-target inline-flex items-center gap-2 text-xs font-mono text-titanium-400 hover:text-white transition-colors px-3 py-2"
              >
                <span>Canal no YouTube</span>
                <ArrowUpRight className="w-3.5 h-3.5" />
              </a>
            </div>
          </div>

          {/* RIGHT COLUMN: OFFICIAL INSTAGRAM REEL */}
          <div className="lg:col-span-5 flex justify-center lg:justify-end">
            <div className="relative w-[210px] sm:w-[230px] lg:w-[240px] aspect-[9/16] max-h-[430px] rounded-2xl overflow-hidden bg-[#0D0E12] border border-surface-border shadow-[0_20px_40px_rgba(0,0,0,0.6)] group hover:border-primary/40 transition-all duration-300">
              {/* VIDEO ELEMENT */}
              <video
                ref={videoRef}
                src="/videos/hero_reel.mp4"
                className="w-full h-full object-cover"
                autoPlay
                loop
                playsInline
                preload="auto"
              />

              {/* BOTTOM OVERLAY: CONTROLS & TIMELINE */}
              <div className="absolute bottom-0 inset-x-0 p-3.5 bg-gradient-to-t from-black/85 via-black/50 to-transparent flex flex-col gap-2.5 pointer-events-auto">
                {/* Action buttons row */}
                <div className="flex items-center justify-between gap-3">
                  <button
                    type="button"
                    onClick={togglePlay}
                    aria-label={isPlaying ? "Pausar vídeo" : "Reproduzir vídeo"}
                    className="touch-target p-2 rounded-full bg-black/60 backdrop-blur-md border border-white/15 text-white hover:bg-primary hover:border-primary transition-all active:scale-95 flex items-center justify-center w-9 h-9"
                  >
                    {isPlaying ? <Pause className="w-4 h-4 fill-current" /> : <Play className="w-4 h-4 fill-current ml-0.5" />}
                  </button>

                  <button
                    type="button"
                    onClick={toggleMute}
                    aria-label={isMuted ? "Ativar som" : "Desativar som"}
                    className={`touch-target px-3.5 py-1.5 rounded-full transition-all active:scale-95 flex items-center gap-2 text-[10px] font-mono font-medium ${
                      isMuted
                        ? "bg-black/60 backdrop-blur-md border border-white/15 text-white/90 hover:bg-white/10 hover:border-white/30"
                        : "bg-primary/90 text-white border border-primary hover:bg-primary-hover shadow-[0_0_15px_rgba(230,57,70,0.4)]"
                    }`}
                  >
                    {isMuted ? (
                      <>
                        <VolumeX className="w-3.5 h-3.5 text-titanium-300" />
                        <span>Ativar Som</span>
                      </>
                    ) : (
                      <>
                        <Volume2 className="w-3.5 h-3.5 text-white" />
                        <span>Desativar Som</span>
                      </>
                    )}
                  </button>
                </div>

                {/* Interactive Progress bar */}
                <div
                  className="w-full h-1 bg-white/20 rounded-full overflow-hidden cursor-pointer"
                  onClick={handleSeek}
                  role="progressbar"
                  aria-valuenow={Math.round(progress)}
                  aria-valuemin={0}
                  aria-valuemax={100}
                >
                  <div
                    className="h-full bg-primary rounded-full transition-[width] duration-100 ease-linear"
                    style={{ width: `${progress}%` }}
                  />
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* METRICS ROW */}
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4 pt-4 sm:pt-5 border-t border-surface-border">
          {TEAM_DATA.metrics.map((item, index) => (
            <div
              key={index}
              className="p-3.5 sm:p-4 rounded-lg bg-surface/50 border border-surface-border transition-all hover:-translate-y-0.5 hover:border-titanium-400 duration-200"
            >
              <span className="text-[10px] font-mono uppercase tracking-widest text-titanium-400 block mb-1">
                {item.label}
              </span>
              <div className="font-display font-black text-xl sm:text-2xl text-white tracking-tight">
                {item.value}
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
