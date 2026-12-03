import React from "react";
import HowItWorksBoard, { type Step } from "@/components/ui/how-it-works";

const PHOTO_PIPELINE_STEPS: Step[] = [
  {
    title: "Upload Leaf Photo",
    description:
      "You pick a leaf image or snap a photo with your camera. The image (and optional GPS location) is sent to the backend.",
    colorTheme: "green",
  },
  {
    title: "Quality & Leaf Check",
    description:
      "First, the image clarity and size are checked. Next, CLIP AI confirms it is a real plant leaf and rejects non-plant photos.",
    colorTheme: "blue",
  },
  {
    title: "AI Disease Scan",
    description:
      "The photo goes to the DINOv2 AI model (59 crops / 387 classes) to detect the crop, disease name, and confidence score.",
    colorTheme: "purple",
  },
  {
    title: "Severity & Weather Risk",
    description:
      "OpenCV measures how much leaf area is damaged, while live temperature and humidity check if the disease may spread.",
    colorTheme: "orange",
  },
  {
    title: "Treatment & PDF Report",
    description:
      "When confident, organic and chemical care steps are matched from our database and saved into a downloadable PDF report.",
    colorTheme: "green",
  },
];

export const HowItWorks: React.FC = () => {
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
            <span>Photo Processing Pipeline</span>
          </div>
          <h2
            className="text-3xl sm:text-4xl font-extrabold tracking-tight mb-4"
            style={{ color: "#F4FBF6" }}
          >
            What Happens After You Upload a Leaf Photo
          </h2>
          <p
            className="text-sm sm:text-base leading-relaxed"
            style={{ color: "#B6CCBF" }}
          >
            Follow the exact five steps your uploaded photo goes through — from camera capture to your downloadable diagnosis PDF.
          </p>
        </div>

        <HowItWorksBoard features={PHOTO_PIPELINE_STEPS} />
      </div>
    </section>
  );
};
