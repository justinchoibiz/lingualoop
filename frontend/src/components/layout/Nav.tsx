"use client";
import Link from "next/link";

const links = [
  ["/dashboard","대시보드"],
  ["/settings","설정"],
  ["/workspace","워크스페이스"],
  ["/test","테스트"],
  ["/community","커뮤니티"],
  ["/leaderboard","리더보드"],
  ["/tracker","달력"],
  ["/ai/examples","AI 예문"],
  ["/ai/discover","AI 탐색"],
] as const;

export default function Nav(){
  return (
    <nav className="border-b">
      <div className="mx-auto max-w-5xl flex gap-4 p-3 text-sm">
        <Link href="/" className="font-semibold mr-2">LinguaLoop</Link>
        {links.map(([href,label])=> (
          <Link key={href} href={href} className="hover:underline">{label}</Link>
        ))}
      </div>
    </nav>
  );
}
