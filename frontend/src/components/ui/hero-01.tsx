import HeroSection from "@/components/ui/hero-01-utils/hero";
import type { NavigationSection } from "@/components/ui/hero-01-utils/header";
import Header from "@/components/ui/hero-01-utils/header";
import BrandSlider, {
  BrandList,
} from "@/components/ui/hero-01-utils/brand-slider";
import type { AvatarList } from "@/components/ui/hero-01-utils/hero";
import InkRidges from "@/components/ui/ink-ridges";
import { TRANSLATIONS, normalizeLang } from "@/lib/i18n";

interface AgencyHeroSectionProps {
  onLaunchApp?: () => void;
  activeLanguage?: string;
  onLanguageChange?: (lang: string) => void;
}

export default function AgencyHeroSection({
  onLaunchApp,
  activeLanguage = "en",
  onLanguageChange,
}: AgencyHeroSectionProps) {
  const lang = normalizeLang(activeLanguage);
  const t = TRANSLATIONS[lang];

  const avatarList: AvatarList[] = [
    { name: "Shrutee Bhosale", initials: "SB" },
    { name: "Priya Vishwnath Tathe", initials: "PT" },
    { name: "Khushi Krushna Chaudhari", initials: "KC" },
    { name: "Vaishnavi Sukhdev Divte", initials: "VD" },
  ];

  const navigationData: NavigationSection[] = [
    {
      title: t.nav.home,
      href: "#home",
      isActive: true,
    },
    {
      title: t.nav.features,
      href: "#features",
    },
    {
      title: t.nav.howItWorks,
      href: "#how-it-works",
    },
    {
      title: t.nav.technologies,
      href: "#technologies",
    },
    {
      title: t.nav.team,
      href: "#team",
    },
  ];

  const brandList: BrandList[] = [
    {
      image:
        "https://cdn.21st.dev/assets/localized/d824c259df6b2b2962fbef96e68a6877cab689b19246e3dc34ac9e7b144d32bd.svg",
      name: "DINOv2 ViT-B/14",
    },
    {
      image:
        "https://cdn.21st.dev/assets/localized/266083df0c7d0633f145889af4700d18e62b8f2c068fd8ab73d5a94b87a5a5cb.svg",
      name: "PyTorch",
    },
    {
      image:
        "https://cdn.21st.dev/assets/localized/91d1c562d12ba69aa7525d3782c6c6223b90e302073d59769dfce665ab9a83b7.svg",
      name: "CLIP Gate",
    },
    {
      image:
        "https://cdn.21st.dev/assets/localized/f50b06ae2b7bf86d199b0ac986a47442f4a198d2f6dd81a9fe83c43022608498.svg",
      name: "OpenWeather",
    },
    {
      image:
        "https://cdn.21st.dev/assets/localized/3ad67ddda671655df765a507c9bcc7b67e4138a1ffe903ace17cef99c5c972a3.svg",
      name: "Smart Agronomy",
    },
  ];

  return (
    <div className="relative w-full bg-[#07130E] text-[#B6CCBF]">
      <Header
        navigationData={navigationData}
        onLaunchApp={onLaunchApp}
        activeLanguage={activeLanguage}
        onLanguageChange={onLanguageChange}
      />
      <main>
        {/* InkRidges procedural living mountain canvas background */}
        <InkRidges
          layers={4}
          seed={11}
          horizon={0.64}
          mist={0.62}
          drift={0.045}
          parallax={0.03}
          paintIn={2400}
          sun={true}
          sunPosition={[0.82, 0.76]}
          sunSize={0.07}
          sunColor="#22C55E"
          inkColor="#22C55E"
          moon={false}
          scrollDepth={0.35}
          grain={0.25}
          clouds={0.3}
          glow={0.5}
          birds={5}
          birdsEvery={12}
          label="Misty mountain agricultural landscape painted by code"
          className="w-full bg-[#07130E]"
        >
          <HeroSection avatarList={avatarList} onLaunchApp={onLaunchApp} language={lang} />
        </InkRidges>
        <BrandSlider brandList={brandList} />
      </main>
    </div>
  );
}
