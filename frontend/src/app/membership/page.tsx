"use client";
import { useMembership } from "@/lib/queries/membership.queries";
import { toast } from "sonner";

export default function MembershipPage(){
  const { data } = useMembership();
  const tier = data?.tier?.tier_name ?? "free";
  const upgrade = async () => {
    const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL ?? 'http://localhost:8000/api/v1'}/membership/upgrade`, {
      method: 'POST',
      headers: { Authorization: `Bearer ${localStorage.getItem('ll_token') ?? ''}` },
    });
    if (res.ok) {
      toast.success("프리미엄으로 업그레이드 되었습니다.");
      // 재조회 유도 (간단히 location reload 또는 query revalidation 필요시 useMembership에 revalidate 추가 가능)
      window.location.reload();
    } else {
      toast.error("업그레이드에 실패했습니다.");
    }
  };
  return (
    <main className="mx-auto max-w-2xl p-6 space-y-4">
      <h1 className="text-2xl font-semibold">멤버십</h1>
      <div>현재 등급: <span className="font-medium uppercase">{tier}</span></div>
      <div className="mt-4 border rounded p-4">
        <h2 className="font-medium mb-2">등급 비교</h2>
        <ul className="list-disc list-inside text-sm text-gray-600">
          <li>Free: 기본 학습 기능</li>
          <li>Premium: AI 예문/발음 코치, 상세 분석, 커뮤니티 고급 기능</li>
        </ul>
        {tier !== 'premium' && (
          <button className="mt-4 bg-black text-white rounded px-4 py-2" onClick={upgrade}>프리미엄으로 업그레이드</button>
        )}
      </div>
    </main>
  );
}
