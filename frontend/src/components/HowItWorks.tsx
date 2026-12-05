import React from "react";
import HowItWorksBoard, { type Step } from "@/components/ui/how-it-works";
import { TRANSLATIONS, normalizeLang } from "@/lib/i18n";

const STEP_THEMES: Array<Step["colorTheme"]> = ["green", "blue", "purple", "orange", "green"];

export const HowItWorks: React.FC<{ language?: string }> = ({ language = "en" }) => {
  const t = TRANSLATIONS[normalizeLang(language)].howItWorks;
  const localizedSteps: Step[] = t.steps.map((step, idx) => ({
    title: step.title,
    description: step.description,
    colorTheme: STEP_THEMES[idx] || "green",
  }));

  return (
    <section id="how-it-works" className="relative py-20 px-4 sm:px-8 z-20">
      <div className="max-w-7xl mx-auto">
        <div className="text-center max-w-2xl mx-auto mb-10">
          <div
            className="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-semibold uppercase tracking-wider mb-3"
            style={{
              backgroundColor: "rgba(34, 197, 94, 0.15)",
              borderColor: "#1F4A35",
              borderWidth: "1px",
              borderStyle: "solid",
              color: "#22C55E",
            }}
          >
            <span>{t.badge}</span>
          </div>
          <h2
            className="text-3xl sm:text-4xl font-extrabold tracking-tight mb-4"
            style={{ color: "#F4FBF6" }}
          >
            {t.heading}
          </h2>
          <p
            className="text-sm sm:text-base leading-relaxed"
            style={{ color: "#B6CCBF" }}
          >
            {t.subheading}
          </p>
        </div>

        <HowItWorksBoard features={localizedSteps} />
      </div>
    </section>
  );
};
