import * as React from "react";
import { cn } from "@/lib/utils";

type ButtonProps = React.ButtonHTMLAttributes<HTMLButtonElement> & { variant?: "default" | "outline" };

export function Button({ className, variant = "default", ...props }: ButtonProps) {
  return (
    <button
      className={cn(
        "inline-flex items-center justify-center rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-2",
        variant === "default" && "bg-black text-white hover:bg-neutral-800",
        variant === "outline" && "border border-neutral-300 bg-white hover:bg-neutral-50",
        "h-10 px-4 py-2",
        className
      )}
      {...props}
    />
  );
}
