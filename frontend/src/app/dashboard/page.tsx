"use client";
import { useDashboardSummary } from "@/lib/queries/dashboard.queries";

export default function Dashboard(){
  const { data } = useDashboardSummary();
  const user = data?.user;
  return (
    <main className="p-6 space-y-4">
      <h1 className="text-2xl font-semibold">대시보드</h1>
      {user ? (
        <div className="space-y-2">
          <div>Welcome, {user.name ?? "User"}!</div>
          <div>XP: {user.xp} / Level: {user.level} / Streak: {user.streak}</div>
          <div>복습 예정 항목: {data?.due_count ?? 0}개</div>
          {data?.idiom_of_day && <div>오늘의 관용구: {data.idiom_of_day.text}</div>}
        </div>
      ) : (
        <div>로딩 중...</div>
      )}
    </main>
  );
}
