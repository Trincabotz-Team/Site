"use client";

import { useEffect, useRef } from "react";

interface Vertex {
  x: number;
  y: number;
  energy: number;
}

interface Edge {
  v1: Vertex;
  v2: Vertex;
  mx: number;
  my: number;
  energy: number;
}

interface Face {
  v1: Vertex;
  v2: Vertex;
  v3: Vertex;
  cx: number;
  cy: number;
  energy: number;
}

interface Pulse {
  x: number;
  y: number;
  r: number;
  maxR: number;
  speed: number;
  strength: number;
}

export default function WebGLCanvas() {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d", { alpha: false });
    if (!ctx) return;

    let width = 0;
    let height = 0;
    let dpr = 1;
    let S = 46;
    let dx = S * Math.cos(Math.PI / 6);
    let dy = S * 0.5;

    let vertices: Vertex[] = [];
    let edges: Edge[] = [];
    let faces: Face[] = [];

    const mouse = {
      x: -9999,
      y: -9999,
      targetX: -9999,
      targetY: -9999,
      radius: 240,
    };

    const ambientPulses: Pulse[] = [];
    let animationFrameId: number;

    const buildMesh = () => {
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      width = window.innerWidth;
      height = window.innerHeight;
      canvas.width = Math.floor(width * dpr);
      canvas.height = Math.floor(height * dpr);
      canvas.style.width = width + "px";
      canvas.style.height = height + "px";
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.scale(dpr, dpr);

      S = width < 640 ? 18 : 24;
      dx = S * Math.cos(Math.PI / 6);
      dy = S * 0.5;

      const cols = Math.ceil(width / dx) + 3;
      const rows = Math.ceil(height / S) + 3;

      const grid: (Vertex | undefined)[][] = [];
      vertices = [];
      edges = [];
      faces = [];

      const vMap = new Map<string, Vertex>();
      const getVertex = (x: number, y: number): Vertex => {
        const k = Math.round(x) + "," + Math.round(y);
        const existing = vMap.get(k);
        if (existing) return existing;
        const v: Vertex = { x, y, energy: 0 };
        vMap.set(k, v);
        vertices.push(v);
        return v;
      };

      for (let c = -1; c < cols; c++) {
        grid[c] = [];
        const ox = c * dx;
        const oy = Math.abs(c) % 2 === 1 ? dy : 0;
        for (let r = -1; r < rows; r++) {
          grid[c][r] = getVertex(ox, r * S + oy);
        }
      }

      const eMap = new Set<string>();
      const addEdge = (v1?: Vertex, v2?: Vertex) => {
        if (!v1 || !v2) return;
        const k1 = Math.round(v1.x) + "," + Math.round(v1.y) + "-" + Math.round(v2.x) + "," + Math.round(v2.y);
        const k2 = Math.round(v2.x) + "," + Math.round(v2.y) + "-" + Math.round(v1.x) + "," + Math.round(v1.y);
        if (eMap.has(k1) || eMap.has(k2)) return;
        eMap.add(k1);
        edges.push({
          v1,
          v2,
          mx: (v1.x + v2.x) * 0.5,
          my: (v1.y + v2.y) * 0.5,
          energy: 0,
        });
      };

      for (let c = -1; c < cols; c++) {
        for (let r = -1; r < rows; r++) {
          const v = grid[c]?.[r];
          if (!v) continue;
          if (grid[c]?.[r + 1]) addEdge(v, grid[c][r + 1]);
          if (Math.abs(c) % 2 === 0) {
            if (grid[c + 1]?.[r]) addEdge(v, grid[c + 1][r]);
            if (grid[c + 1]?.[r - 1]) addEdge(v, grid[c + 1][r - 1]);
          } else {
            if (grid[c + 1]?.[r]) addEdge(v, grid[c + 1][r]);
            if (grid[c + 1]?.[r + 1]) addEdge(v, grid[c + 1][r + 1]);
          }
        }
      }

      for (let c = -1; c < cols - 1; c++) {
        for (let r = -1; r < rows - 1; r++) {
          const v1 = grid[c]?.[r];
          const v2 = grid[c]?.[r + 1];
          if (!v1 || !v2) continue;
          if (Math.abs(c) % 2 === 0) {
            const vRight = grid[c + 1]?.[r];
            if (vRight) {
              faces.push({
                v1,
                v2,
                v3: vRight,
                cx: (v1.x + v2.x + vRight.x) / 3,
                cy: (v1.y + v2.y + vRight.y) / 3,
                energy: 0,
              });
            }
            const vLeft = grid[c - 1]?.[r];
            if (vLeft) {
              faces.push({
                v1,
                v2,
                v3: vLeft,
                cx: (v1.x + v2.x + vLeft.x) / 3,
                cy: (v1.y + v2.y + vLeft.y) / 3,
                energy: 0,
              });
            }
          }
        }
      }
    };

    buildMesh();

    let resizeTimer: NodeJS.Timeout;
    const handleResize = () => {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(buildMesh, 150);
    };

    const handlePointerMove = (e: PointerEvent) => {
      mouse.targetX = e.clientX;
      mouse.targetY = e.clientY;
    };

    const handlePointerLeave = () => {
      mouse.targetX = -9999;
      mouse.targetY = -9999;
    };

    window.addEventListener("resize", handleResize);
    window.addEventListener("pointermove", handlePointerMove);
    window.addEventListener("pointerleave", handlePointerLeave);

    const pulseInterval = setInterval(() => {
      if (document.hidden) return;
      if (Math.random() > 0.35 && edges.length > 0) {
        const randEdge = edges[Math.floor(Math.random() * edges.length)];
        ambientPulses.push({
          x: randEdge.mx,
          y: randEdge.my,
          r: 0,
          maxR: 120 + Math.random() * 80,
          speed: 2.8 + Math.random() * 1.8,
          strength: 0.3 + Math.random() * 0.25,
        });
      }
    }, 1600);

    const loop = () => {
      if (document.hidden) {
        animationFrameId = requestAnimationFrame(loop);
        return;
      }

      if (mouse.targetX !== -9999) {
        const dX = mouse.targetX - mouse.x;
        const dY = mouse.targetY - mouse.y;
        mouse.x += dX * 0.2;
        mouse.y += dY * 0.2;
      } else {
        mouse.x = -9999;
        mouse.y = -9999;
      }

      for (let i = ambientPulses.length - 1; i >= 0; i--) {
        const p = ambientPulses[i];
        p.r += p.speed;
        if (p.r >= p.maxR) {
          ambientPulses.splice(i, 1);
          continue;
        }
        const life = 1 - p.r / p.maxR;
        const currentR = p.r;
        edges.forEach((e) => {
          const d = Math.abs(Math.hypot(e.mx - p.x, e.my - p.y) - currentR);
          if (d < 35) {
            const val = (1 - d / 35) * p.strength * life;
            if (val > e.energy) e.energy = val;
          }
        });
      }

      if (mouse.x !== -9999) {
        const mRad = mouse.radius;
        edges.forEach((e) => {
          const d = Math.hypot(e.mx - mouse.x, e.my - mouse.y);
          if (d < mRad) {
            const p = 1 - d / mRad;
            const val = Math.pow(p, 1.4);
            if (val > e.energy) e.energy = val;
          }
        });

        faces.forEach((f) => {
          const d = Math.hypot(f.cx - mouse.x, f.cy - mouse.y);
          if (d < mRad * 0.75) {
            const p = 1 - d / (mRad * 0.75);
            const val = Math.pow(p, 1.8) * 0.85;
            if (val > f.energy) f.energy = val;
          }
        });

        vertices.forEach((v) => {
          const d = Math.hypot(v.x - mouse.x, v.y - mouse.y);
          if (d < mRad) {
            const p = 1 - d / mRad;
            const val = Math.pow(p, 1.5);
            if (val > v.energy) v.energy = val;
          }
        });
      }

      edges.forEach((e) => {
        e.energy *= 0.935;
        if (e.energy < 0.005) e.energy = 0;
      });

      faces.forEach((f) => {
        f.energy *= 0.92;
        if (f.energy < 0.005) f.energy = 0;
      });

      vertices.forEach((v) => {
        v.energy *= 0.91;
        if (v.energy < 0.005) v.energy = 0;
      });

      ctx.fillStyle = "#08090C";
      ctx.fillRect(0, 0, width, height);

      faces.forEach((f) => {
        if (f.energy > 0.02) {
          ctx.fillStyle = "rgba(236, 49, 54, " + (f.energy * 0.16).toFixed(3) + ")";
          ctx.beginPath();
          ctx.moveTo(f.v1.x, f.v1.y);
          ctx.lineTo(f.v2.x, f.v2.y);
          ctx.lineTo(f.v3.x, f.v3.y);
          ctx.closePath();
          ctx.fill();
        }
      });

      ctx.strokeStyle = "rgba(255, 255, 255, 0.035)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      edges.forEach((e) => {
        ctx.moveTo(e.v1.x, e.v1.y);
        ctx.lineTo(e.v2.x, e.v2.y);
      });
      ctx.stroke();

      ctx.lineWidth = 2.0;
      edges.forEach((e) => {
        if (e.energy > 0.05) {
          ctx.strokeStyle = "rgba(236, 49, 54, " + (e.energy * 0.4).toFixed(3) + ")";
          ctx.beginPath();
          ctx.moveTo(e.v1.x, e.v1.y);
          ctx.lineTo(e.v2.x, e.v2.y);
          ctx.stroke();
        }
      });

      ctx.lineWidth = 1.0;
      edges.forEach((e) => {
        if (e.energy > 0.02) {
          const r = 236 + Math.round(19 * e.energy);
          const g = 49 + Math.round(50 * e.energy);
          const b = 54 + Math.round(50 * e.energy);
          ctx.strokeStyle =
            "rgba(" + r + ", " + g + ", " + b + ", " + (0.2 + e.energy * 0.8).toFixed(3) + ")";
          ctx.beginPath();
          ctx.moveTo(e.v1.x, e.v1.y);
          ctx.lineTo(e.v2.x, e.v2.y);
          ctx.stroke();
        }
      });

      vertices.forEach((v) => {
        if (v.energy > 0.15) {
          ctx.fillStyle = "rgba(236, 49, 54, " + (v.energy * 0.8).toFixed(3) + ")";
          ctx.beginPath();
          ctx.arc(v.x, v.y, 1.8 * v.energy, 0, Math.PI * 2);
          ctx.fill();

          ctx.fillStyle = "rgba(255, 255, 255, " + (v.energy * 0.95).toFixed(3) + ")";
          ctx.beginPath();
          ctx.arc(v.x, v.y, 0.9 * v.energy, 0, Math.PI * 2);
          ctx.fill();
        }
      });

      animationFrameId = requestAnimationFrame(loop);
    };

    animationFrameId = requestAnimationFrame(loop);

    return () => {
      window.removeEventListener("resize", handleResize);
      window.removeEventListener("pointermove", handlePointerMove);
      window.removeEventListener("pointerleave", handlePointerLeave);
      clearInterval(pulseInterval);
      cancelAnimationFrame(animationFrameId);
    };
  }, []);

  return (
    <div className="fixed inset-0 pointer-events-none z-0 overflow-hidden" aria-hidden="true">
      <canvas ref={canvasRef} className="w-full h-full block" />
      <div
        className="absolute inset-0 pointer-events-none"
        style={{
          background: "radial-gradient(ellipse at center, transparent 40%, rgba(8,9,12,0.85) 100%)",
        }}
      />
    </div>
  );
}
