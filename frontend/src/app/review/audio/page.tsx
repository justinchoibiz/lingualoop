"use client";
import { useEffect, useRef, useState } from "react";
import { useReviewQueue, useSubmitAnswer } from "@/lib/queries/review.queries";

export default function AudioReviewPage() {
  const { data, refetch } = useReviewQueue();
  const submit = useSubmitAnswer();
  const items = data?.items ?? [];
  const current = items[0];
  const [recording, setRecording] = useState(false);
  const mediaRef = useRef<MediaRecorder | null>(null);
  const chunksRef = useRef<BlobPart[]>([]);

  // TTS: 현재 문제 텍스트를 읽어줍니다
  useEffect(() => {
    if (!current) return;
    try {
      const utter = new SpeechSynthesisUtterance(current.idiom.text);
      window.speechSynthesis.cancel();
      window.speechSynthesis.speak(utter);
    } catch {}
  }, [current]);

  // 녹음 제어
  useEffect(() => {
    if (!recording || !current) return;
    let rec: MediaRecorder | null = null;
    let stopped = false;
    (async () => {
      try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        rec = new MediaRecorder(stream);
        mediaRef.current = rec;
        chunksRef.current = [];
        rec.ondataavailable = (e) => chunksRef.current.push(e.data);
        rec.onstop = async () => {
          if (stopped) return;
          const blob = new Blob(chunksRef.current, { type: "audio/webm" });
          const form = new FormData();
          form.append("file", blob, "rec.webm");
          form.append("phrase", current?.idiom?.text ?? "");
          try {
            await fetch(
              `${process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api/v1"}/ai/coach-pronunciation`,
              {
                method: "POST",
                headers: { Authorization: `Bearer ${localStorage.getItem("ll_token") ?? ""}` },
                body: form,
              }
            );
          } catch {
            // ignore
          }
        };
        rec.start();
      } catch {
        // mic permission denied or not available
      }
    })();
    return () => {
      stopped = true;
      if (mediaRef.current && mediaRef.current.state !== "inactive") {
        mediaRef.current.stop();
      }
    };
  }, [recording, current]);

  // 정답 처리 후 큐 재로딩
  useEffect(() => {
    if (submit.isSuccess) {
      refetch();
    }
  }, [submit.isSuccess, refetch]);

  if (!current) return <main className="p-6">대기열이 없습니다.</main>;
  return (
    <main className="mx-auto max-w-xl p-6 space-y-4">
      <h1 className="text-2xl font-semibold">오디오 복습</h1>
      <div className="border rounded p-4">
        <div className="text-lg">{current.idiom.text}</div>
        <div className="flex gap-2 mt-4">
          <button
            className="bg-black text-white rounded px-4"
            onClick={() => setRecording((v) => !v)}
          >
            {recording ? "중지" : "녹음"}
          </button>
          <button
            className="bg-emerald-600 text-white rounded px-4"
            onClick={() => submit.mutate({ item_id: current.review_item_id, correct: true })}
          >
            맞음
          </button>
          <button
            className="bg-rose-600 text-white rounded px-4"
            onClick={() => submit.mutate({ item_id: current.review_item_id, correct: false })}
          >
            틀림
          </button>
        </div>
      </div>
    </main>
  );
}


