import React from "react"
import { Sparkles, ArrowRight, CheckCircle2, Cpu, User } from "lucide-react"
import { Button } from "@/components/ui/button"
import { TRANSLATIONS, normalizeLang } from "@/lib/i18n"

export interface AvatarList {
  name: string
  initials: string
  image?: string
}

interface HeroSectionProps {
  avatarList: AvatarList[]
  onLaunchApp?: () => void
  language?: string
}

export default function HeroSection({ avatarList, onLaunchApp, language = "en" }: HeroSectionProps) {
  const t = TRANSLATIONS[normalizeLang(language)].hero

  return (
    <section id="home" className="relative pt-16 pb-20 px-4 sm:px-8 overflow-hidden">
      {/* Glow highlight */}
      <div
        className="absolute top-1/4 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[700px] h-[350px] rounded-full blur-[140px] pointer-events-none opacity-35"
        style={{ background: "radial-gradient(circle, rgba(34, 197, 94, 0.28) 0%, transparent 70%)" }}
      />

      <div className="max-w-6xl mx-auto text-center relative z-10">
        {/* Top announcement pill */}
        <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full text-xs font-semibold uppercase tracking-wider mb-8 bg-[#0F2A1E]/85 backdrop-blur-md border border-[#1F4A35] text-[#22C55E] shadow-xl hover:border-[#22C55E]/60 transition-colors">
          <Sparkles className="w-3.5 h-3.5 text-[#22C55E] animate-pulse" />
          <span>{t.pill}</span>
        </div>

        {/* Main hero title */}
        <h1 className="text-4xl sm:text-6xl lg:text-7xl font-extrabold tracking-tight text-[#F4FBF6] mb-6 leading-tight drop-shadow-md">
          {t.title1} <br className="hidden sm:inline" />
          <span className="bg-gradient-to-r from-[#22C55E] via-[#BEF264] to-[#22C55E] bg-clip-text text-transparent">
            {t.titleHighlight}
          </span>{" "}
          {t.title2}
        </h1>

        {/* Subtitle */}
        <p className="text-base sm:text-lg max-w-2xl mx-auto text-[#B6CCBF] mb-10 leading-relaxed drop-shadow">
          {t.subtitle}
        </p>

        {/* Action buttons */}
        <div className="flex flex-col sm:flex-row items-center justify-center gap-4 mb-14">
          <Button
            onClick={onLaunchApp}
            size="lg"
            className="w-full sm:w-auto bg-[#22C55E] hover:bg-[#16A34A] text-[#07130E] font-extrabold text-sm px-8 py-6 rounded-2xl shadow-xl shadow-[#22C55E]/20"
          >
            <span className="flex items-center justify-center gap-2">
              <span>{t.launchBtn}</span>
              <ArrowRight className="w-4 h-4" />
            </span>
          </Button>

          <Button
            asChild
            variant="outline"
            size="lg"
            className="w-full sm:w-auto border-[#1F4A35] bg-[#0F2A1E] text-[#F4FBF6] hover:bg-[#173B2B] text-sm px-8 py-6 rounded-2xl"
          >
            <a href="#features" className="flex items-center justify-center gap-2">
              <Cpu className="w-4 h-4 text-[#22C55E]" />
              <span>{t.exploreBtn}</span>
            </a>
          </Button>
        </div>

        {/* Team Profile Badges & Stats */}
        <div className="flex flex-col sm:flex-row items-center justify-center gap-5 pt-6 border-t border-[#1F4A35]/60 max-w-2xl mx-auto">
          <div className="flex items-center -space-x-2.5 shrink-0">
            {avatarList.map((avatar, idx) => (
              <div
                key={idx}
                title={avatar.name}
                aria-label={avatar.name}
                className="w-10 h-10 rounded-full border-2 border-[#07130E] bg-[#0F2A1E] ring-1 ring-[#22C55E]/40 flex items-center justify-center shadow-md text-[#22C55E]"
              >
                <User className="w-4 h-4" />
              </div>
            ))}
          </div>

          <div className="text-center sm:text-left text-xs sm:text-sm">
            <div className="flex items-center justify-center sm:justify-start gap-1.5 font-bold text-[#F4FBF6]">
              <CheckCircle2 className="w-4 h-4 text-[#22C55E] shrink-0" />
              <span>{t.cropsBadge}</span>
            </div>
            <a
              href="#team"
              className="block text-[#B6CCBF]/90 hover:text-[#22C55E] text-xs mt-0.5 transition-colors"
            >
              {t.developedBy}
            </a>
          </div>
        </div>
      </div>
    </section>
  )
}
