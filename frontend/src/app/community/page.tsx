"use client";
import { usePacks, useSubscribePack } from "@/lib/queries/community.queries";
import type { CommunityPack } from "@/types/api";

export default function CommunityPage(){
  const { data } = usePacks();
  const subscribe = useSubscribePack();
  const packs: CommunityPack[] = data?.packs ?? [];
  return (
    <main className="mx-auto max-w-3xl p-6 space-y-4">
      <h1 className="text-2xl font-semibold">커뮤니티 팩</h1>
      <ul className="space-y-2">
        {packs.map((p) => (
          <li key={p.pack_id} className="border rounded p-3 flex justify-between">
            <div>
              <div className="font-medium">{p.title}</div>
              <div className="text-sm text-gray-500">{p.description}</div>
            </div>
            <button className="underline" onClick={()=> subscribe.mutate(p.pack_id)}>구독</button>
          </li>
        ))}
      </ul>
    </main>
  );
}
