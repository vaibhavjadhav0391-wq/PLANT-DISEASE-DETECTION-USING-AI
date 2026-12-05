import React, { useState, useRef, useEffect } from "react";
import {
  UploadCloud,
  Camera,
  X,
  Sparkles,
  ArrowLeft,
  AlertCircle,
  Download,
  Activity,
  CloudSun,
  ShieldAlert,
  Leaf,
  Layers,
  Globe,
} from "lucide-react";
import { BrandLogo } from "./BrandLogo";
import {
  TRANSLATIONS,
  normalizeLang,
  translateCropName,
  translateSeverityLabel,
  translateRiskLabel,
} from "@/lib/i18n";

const API_BASE = (import.meta.env.VITE_API_BASE_URL || "").replace(/\/+$/, "");
const apiUrl = (path?: string | null) => {
  if (!path) return "";
  if (path.startsWith("http://") || path.startsWith("https://")) return path;
  return `${API_BASE}${path.startsWith("/") ? "" : "/"}${path}`;
};

interface DiseaseDetectionProps {
  onBackToHome: () => void;
  language: string;
  onLanguageChange?: (lang: string) => void;
}

export const DiseaseDetection: React.FC<DiseaseDetectionProps> = ({
  onBackToHome,
  language,
  onLanguageChange,
}) => {
  const lang = normalizeLang(language);
  const t = TRANSLATIONS[lang].scanner;
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [previewUrl, setPreviewUrl] = useState<string | null>(null);
  const [isCameraActive, setIsCameraActive] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [loadingStep, setLoadingStep] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<any | null>(null);
  const [userLocation, setUserLocation] = useState<{ lat: number; lon: number } | null>(null);

  const fileInputRef = useRef<HTMLInputElement>(null);
  const videoRef = useRef<HTMLVideoElement>(null);
  const streamRef = useRef<MediaStream | null>(null);

  useEffect(() => {
    if (navigator.geolocation) {
      navigator.geolocation.getCurrentPosition(
        (pos) => {
          setUserLocation({
            lat: pos.coords.latitude,
            lon: pos.coords.longitude,
          });
        },
        () => {}
      );
    }
  }, []);

  useEffect(() => {
    return () => {
      stopCamera();
    };
  }, []);

  const handleFileSelect = (file: File) => {
    if (!file.type.startsWith("image/")) {
      setError("Please select a valid image file (PNG, JPG, JPEG, WEBP).");
      return;
    }
    setError(null);
    setSelectedFile(file);
    setPreviewUrl(URL.createObjectURL(file));
    setResult(null);
    stopCamera();
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    if (e.dataTransfer.files && e.dataTransfer.files.length > 0) {
      handleFileSelect(e.dataTransfer.files[0]);
    }
  };

  const startCamera = async () => {
    setError(null);
    setSelectedFile(null);
    setPreviewUrl(null);
    setResult(null);
    setIsCameraActive(true);

    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        video: { facingMode: "environment" },
      });
      streamRef.current = stream;
      if (videoRef.current) {
        videoRef.current.srcObject = stream;
      }
    } catch {
      setError("Camera permission denied or camera device not found.");
      setIsCameraActive(false);
    }
  };

  const stopCamera = () => {
    if (streamRef.current) {
      streamRef.current.getTracks().forEach((track) => track.stop());
      streamRef.current = null;
    }
    setIsCameraActive(false);
  };

  const capturePhoto = () => {
    if (!videoRef.current) return;
    const canvas = document.createElement("canvas");
    canvas.width = videoRef.current.videoWidth || 640;
    canvas.height = videoRef.current.videoHeight || 480;
    const ctx = canvas.getContext("2d");
    if (ctx) {
      ctx.drawImage(videoRef.current, 0, 0, canvas.width, canvas.height);
      canvas.toBlob((blob) => {
        if (blob) {
          const file = new File([blob], `leaf_capture_${Date.now()}.jpg`, {
            type: "image/jpeg",
          });
          handleFileSelect(file);
        }
      }, "image/jpeg");
    }
    stopCamera();
  };

  const clearSelection = () => {
    setSelectedFile(null);
    setPreviewUrl(null);
    setResult(null);
    setError(null);
    stopCamera();
  };

  const runAnalysis = async () => {
    if (!selectedFile) {
      setError("Please upload an image or take a photo first.");
      return;
    }

    setIsLoading(true);
    setError(null);
    setLoadingStep(t.stepValidating);

    const formData = new FormData();
    formData.append("image", selectedFile);
    formData.append("lang", lang);
    if (userLocation) {
      formData.append("lat", userLocation.lat.toString());
      formData.append("lon", userLocation.lon.toString());
    }

    try {
      setTimeout(() => setLoadingStep(t.stepScanning), 600);
      setTimeout(() => setLoadingStep(t.stepReport), 1600);

      const response = await fetch(apiUrl("/api/predict"), {
        method: "POST",
        body: formData,
        headers: {
          Accept: "application/json",
        },
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || data.message || data.error || "Prediction request failed.");
      }

      if (!data.success) {
        let rejectMsg = data.message || data.error || "Image could not be processed.";
        if (data.reason === "not_crop" && data.details) {
          rejectMsg += ` (Plant match: ${data.details.plant_score_percent}% vs Non-plant: ${data.details.non_plant_score_percent}%)`;
        }
        throw new Error(rejectMsg);
      }

      setResult(data.data);
    } catch (err: any) {
      setError(err.message || "An unexpected error occurred during analysis.");
    } finally {
      setIsLoading(false);
      setLoadingStep("");
    }
  };

  const severityLabel =
    result?.severity?.severity_label || result?.severity?.severity_category;
  const severityPercent =
    result?.severity?.severity_percent ?? result?.severity?.affected_percent;
  const isSevere = severityLabel?.toLowerCase().includes("severe");
  const isAccepted = result?.prediction_status === "accepted" && !result?.uncertain;

  const renderFieldContent = (value: unknown, fallback: string) => {
    if (Array.isArray(value) && value.length > 0) {
      return (
        <ul className="list-disc pl-4 space-y-1 text-xs sm:text-sm leading-relaxed" style={{ color: "#B6CCBF" }}>
          {value.map((item, idx) => (
            <li key={idx}>{String(item)}</li>
          ))}
        </ul>
      );
    }
    return (
      <p className="text-xs sm:text-sm leading-relaxed" style={{ color: "#B6CCBF" }}>
        {typeof value === "string" && value.trim() ? value : fallback}
      </p>
    );
  };

  return (
    <div className="min-h-screen pt-24 pb-20 px-4 sm:px-8 max-w-6xl mx-auto z-20 relative">
      {/* Top Header / Back Button & Brand */}
      <div className="flex items-center justify-between mb-8">
        <div className="flex items-center gap-4">
          <button
            onClick={onBackToHome}
            className="secondary-btn inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-semibold cursor-pointer"
          >
            <ArrowLeft className="w-4 h-4 text-[#22C55E]" />
            <span>{t.backToHome}</span>
          </button>
          <div className="hidden sm:block">
            <BrandLogo size="sm" showText={false} />
          </div>
        </div>

        <div className="flex items-center gap-3">
          {onLanguageChange && (
            <div className="inline-flex items-center gap-1 rounded-xl p-1 bg-[#0F2A1E] border border-[#1F4A35]">
              <Globe className="w-3.5 h-3.5 text-[#22C55E] ml-1.5 mr-0.5 hidden sm:block" />
              {[
                { code: "en", label: "EN" },
                { code: "mr", label: "मराठी" },
                { code: "hi", label: "हिंदी" },
              ].map((item) => (
                <button
                  key={item.code}
                  type="button"
                  onClick={() => onLanguageChange(item.code)}
                  className={`px-2.5 py-1 rounded-lg text-[11px] font-bold transition-colors cursor-pointer ${
                    lang === item.code
                      ? "bg-[#22C55E] text-[#04130B]"
                      : "text-[#B6CCBF] hover:text-[#F4FBF6]"
                  }`}
                >
                  {item.label}
                </button>
              ))}
            </div>
          )}
          <div className="hidden sm:flex items-center gap-2 text-xs" style={{ color: "#22C55E" }}>
            <span className="w-2 h-2 rounded-full animate-ping" style={{ backgroundColor: "#22C55E" }} />
            <span>{t.engineBadge}</span>
          </div>
        </div>
      </div>

      {/* Main Title */}
      <div className="text-center max-w-xl mx-auto mb-10">
        <h1 className="text-3xl sm:text-4xl font-extrabold tracking-tight mb-3" style={{ color: "#F4FBF6" }}>
          {t.title}
        </h1>
        <p className="text-sm leading-relaxed" style={{ color: "#B6CCBF" }}>
          {t.subtitle}
        </p>
      </div>

      {/* Input Section */}
      {!result && (
        <div
          className="max-w-2xl mx-auto p-6 sm:p-8 rounded-3xl shadow-2xl"
          style={{
            backgroundColor: "#0F2A1E",
            borderColor: "#1F4A35",
            borderWidth: "1px",
            borderStyle: "solid",
          }}
        >
          {error && (
            <div
              className="mb-6 p-4 rounded-xl flex items-start gap-3 text-xs sm:text-sm"
              style={{
                backgroundColor: "rgba(239, 68, 68, 0.12)",
                borderColor: "#EF4444",
                borderWidth: "1px",
                borderStyle: "solid",
                color: "#F4FBF6",
              }}
            >
              <AlertCircle className="w-5 h-5 text-[#EF4444] shrink-0 mt-0.5" />
              <span>{error}</span>
            </div>
          )}

          {/* Camera Viewfinder */}
          {isCameraActive && (
            <div
              className="relative rounded-2xl overflow-hidden aspect-video mb-6"
              style={{
                backgroundColor: "#07130E",
                borderColor: "#1F4A35",
                borderWidth: "1px",
                borderStyle: "solid",
              }}
            >
              <video
                ref={videoRef}
                autoPlay
                playsInline
                className="w-full h-full object-cover"
              />
              <div className="absolute bottom-4 inset-x-0 flex justify-center gap-4">
                <button
                  onClick={capturePhoto}
                  className="glow-button px-6 py-2.5 rounded-full font-bold text-xs uppercase tracking-wider flex items-center gap-2 cursor-pointer"
                >
                  <Camera className="w-4 h-4 text-[#04130B]" />
                  <span>{t.capturePhoto}</span>
                </button>
                <button
                  onClick={stopCamera}
                  className="px-4 py-2.5 rounded-full font-medium text-xs border"
                  style={{
                    backgroundColor: "#07130E",
                    borderColor: "#1F4A35",
                    color: "#F4FBF6",
                  }}
                >
                  {t.cancel}
                </button>
              </div>
            </div>
          )}

          {/* Image Preview Box */}
          {previewUrl && !isCameraActive && (
            <div
              className="relative rounded-2xl overflow-hidden mb-6 flex justify-center items-center max-h-96"
              style={{
                backgroundColor: "#07130E",
                borderColor: "#1F4A35",
                borderWidth: "1px",
                borderStyle: "solid",
              }}
            >
              <img
                src={previewUrl}
                alt="Selected Leaf"
                className="max-h-96 w-auto object-contain"
              />
              <button
                onClick={clearSelection}
                className="absolute top-3 right-3 w-8 h-8 rounded-full flex items-center justify-center transition-colors cursor-pointer"
                style={{
                  backgroundColor: "rgba(7, 19, 14, 0.8)",
                  color: "#F4FBF6",
                  border: "1px solid #1F4A35",
                }}
                title="Remove photo"
              >
                <X className="w-4 h-4" />
              </button>
            </div>
          )}

          {/* Drag & Drop Upload Area */}
          {!previewUrl && !isCameraActive && (
            <div
              onDragOver={(e) => e.preventDefault()}
              onDrop={handleDrop}
              onClick={() => fileInputRef.current?.click()}
              className="border-2 border-dashed rounded-2xl p-8 sm:p-12 text-center cursor-pointer transition-colors mb-6 group"
              style={{
                backgroundColor: "#07130E",
                borderColor: "#1F4A35",
              }}
            >
              <input
                ref={fileInputRef}
                type="file"
                accept="image/*"
                className="hidden"
                onChange={(e) => {
                  if (e.target.files && e.target.files[0]) {
                    handleFileSelect(e.target.files[0]);
                  }
                }}
              />
              <div
                className="w-14 h-14 rounded-2xl mx-auto flex items-center justify-center mb-4 group-hover:scale-110 transition-transform"
                style={{
                  backgroundColor: "rgba(34, 197, 94, 0.15)",
                  borderColor: "#1F4A35",
                  borderWidth: "1px",
                  borderStyle: "solid",
                  color: "#22C55E",
                }}
              >
                <UploadCloud className="w-7 h-7" />
              </div>
              <h3 className="text-base font-bold mb-1" style={{ color: "#F4FBF6" }}>
                {t.dropTitle}
              </h3>
              <p className="text-xs mb-3" style={{ color: "#B6CCBF" }}>
                {t.dropSub}
              </p>
              <span
                className="inline-block px-3 py-1 rounded-full text-xs font-semibold"
                style={{
                  backgroundColor: "rgba(34, 197, 94, 0.15)",
                  color: "#22C55E",
                }}
              >
                {t.browseFiles}
              </span>
            </div>
          )}

          {/* Action Buttons: Upload or Camera */}
          <div className="grid grid-cols-2 gap-3 mb-6">
            <button
              onClick={() => fileInputRef.current?.click()}
              className="secondary-btn flex items-center justify-center gap-2 py-3 px-4 rounded-xl text-xs font-semibold cursor-pointer"
            >
              <UploadCloud className="w-4 h-4 text-[#22C55E]" />
              <span>{t.uploadImage}</span>
            </button>

            <button
              onClick={startCamera}
              className="secondary-btn flex items-center justify-center gap-2 py-3 px-4 rounded-xl text-xs font-semibold cursor-pointer"
            >
              <Camera className="w-4 h-4 text-[#22C55E]" />
              <span>{t.openCamera}</span>
            </button>
          </div>

          <button
            onClick={runAnalysis}
            disabled={!selectedFile || isLoading}
            className={`w-full py-4 rounded-xl font-bold text-sm uppercase tracking-wider flex items-center justify-center gap-2 transition-all ${
              selectedFile && !isLoading
                ? "glow-button cursor-pointer"
                : "cursor-not-allowed opacity-50"
            }`}
            style={
              !selectedFile || isLoading
                ? {
                    backgroundColor: "#133527",
                    color: "#B6CCBF",
                    border: "1px solid #1F4A35",
                  }
                : undefined
            }
          >
            {isLoading ? (
              <>
                <div className="w-4 h-4 border-2 border-[#04130B] border-t-transparent rounded-full animate-spin" />
                <span>{loadingStep || t.analyzingDefault}</span>
              </>
            ) : (
              <>
                <Sparkles className="w-4 h-4 text-[#04130B]" />
                <span>{t.analyzeBtn}</span>
              </>
            )}
          </button>
        </div>
      )}

      {/* Results Section (AgriSmart-AI India Only) */}
      {result && (
        <div className="space-y-8 animate-in fade-in duration-500">
          {!isAccepted && (
            <div
              className="p-4 rounded-2xl flex items-start gap-3 text-xs sm:text-sm"
              style={{
                backgroundColor: "rgba(251, 191, 36, 0.12)",
                borderColor: "#FBBF24",
                borderWidth: "1px",
                borderStyle: "solid",
                color: "#F4FBF6",
              }}
            >
              <AlertCircle className="w-5 h-5 text-[#FBBF24] shrink-0 mt-0.5" />
              <span>
                {result.validation_message ||
                  `Uncertain prediction (confidence ${result.prediction?.confidence}%). Capture a clearer photo of a single leaf in good daylight before acting on any diagnosis.`}
              </span>
            </div>
          )}

          {/* Result Banner: Predicted Crop, Disease, AgriSmart-AI Confidence, Prediction Status & PDF Download */}
          <div
            className="p-6 sm:p-8 rounded-3xl flex flex-col md:flex-row items-start md:items-center justify-between gap-6 shadow-2xl"
            style={{
              backgroundColor: "#0F2A1E",
              borderColor: "#1F4A35",
              borderWidth: "1px",
              borderStyle: "solid",
            }}
          >
            <div>
              <div className="flex items-center gap-2.5 mb-2">
                <span
                  className="w-2.5 h-2.5 rounded-full"
                  style={{ backgroundColor: isAccepted ? "#22C55E" : "#FBBF24" }}
                />
                <span
                  className="text-xs uppercase font-bold tracking-wider"
                  style={{ color: isAccepted ? "#22C55E" : "#FBBF24" }}
                >
                  {t.statusPrefix} {isAccepted ? t.statusAccepted : t.statusUncertain}
                </span>
              </div>

              <h2 className="text-2xl sm:text-3xl font-extrabold mb-2" style={{ color: "#F4FBF6" }}>
                {isAccepted
                  ? result.prediction?.display_name || result.prediction?.class
                  : t.uncertainTitle}
              </h2>

              <p className="text-xs sm:text-sm" style={{ color: "#B6CCBF" }}>
                {t.predictedCrop}{" "}
                <strong style={{ color: "#F4FBF6" }}>
                  {translateCropName(result.prediction?.plant, lang)}
                </strong>{" "}
                • {t.predictedDisease}{" "}
                <strong style={{ color: "#FBBF24" }}>
                  {isAccepted
                    ? result.prediction?.disease
                    : `${result.prediction?.disease} ${t.tentative}`}
                </strong>
                {result.prediction?.crop_ambiguous && (
                  <span className="ml-2 text-xs" style={{ color: "#FBBF24" }}>
                    {t.ambiguous}
                  </span>
                )}
              </p>
            </div>

            <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-3 w-full md:w-auto">
              <div
                className="px-5 py-3 rounded-2xl text-center"
                style={{
                  backgroundColor: "rgba(34, 197, 94, 0.15)",
                  borderColor: "#1F4A35",
                  borderWidth: "1px",
                  borderStyle: "solid",
                }}
              >
                <div className="text-[11px] font-semibold uppercase" style={{ color: "#22C55E" }}>
                  {t.modelConfidence}
                </div>
                <div className="text-2xl font-black" style={{ color: "#F4FBF6" }}>
                  {result.prediction?.confidence}%
                </div>
                <div className="text-[10px]" style={{ color: "#B6CCBF" }}>
                  {t.confidenceSub}
                </div>
              </div>

              {(result.report_id || result.pdf_url) && (
                <a
                  href={
                    result.report_id
                      ? apiUrl(`/api/report/${result.report_id}?lang=${lang}`)
                      : apiUrl(result.pdf_url)
                  }
                  download={`AgriVision_Report_${lang}.pdf`}
                  className="glow-button inline-flex items-center justify-center gap-2 px-5 py-3 rounded-2xl font-bold text-xs uppercase tracking-wider cursor-pointer"
                >
                  <Download className="w-4 h-4 stroke-[2.5] text-[#04130B]" />
                  <span>{t.downloadPdf}</span>
                </a>
              )}
            </div>
          </div>

          {/* Image Preview & Top 5 Alternative Predictions */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Image Preview */}
            <div
              className="p-6 rounded-2xl"
              style={{
                backgroundColor: "#0F2A1E",
                borderColor: "#1F4A35",
                borderWidth: "1px",
                borderStyle: "solid",
              }}
            >
              <div className="flex items-center justify-between mb-4">
                <div className="flex items-center gap-2 text-sm font-bold" style={{ color: "#F4FBF6" }}>
                  <Leaf className="w-4 h-4 text-[#22C55E]" />
                  <span>{t.uploadedLeafImage}</span>
                </div>
                <span className="text-xs font-mono" style={{ color: "#22C55E" }}>{t.previewTag}</span>
              </div>
              <div
                className="rounded-xl overflow-hidden aspect-video flex items-center justify-center"
                style={{ backgroundColor: "#07130E", border: "1px solid #1F4A35" }}
              >
                <img
                  src={apiUrl(result.uploaded_image_url)}
                  alt="Uploaded Leaf"
                  className="w-full h-full object-contain"
                />
              </div>
            </div>

            {/* Top 5 Alternative Predictions */}
            <div
              className="p-6 rounded-2xl flex flex-col justify-between"
              style={{
                backgroundColor: "#0F2A1E",
                borderColor: "#1F4A35",
                borderWidth: "1px",
                borderStyle: "solid",
              }}
            >
              <div>
                <div className="flex items-center justify-between mb-4">
                  <div className="flex items-center gap-2 text-sm font-bold" style={{ color: "#F4FBF6" }}>
                    <Layers className="w-4 h-4 text-[#22C55E]" />
                    <span>{t.top5Title}</span>
                  </div>
                  <span className="text-xs font-mono" style={{ color: "#22C55E" }}>
                    {t.classesTag}
                  </span>
                </div>

                <div className="space-y-3">
                  {(result.prediction?.top_k || []).slice(0, 5).map((item: any, idx: number) => (
                    <div
                      key={idx}
                      className="p-3 rounded-xl flex items-center justify-between gap-3"
                      style={{ backgroundColor: "#07130E", border: "1px solid #1F4A35" }}
                    >
                      <span className="text-xs sm:text-sm truncate" style={{ color: "#F4FBF6" }}>
                        {idx + 1}. {item.display_name || item.class}
                      </span>
                      <span className="font-mono text-xs sm:text-sm font-bold shrink-0" style={{ color: "#22C55E" }}>
                        {item.confidence}%
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>

          {/* Disease Severity & Weather Risk */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Disease Severity (HSV image processing, clearly separate from model confidence) */}
            <div
              className="p-6 rounded-2xl"
              style={{
                backgroundColor: "#0F2A1E",
                borderColor: "#1F4A35",
                borderWidth: "1px",
                borderStyle: "solid",
              }}
            >
              <div className="flex items-center gap-2 text-sm font-bold mb-3" style={{ color: "#F4FBF6" }}>
                <Activity className="w-4 h-4" style={{ color: isSevere ? "#EF4444" : "#FBBF24" }} />
                <span>{t.diseaseSeverity}</span>
              </div>
              <div
                className="text-2xl font-black mb-1"
                style={{ color: isSevere ? "#EF4444" : "#FBBF24" }}
              >
                {translateSeverityLabel(severityLabel, lang)}
              </div>
              <div className="text-xs mb-4" style={{ color: "#B6CCBF" }}>
                {t.affectedLeafArea}{" "}
                <strong style={{ color: "#F4FBF6" }}>
                  {severityPercent != null ? `${severityPercent}%` : t.unavailable}
                </strong>
                <div className="text-[10px] mt-1 opacity-80">
                  {t.severityNote}
                </div>
              </div>
              <div
                className="w-full h-2 rounded-full overflow-hidden"
                style={{ backgroundColor: "#07130E", border: "1px solid #1F4A35" }}
              >
                <div
                  className="h-full rounded-full transition-all duration-1000"
                  style={{
                    width: `${
                      severityPercent != null
                        ? Math.min(100, Math.max(severityPercent > 0 ? 4 : 0, severityPercent))
                        : 0
                    }%`,
                    backgroundColor: isSevere ? "#EF4444" : "#FBBF24",
                  }}
                />
              </div>
            </div>

            {/* Weather Risk Card */}
            <div
              className="p-6 rounded-2xl"
              style={{
                backgroundColor: "#0F2A1E",
                borderColor: "#1F4A35",
                borderWidth: "1px",
                borderStyle: "solid",
              }}
            >
              <div className="flex items-center gap-2 text-sm font-bold mb-3" style={{ color: "#F4FBF6" }}>
                <CloudSun className="w-4 h-4 text-[#22C55E]" />
                <span>{t.weatherSpreadRisk}</span>
              </div>
              <div className="text-2xl font-black mb-1" style={{ color: "#F4FBF6" }}>
                {translateRiskLabel(result.weather_risk?.risk_level, lang)}
              </div>
              {result.weather && (
                <div className="text-xs font-mono mb-2" style={{ color: "#22C55E" }}>
                  {result.weather.temperature_c}°C • {result.weather.humidity_percent}% RH • {result.weather.description}
                </div>
              )}
              <p className="text-xs leading-relaxed" style={{ color: "#B6CCBF" }}>
                {result.weather_risk?.note ||
                  (result.weather_error
                    ? `${t.weatherUnavailablePrefix} (${result.weather_error}).`
                    : t.weatherLocationHint)}
              </p>
            </div>
          </div>

          {/* Treatment Advisory (only when prediction is accepted/sufficiently reliable) */}
          {isAccepted && result.disease_info ? (
            <div
              className="p-6 sm:p-8 rounded-3xl"
              style={{
                backgroundColor: "#0F2A1E",
                borderColor: "#1F4A35",
                borderWidth: "1px",
                borderStyle: "solid",
              }}
            >
              <div className="flex items-center justify-between gap-2 mb-6">
                <div className="flex items-center gap-2 text-base font-bold" style={{ color: "#F4FBF6" }}>
                  <ShieldAlert className="w-5 h-5 text-[#22C55E]" />
                  <span>{t.treatmentAdvisory}</span>
                </div>
                {result.disease_info.note && (
                  <span className="text-xs" style={{ color: "#FBBF24" }}>
                    {result.disease_info.note}
                  </span>
                )}
              </div>

              {result.disease_info.symptoms || result.disease_info.treatment || result.disease_info.prevention ? (
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6 text-sm">
                  <div
                    className="p-5 rounded-2xl"
                    style={{ backgroundColor: "#07130E", border: "1px solid #1F4A35" }}
                  >
                    <h4 className="font-bold text-xs uppercase tracking-wider mb-2" style={{ color: "#22C55E" }}>
                      {t.symptomsHeading}
                    </h4>
                    <div className="mb-3">
                      {renderFieldContent(
                        result.disease_info.symptoms || result.disease_info.cause,
                        t.symptomsFallback
                      )}
                    </div>
                    {result.disease_info.cause && (
                      <div className="text-xs" style={{ color: "#B6CCBF" }}>
                        <strong style={{ color: "#F4FBF6" }}>{t.causalAgent}</strong> {result.disease_info.cause}
                      </div>
                    )}
                  </div>

                  <div
                    className="p-5 rounded-2xl"
                    style={{ backgroundColor: "#07130E", border: "1px solid #1F4A35" }}
                  >
                    <h4 className="font-bold text-xs uppercase tracking-wider mb-2" style={{ color: "#22C55E" }}>
                      {t.managementHeading}
                    </h4>
                    <div className="mb-3">
                      {renderFieldContent(
                        result.disease_info.treatment,
                        t.managementFallback
                      )}
                    </div>
                    {result.disease_info.pesticide && (
                      <div className="text-xs" style={{ color: "#B6CCBF" }}>
                        <strong style={{ color: "#F4FBF6" }}>{t.recommendedAgent}</strong> {result.disease_info.pesticide}
                      </div>
                    )}
                  </div>

                  <div
                    className="p-5 rounded-2xl"
                    style={{ backgroundColor: "#07130E", border: "1px solid #1F4A35" }}
                  >
                    <h4 className="font-bold text-xs uppercase tracking-wider mb-2" style={{ color: "#22C55E" }}>
                      {t.organicHeading}
                    </h4>
                    {renderFieldContent(
                      result.disease_info.organic,
                      t.organicFallback
                    )}
                  </div>

                  <div
                    className="p-5 rounded-2xl"
                    style={{ backgroundColor: "#07130E", border: "1px solid #1F4A35" }}
                  >
                    <h4 className="font-bold text-xs uppercase tracking-wider mb-2" style={{ color: "#22C55E" }}>
                      {t.preventativeHeading}
                    </h4>
                    <div className="mb-3">
                      {renderFieldContent(
                        result.disease_info.prevention,
                        t.preventativeFallback
                      )}
                    </div>
                    {(result.disease_info.fertilizer || result.disease_info.watering) && (
                      <div className="text-xs space-y-1" style={{ color: "#B6CCBF" }}>
                        {result.disease_info.fertilizer && (
                          <div>
                            <strong style={{ color: "#F4FBF6" }}>{t.fertilizer}</strong> {result.disease_info.fertilizer}
                          </div>
                        )}
                        {result.disease_info.watering && (
                          <div>
                            <strong style={{ color: "#F4FBF6" }}>{t.watering}</strong> {result.disease_info.watering}
                          </div>
                        )}
                      </div>
                    )}
                  </div>
                </div>
              ) : (
                <p className="text-xs sm:text-sm" style={{ color: "#B6CCBF" }}>
                  {result.disease_info.note}
                </p>
              )}
            </div>
          ) : (
            <div
              className="p-6 rounded-2xl text-xs sm:text-sm"
              style={{
                backgroundColor: "#0F2A1E",
                border: "1px solid #FBBF24",
                color: "#B6CCBF",
              }}
            >
              <strong style={{ color: "#FBBF24" }}>{t.withheldTitle}</strong>{" "}
              {t.withheldBody}
            </div>
          )}

          {/* Scan Another Leaf */}
          <div className="text-center pt-4">
            <button
              onClick={clearSelection}
              className="glow-button inline-flex items-center gap-2 px-8 py-3.5 rounded-xl font-bold text-sm uppercase tracking-wider cursor-pointer"
            >
              <Sparkles className="w-4 h-4 text-[#04130B]" />
              <span>{t.scanAnother}</span>
            </button>
          </div>
        </div>
      )}
    </div>
  );
};
