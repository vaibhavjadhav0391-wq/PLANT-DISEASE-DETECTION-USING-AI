"use client";

import { useAnimationFrame } from "motion/react";
import { useRef, useState } from "react";
import { ChevronDown, ChevronUp } from "lucide-react";
import {
  LANGUAGE_ITEMS,
  ALL_59_CROPS,
  CropBadgeCard,
} from "@/components/ui/logo-cloud-15-utils/logos";
import { Marquee } from "@/components/ui/logo-cloud-15-utils/marquee";
import { BorderBeam } from "@/components/ui/logo-cloud-15-utils/border-beam";
import { TRANSLATIONS, normalizeLang } from "@/lib/i18n";

const BEAM_DURATION = 8;
const BEAM_SIZE = 120;

const ROW_ONE_ITEMS = [...LANGUAGE_ITEMS, ...ALL_59_CROPS.slice(0, 29)];
const ROW_TWO_ITEMS = ALL_59_CROPS.slice(29);

const LogoCloud = ({ language = "en" }: { language?: string }) => {
  const t = TRANSLATIONS[normalizeLang(language)].logoCloud;
  const cardRef = useRef<HTMLDivElement>(null);
  const textRef = useRef<HTMLParagraphElement>(null);
  const waveSpanRef = useRef<HTMLSpanElement>(null);
  const startTimeRef = useRef<number | null>(null);
  const [showAllCrops, setShowAllCrops] = useState(false);

  useAnimationFrame((time) => {
    if (!(cardRef.current && textRef.current && waveSpanRef.current)) return;

    if (startTimeRef.current === null) {
      startTimeRef.current = time;
    }

    const elapsed = ((time - startTimeRef.current) / 1000) % BEAM_DURATION;
    const beamOffset = (elapsed / BEAM_DURATION) * 100;

    const cardRect = cardRef.current.getBoundingClientRect();
    const textRect = textRef.current.getBoundingClientRect();

    const W = cardRect.width;
    const H = cardRect.height;
    const perimeter = 2 * (W + H);

    const textLeft = Math.max(0, textRect.left - cardRect.left);
    const textRight = Math.min(W, textRect.right - cardRect.left);

    const textStartPercent = (textLeft / perimeter) * 100;
    const textEndPercent = (textRight / perimeter) * 100;

    const span = waveSpanRef.current;

    if (beamOffset >= textStartPercent && beamOffset <= textEndPercent) {
      const t =
        (beamOffset - textStartPercent) / (textEndPercent - textStartPercent);
      span.style.backgroundPosition = `${95 - t * 90}% center`;
    } else if (beamOffset < textStartPercent) {
      span.style.backgroundPosition = "0% center";
    } else {
      span.style.backgroundPosition = "100% center";
    }
  });

  return (
    <div className="flex w-full items-center justify-center px-4 py-8">
      <div
        className="relative w-full max-w-5xl rounded-2xl shadow-xl"
        ref={cardRef}
        style={{
          backgroundColor: "#0F2A1E",
          borderColor: "#1F4A35",
          borderWidth: "1px",
          borderStyle: "solid",
        }}
      >
        <BorderBeam
          className="isolate -z-1"
          duration={BEAM_DURATION}
          size={BEAM_SIZE}
          colorFrom="#22C55E"
          colorTo="#BEF264"
        />

        <div className="absolute inset-x-0 top-0 z-20 flex -translate-y-1/2 items-center justify-center px-6">
          <p
            className="rounded-full px-4 py-1 text-center font-medium text-sm sm:text-base tracking-wide shadow-lg"
            ref={textRef}
            style={{
              backgroundColor: "#07130E",
              borderColor: "#1F4A35",
              borderWidth: "1px",
              borderStyle: "solid",
              color: "#F4FBF6",
            }}
          >
            <span
              ref={waveSpanRef}
              style={{
                backgroundImage:
                  "linear-gradient(90deg, currentColor 0%, currentColor 45%, #22C55E 47%, #BEF264 50%, #22C55E 53%, currentColor 55%, currentColor 100%)",
                backgroundSize: "250% 100%",
                backgroundRepeat: "no-repeat",
                backgroundClip: "text",
                WebkitBackgroundClip: "text",
                WebkitTextFillColor: "transparent",
                backgroundPosition: "0% center",
              }}
            >
              {t.titleMain}{" "}
              <span className="max-sm:hidden">{t.titleSub}</span>
            </span>
          </p>
        </div>

        <div className="flex flex-col gap-3 px-4 pt-9 pb-5 sm:px-6">
          <Marquee
            className="mask-x-from-85% [--duration:85s] [--gap:1rem]"
            repeat={2}
            pauseOnHover
          >
            {ROW_ONE_ITEMS.map((item) => (
              <CropBadgeCard key={item.id} item={item} />
            ))}
          </Marquee>

          <Marquee
            className="mask-x-from-85% [--duration:90s] [--gap:1rem]"
            repeat={2}
            reverse
            pauseOnHover
          >
            {ROW_TWO_ITEMS.map((item) => (
              <CropBadgeCard key={item.id} item={item} />
            ))}
          </Marquee>

          <div className="flex justify-center pt-1">
            <button
              type="button"
              onClick={() => setShowAllCrops((prev) => !prev)}
              className="inline-flex items-center gap-1.5 rounded-full px-3.5 py-1 text-xs font-semibold text-[#22C55E] transition-colors hover:bg-[#22C55E]/10"
              style={{
                border: "1px solid #1F4A35",
              }}
            >
              <span>
                {showAllCrops ? t.hideAll : t.viewAll}
              </span>
              {showAllCrops ? (
                <ChevronUp className="h-3.5 w-3.5" />
              ) : (
                <ChevronDown className="h-3.5 w-3.5" />
              )}
            </button>
          </div>

          {showAllCrops && (
            <div className="mt-2 grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-2 max-h-72 overflow-y-auto pr-1 pt-2 border-t border-[#1F4A35]">
              {ALL_59_CROPS.map((crop, idx) => (
                <div
                  key={crop.id}
                  className="flex items-center justify-between gap-2 rounded-lg bg-[#07130E] px-2.5 py-1.5 border border-[#1F4A35]"
                >
                  <span className="text-xs font-medium text-[#F4FBF6] truncate">
                    {idx + 1}. {crop.label}
                  </span>
                  <span className="text-[10px] font-mono text-[#22C55E] shrink-0">
                    {crop.sublabel.replace(" Classes", "").replace(" Class", "")}
                  </span>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default LogoCloud;
export { LogoCloud };
