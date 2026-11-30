"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { ShieldAlert, KeyRound, ArrowRight, ArrowLeft } from "lucide-react";
import Link from "next/link";

export default function AdminLoginPage() {
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const router = useRouter();

  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError("");

    try {
      const res = await fetch("/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ password }),
      });

      const data = await res.json();
      if (res.ok && data.success) {
        localStorage.setItem("trincabotz_admin_logged", "true");
        router.push("/admin");
      } else {
        setError(data.error || "Senha inválida. Tente novamente.");
      }
    } catch {
      setError("Erro ao conectar ao servidor.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-background flex flex-col justify-center items-center p-4 relative z-20">
      <div className="w-full max-w-md bg-surface border border-surface-border rounded-2xl p-8 shadow-2xl backdrop-blur-xl relative overflow-hidden">
        <div className="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-primary via-primary-hover to-electric" />

        <div className="text-center mb-8">
          <div className="w-14 h-14 rounded-xl bg-surface-raised border border-primary/40 text-primary flex items-center justify-center mx-auto mb-4 shadow-[0_0_20px_rgba(236,49,54,0.3)]">
            <ShieldAlert className="w-8 h-8" />
          </div>

          <span className="text-[10px] font-mono uppercase tracking-widest text-primary font-bold block mb-1">
            PAINEL DE MODERAÇÃO
          </span>
          <h1 className="font-display font-black text-2xl text-white uppercase tracking-tight">
            TRINCABOTZ CEFET-MG
          </h1>
          <p className="text-xs text-titanium-400 font-sans mt-2">
            Área restrita à diretoria da equipe para gerenciamento de ações, eventos e robôs sem mexer em código.
          </p>
        </div>

        {error && (
          <div className="p-3 rounded-lg bg-red-500/10 border border-red-500/30 text-red-400 text-xs font-mono text-center mb-6">
            {error}
          </div>
        )}

        <form onSubmit={handleLogin} className="space-y-4">
          <div>
            <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-2">
              Chave de Acesso da Equipe
            </label>
            <div className="relative">
              <input
                type="password"
                required
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="Digite a senha de administrador..."
                className="w-full pl-10 pr-4 py-3 rounded-lg bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary transition-colors font-mono"
              />
              <KeyRound className="w-4 h-4 text-titanium-500 absolute left-3.5 top-3.5" />
            </div>
            <p className="text-[10px] text-titanium-500 font-mono mt-1.5">
              Senha padrão de desenvolvimento: <code className="text-primary font-bold">trincabotz2026</code>
            </p>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full flex items-center justify-center gap-2 py-3 rounded-lg bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase tracking-wider transition-all shadow-[0_0_20px_rgba(236,49,54,0.4)] disabled:opacity-50"
          >
            <span>{loading ? "Autenticando..." : "Entrar no Painel"}</span>
            <ArrowRight className="w-4 h-4" />
          </button>
        </form>

        <div className="mt-8 pt-6 border-t border-surface-border text-center">
          <Link
            href="/"
            className="inline-flex items-center gap-2 text-xs font-mono text-titanium-400 hover:text-white transition-colors"
          >
            <ArrowLeft className="w-3.5 h-3.5" />
            <span>Voltar ao site público</span>
          </Link>
        </div>
      </div>
    </div>
  );
}
