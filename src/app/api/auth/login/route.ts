import { NextResponse } from "next/server";

export async function POST(request: Request) {
  try {
    const { password } = await request.json();
    const correctPassword = process.env.ADMIN_PASSWORD || "trincabotz2026";

    if (password === correctPassword) {
      const response = NextResponse.json({ success: true });
      response.cookies.set("trincabotz_admin_session", "authenticated", {
        httpOnly: true,
        path: "/",
        maxAge: 60 * 60 * 24 * 7, // 7 days
        sameSite: "lax",
      });
      return response;
    }

    return NextResponse.json({ success: false, error: "Senha incorreta" }, { status: 401 });
  } catch (error) {
    return NextResponse.json({ error: "Erro de autenticação", details: String(error) }, { status: 500 });
  }
}
