"use client";

import React from "react";
import { LazyMotion, domAnimation, m } from "motion/react";

interface CardProps {
  number: string;
  title: string;
  description: string;
  colorTheme?: "orange" | "blue" | "purple" | "green";
  className?: string;
  rotate?: string;
  colors?: {
    bg: string;
    text: string;
    border: string;
  };
}

const Pin = ({ className }: { className?: string }) => (
  <svg
    xmlns="http://www.w3.org/2000/svg"
    width="24"
    height="24"
    viewBox="0 0 24 24"
    fill="currentColor"
    className={className}
  >
    <path stroke="none" d="M0 0h24v24H0z" fill="none" />
    <path d="M16 3a1 1 0 0 1 .117 1.993l-.117 .007v4.764l1.894 3.789a1 1 0 0 1 .1 .331l.006 .116v2a1 1 0 0 1 -.883 .993l-.117 .007h-4v4a1 1 0 0 1 -1.993 .117l-.007 -.117v-4h-4a1 1 0 0 1 -.993 -.883l-.007 -.117v-2a1 1 0 0 1 .06 -.34l.046 -.107l1.894 -3.791v-4.762a1 1 0 0 1 -.117 -1.993l.117 -.007h8z" />
  </svg>
);

const Card = ({
  number,
  title,
  description,
  colorTheme = "green",
  className = "",
  rotate = "",
  colors: customColors,
}: CardProps) => {
  const defaultBgColors = {
    orange: "bg-amber-500/10",
    blue: "bg-sky-500/10",
    purple: "bg-emerald-500/10",
    green: "bg-[#22C55E]/10",
  };
  const defaultTextColors = {
    orange: "text-[#FBBF24]",
    blue: "text-sky-400",
    purple: "text-[#BEF264]",
    green: "text-[#22C55E]",
  };
  const defaultBorderColors = {
    orange: "border-[#FBBF24]/25",
    blue: "border-sky-400/25",
    purple: "border-[#BEF264]/25",
    green: "border-[#22C55E]/25",
  };

  const bgColor = customColors?.bg || defaultBgColors[colorTheme];
  const textColor = customColors?.text || defaultTextColors[colorTheme];
  const borderColor = customColors?.border || defaultBorderColors[colorTheme];

  return (
    <div
      className={`relative w-full md:w-[290px] transition-transform duration-300 hover:z-30 hover:scale-105 ${rotate} ${className}`}
    >
      <div className="bg-[#0F2A1E] p-2.5 rounded-[24px] shadow-[0_14px_34px_rgba(0,0,0,0.45)] border border-[#1F4A35]">
        <Pin className={`w-7 h-7 ${textColor} z-20 mb-4 mx-auto`} />
        <div
          className={`${bgColor} border ${borderColor} rounded-[16px] p-[16px] h-full flex flex-col relative overflow-hidden`}
        >
          <span
            className={`${textColor} text-3xl font-bold font-mono mb-3 tracking-tight`}
          >
            {number}
          </span>
          <h3 className="text-xl font-bold text-[#F4FBF6] leading-snug mb-2">
            {title}
          </h3>
          <p className="text-[#B6CCBF] text-sm leading-relaxed">
            {description}
          </p>
        </div>
      </div>
    </div>
  );
};

export interface Step {
  title: string;
  description: string;
  colorTheme?: "orange" | "blue" | "purple" | "green";
  colors?: {
    bg: string;
    text: string;
    border: string;
  };
}

export interface StepPosition {
  className?: string;
  rotate?: string;
}

export interface HowItWorksProps {
  features?: Step[];
  className?: string;
  stepPositions?: StepPosition[];
}

const DEFAULT_CARD_POSITIONS: StepPosition[] = [
  { className: "md:absolute md:top-0 md:left-[12%]", rotate: "md:rotate-3" },
  {
    className: "md:absolute md:top-[130px] md:right-[12%]",
    rotate: "md:-rotate-3",
  },
  { className: "md:absolute md:top-[420px] md:left-[12%]", rotate: "md:rotate-3" },
  {
    className: "md:absolute md:top-[560px] md:right-[10%]",
    rotate: "md:-rotate-3",
  },
  { className: "md:absolute md:top-[840px] md:left-[14%]", rotate: "md:rotate-2" },
];

