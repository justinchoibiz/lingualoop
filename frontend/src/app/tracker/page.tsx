"use client";
import { useTracker } from "@/lib/queries/tracker.queries";

export default function TrackerPage(){
  const { data } = useTracker();
  const entries = data?.entries ?? [];
  return (
    <main className="mx-auto max-w-3xl p-6 space-y-4">
      <h1 className="text-2xl font-semibold">학습 달력</h1>
      <div className="grid grid-cols-7 gap-2">
        {entries.map((e)=> (
          <div key={e.date} className={`h-6 w-6 rounded ${e.completed ? 'bg-emerald-500' : 'bg-gray-300'}`} title={e.date} />
        ))}
      </div>
    </main>
  );
}
