"use client";
import { updateSessionProgress, useReviewQueue, useStartSession, useSubmitAnswer } from "@/lib/queries/review.queries";
import type { ReviewQueueResponse } from "@/types/api";
import { useEffect, useMemo, useState } from "react";

export default function TestPage(){
  const { data, refetch } = useReviewQueue();
  const [sessionId, setSessionId] = useState<string | null>(null);
  const startSession = useStartSession();
  const submit = useSubmitAnswer();
  const items: ReviewQueueResponse["items"] = data?.items ?? [];
  const [auto, setAuto] = useState(true);
  const [mode, setMode] = useState<"write"|"mc"|"fill">("write");
  const current = items[0];
  const remaining = Math.max(0, items.length - 1);
  const [progress, setProgress] = useState<{ total: number; answered: number } | null>(null);
  const hint = current ? current.idiom.text.slice(0, Math.max(1, Math.floor(current.idiom.text.length/4))) + "..." : "";
  // 세션 시작(최초 한 번)
  useEffect(()=>{
    if (!sessionId) {
      startSession.mutate({ limit: 10 }, { onSuccess: (d)=> { setSessionId(d.session_id); setProgress(d.progress); } });
    }
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [sessionId]);

  // 정답 처리 시 진행률 + 재조회
  useEffect(()=>{ if (submit.isSuccess && auto) {
      if (sessionId) updateSessionProgress(sessionId, 1).then((d)=> setProgress(d.progress)).catch(()=>void 0);
      refetch();
    }
  }, [submit.isSuccess, auto, refetch, sessionId]);
  if (!current) return <main className="p-6">복습할 항목이 없습니다.</main>;
  return (
    <main className="mx-auto max-w-xl p-6 space-y-4">
      <h1 className="text-2xl font-semibold">테스트</h1>
      <div className="flex justify-between items-center text-sm">
        <div>남은 문제: {remaining}{progress ? ` • 진행 ${progress.answered}/${progress.total}` : ""}</div>
        <label className="flex items-center gap-1"><input type="radio" checked={mode==='write'} onChange={()=> setMode('write')} /> 쓰기</label>
        <label className="flex items-center gap-1"><input type="radio" checked={mode==='mc'} onChange={()=> setMode('mc')} /> 객관식</label>
        <label className="flex items-center gap-1"><input type="radio" checked={mode==='fill'} onChange={()=> setMode('fill')} /> 빈칸</label>
      </div>
      <div className="border rounded p-4">
        <div className="text-lg">{current.idiom.text}</div>
        <div className="text-sm text-gray-500">SRS 레벨: {current.srs_level}</div>
        <div className="text-sm text-gray-500">힌트: {hint}</div>
        <label className="flex items-center gap-2 mt-2 text-sm"><input type="checkbox" checked={auto} onChange={(e)=> setAuto(e.target.checked)} /> 정답 시 자동 진행</label>
        {mode === 'write' && (
          <div className="flex gap-2 mt-4">
            <button className="bg-emerald-600 text-white rounded px-4 py-2" onClick={()=> submit.mutate({ item_id: current.review_item_id, correct: true })}>맞음</button>
            <button className="bg-rose-600 text-white rounded px-4 py-2" onClick={()=> submit.mutate({ item_id: current.review_item_id, correct: false })}>틀림</button>
          </div>
        )}
        {mode === 'mc' && (
          <MultipleChoice itemId={current.review_item_id} onPick={(ok)=> submit.mutate({ item_id: current.review_item_id, correct: ok })} />
        )}
        {mode === 'fill' && (
          <FillBlank onSubmit={(ok)=> submit.mutate({ item_id: current.review_item_id, correct: ok })} answer={current.idiom.text} />
        )}
      </div>
    </main>
  );
}

function MultipleChoice({ itemId, onPick }: { itemId: string; onPick: (ok: boolean)=> void }){
  const [choices, setChoices] = useState<string[] | null>(null);
  const [answer, setAnswer] = useState<string | null>(null);
  useEffect(()=>{
    (async ()=>{
      const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL ?? 'http://localhost:8000/api/v1'}/reviews/sessions/${itemId}/choices`, {
        headers: { Authorization: `Bearer ${localStorage.getItem('ll_token') ?? ''}` }
      });
      const data = await res.json();
      setChoices(data.choices);
      setAnswer(data.answer);
    })();
  }, [itemId]);
  if (!choices || !answer) return <div className="mt-4">로딩...</div>;
  return (
    <div className="grid grid-cols-2 gap-2 mt-4">
      {choices.map((c)=> (
        <button key={c} className="border rounded p-2 hover:bg-gray-50" onClick={()=> onPick(c === answer)}>
          {c}
        </button>
      ))}
    </div>
  );
}

function FillBlank({ answer, onSubmit }: { answer: string; onSubmit: (ok: boolean)=> void }){
  const [val, setVal] = useState("");
  const normalized = useMemo(()=> answer.toLowerCase().replace(/\s+/g, " ").trim(), [answer]);
  const check = ()=> onSubmit(val.toLowerCase().replace(/\s+/g, " ").trim() === normalized);
  return (
    <div className="mt-4 flex gap-2">
      <input className="border rounded p-2 flex-1" value={val} onChange={(e)=> setVal(e.target.value)} placeholder="정답 입력" />
      <button className="bg-black text-white rounded px-4" onClick={check}>제출</button>
    </div>
  );
}