export default function HowItWorks({
  features,
  className = "",
  stepPositions,
}: HowItWorksProps) {
  const defaultFeatures: Step[] = [
    {
      title: "Upload Leaf Photo",
      description:
        "Pick a leaf photo or use your camera. The image and optional GPS coordinates are sent to the backend.",
      colorTheme: "green",
    },
    {
      title: "Quality & Plant Check",
      description:
        "Checks photo clarity and uses CLIP AI to verify it is a real plant leaf, rejecting non-plant photos.",
      colorTheme: "blue",
    },
    {
      title: "AI Disease Scan",
      description:
        "AgriSmart-AI (DINOv2) inspects the leaf across 59 crops and 387 classes to identify the disease and confidence.",
      colorTheme: "purple",
    },
    {
      title: "Severity & Weather Risk",
      description:
        "OpenCV calculates the infected leaf percentage while live weather data checks temperature and humidity spread risk.",
      colorTheme: "orange",
    },
    {
      title: "Treatments & PDF Report",
      description:
        "Fetches organic and chemical care steps from the knowledge base and creates a downloadable PDF report.",
      colorTheme: "green",
    },
  ];

  const data = features && features.length > 0 ? features : defaultFeatures;
  const positions = stepPositions || DEFAULT_CARD_POSITIONS;

  let height = 1130;
  if (data.length === 1) height = 380;
  else if (data.length === 2) height = 470;
  else if (data.length === 3) height = 760;
  else if (data.length === 4) height = 900;
  else height = 1130;

  return (
    <LazyMotion features={domAnimation}>
      <div className={`relative py-8 px-4 sm:px-8 ${className}`}>
        {/* Subtle horizontal notebook lines matching dark theme */}
        <div
          className="absolute inset-0 pointer-events-none opacity-[0.06]"
          style={{
            backgroundImage: "linear-gradient(#22C55E 1px, transparent 1px)",
            backgroundSize: "100% 36px",
            marginTop: "4px",
          }}
        />
        <div className="pointer-events-none absolute inset-y-0 left-0 w-1/4 bg-gradient-to-r from-[#07130E] to-transparent" />
        <div className="pointer-events-none absolute inset-y-0 right-0 w-1/4 bg-gradient-to-l from-[#07130E] to-transparent" />

        <div className="max-w-6xl mx-auto relative z-10">
          <div
            className="relative w-full max-w-[1000px] mx-auto flex flex-col space-y-6 md:space-y-0 md:block h-auto md:h-[var(--md-height)]"
            style={{ "--md-height": `${height}px` } as React.CSSProperties}
          >
            {data.length > 1 && (
              <svg
                className="absolute top-0 left-0 w-full h-full pointer-events-none hidden md:block z-0"
                viewBox={`0 0 1000 ${height}`}
                preserveAspectRatio="none"
              >
                {(() => {
                  const pathD = data.reduce((acc, _, index) => {
                    if (index >= data.length - 1) return acc;
                    if (index === 0)
                      return "M 290 150 C 500 150, 550 270, 710 270";
                    if (index === 1)
                      return acc + " C 850 270, 500 350, 290 450";
                    if (index === 2)
                      return acc + " C 290 600, 550 700, 740 700";
                    if (index === 3)
                      return acc + " C 920 700, 500 820, 290 880";
                    return acc;
                  }, "");
                  return (
                    <m.path
                      d={pathD}
                      stroke="currentColor"
                      className="text-[#22C55E]/40"
                      strokeWidth="2.5"
                      strokeDasharray="8 6"
                      fill="none"
                      strokeLinecap="round"
                      vectorEffect="non-scaling-stroke"
                      initial={{ strokeDashoffset: 0 }}
                      animate={{
                        strokeDashoffset: -140,
                      }}
                      transition={{
                        duration: 3,
                        repeat: Infinity,
                        ease: "linear",
                      }}
                    />
                  );
                })()}
              </svg>
            )}

            {data.map((step, index) => {
              const position = positions[index % positions.length];

              return (
                <Card
                  key={step.title}
                  number={`0${index + 1}`}
                  title={step.title}
                  description={step.description}
                  colorTheme={step.colorTheme || "green"}
                  colors={step.colors}
                  rotate={position.rotate}
                  className={position.className}
                />
              );
            })}
          </div>
        </div>
      </div>
    </LazyMotion>
  );
}
