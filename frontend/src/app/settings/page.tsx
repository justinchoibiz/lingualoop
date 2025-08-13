"use client";
import { useMe, useUpdateProfile, useUpdateSettings } from "@/lib/queries/user.queries";
import { useState, useEffect } from "react";
import { toast } from "sonner";

export default function SettingsPage() {
  const { data: me } = useMe();
  const [name, setName] = useState("");
  const [srs, setSrs] = useState<string | null>(null);
  const updateProfile = useUpdateProfile();
  const updateSettings = useUpdateSettings();

  useEffect(() => {
    if (me) {
      setName(me.name ?? "");
      setSrs(me.srs_profile_id ?? null);
    }
  }, [me]);

  const saveProfile = async () => {
    await updateProfile.mutateAsync({ name });
    toast.success("프로필이 저장되었습니다");
  };

  const saveSettings = async () => {
    await updateSettings.mutateAsync({ srs_profile_id: srs });
    toast.success("SRS 설정이 저장되었습니다");
  };

  return (
    <main className="mx-auto max-w-xl p-6 space-y-6">
      <h1 className="text-2xl font-semibold">설정</h1>

      <section className="space-y-2">
        <h2 className="text-lg font-medium">프로필</h2>
        <input
          className="w-full rounded border p-2"
          value={name}
          onChange={(e) => setName(e.target.value)}
          placeholder="이름"
        />
        <button onClick={saveProfile} className="rounded bg-black px-4 py-2 text-white">저장</button>
      </section>

      <section className="space-y-2">
        <h2 className="text-lg font-medium">SRS 간격 프로파일</h2>
        <select
          className="w-full rounded border p-2"
          value={srs ?? ""}
          onChange={(e) => setSrs(e.target.value || null)}
        >
          <option value="">기본</option>
          <option value="powers_of_2">2의 지수</option>
          <option value="powers_of_3">3의 지수</option>
          <option value="custom">커스텀</option>
        </select>
        <button onClick={saveSettings} className="rounded bg-black px-4 py-2 text-white">저장</button>
      </section>
    </main>
  );
}
