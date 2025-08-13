"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import api from "@/lib/api/client";
import { useAuthStore } from "@/shared/stores/useAuthStore";
import { toast } from "sonner";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Button } from "@/components/ui/button";

export default function LoginPage() {
  const router = useRouter();
  const setToken = useAuthStore((s) => s.setToken);
  const [email, setEmail] = useState("");
  const [name, setName] = useState("");

  const login = async () => {
    try {
      const provider = "google"; // 데모용 고정
      const res = await api.post(`/auth/${provider}/callback`, { provider, email, name });
      const token = res.data?.access_token as string;
      if (token) {
        localStorage.setItem("ll_token", token);
        setToken(token);
        toast.success("로그인 성공");
        router.push("/dashboard");
      } else {
        toast.error("토큰 수신 실패");
      }
    } catch (e) {
      const msg = e instanceof Error ? e.message : "로그인 실패";
      toast.error(msg);
    }
  };

  return (
    <div className="flex min-h-screen items-center justify-center bg-neutral-50 p-6">
      <Card className="w-full max-w-md">
        <CardHeader className="text-center">
          <CardTitle className="text-2xl">LinguaLoop</CardTitle>
          <CardDescription>소셜 로그인(데모)으로 시작하세요</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            <div className="space-y-2">
              <Label htmlFor="email">Email</Label>
              <Input id="email" value={email} onChange={(e)=> setEmail(e.target.value)} placeholder="name@example.com" />
            </div>
            <div className="space-y-2">
              <Label htmlFor="name">Name (optional)</Label>
              <Input id="name" value={name} onChange={(e)=> setName(e.target.value)} placeholder="Your name" />
            </div>
            <Button className="w-full" onClick={login}>Google로 로그인 (콜백 시뮬레이션)</Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
