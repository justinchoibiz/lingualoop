"use client";
import { useLeaderboard } from "@/lib/queries/leaderboard.queries";

export default function LeaderboardPage(){
  const { data } = useLeaderboard();
  const ranks = data?.ranks ?? [];
  return (
    <main className="mx-auto max-w-2xl p-6 space-y-4">
      <h1 className="text-2xl font-semibold">리더보드</h1>
      <ol className="space-y-2">
        {ranks.map((r, idx)=> (
          <li key={r.user_id} className="border rounded p-3 flex justify-between">
            <span>#{idx+1} {r.name ?? "User"}</span>
            <span>XP: {r.xp} / Streak: {r.streak}</span>
          </li>
        ))}
      </ol>
    </main>
  );
}
