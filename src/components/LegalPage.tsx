import type { ReactNode } from "react";
import { Navbar } from "@/components/Navbar";
import { SiteFooter } from "@/components/SiteFooter";

interface LegalPageProps {
  title: string;
  description: string;
  children: ReactNode;
}

export function LegalPage({ title, description, children }: LegalPageProps) {
  return (
    <div className="min-h-screen bg-background">
      <Navbar />
      <main className="mx-auto max-w-4xl px-4 pb-24 pt-32 sm:px-6 lg:px-8">
        <p className="text-sm text-foreground/50">
          <a className="hover:text-primary-dark" href="/">
            Início
          </a>{" "}
          / Informações legais
        </p>
        <h1 className="mt-4 font-display text-4xl font-bold leading-tight text-primary-dark md:text-5xl">
          {title}
        </h1>
        <p className="mt-4 max-w-3xl text-lg leading-relaxed text-foreground/70">{description}</p>
        <p className="mt-4 text-sm text-foreground/50">Última atualização: 6 de dezembro de 2026</p>
        <div className="mt-10 space-y-8 text-base leading-relaxed text-foreground/80">
          {children}
        </div>
      </main>
      <SiteFooter />
    </div>
  );
}
