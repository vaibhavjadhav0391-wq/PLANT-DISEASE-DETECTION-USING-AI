import React from "react";
import {
  Globe,
  Languages,
  Sparkles,
  Sprout,
  Apple,
  Wheat,
  Grape,
  Leaf,
  Citrus,
  Cherry,
} from "lucide-react";

export interface ShowcaseBadgeItem {
  id: string;
  label: string;
  sublabel: string;
  kind: "lang" | "fruit" | "grain" | "citrus" | "leaf" | "sprout";
}

export const LANGUAGE_ITEMS: ShowcaseBadgeItem[] = [
  { id: "lang-en", label: "English", sublabel: "AI Diagnostic Core", kind: "lang" },
  { id: "lang-mr", label: "मराठी", sublabel: "शेतकरी मित्र AI सहाय्यक", kind: "lang" },
  { id: "lang-hi", label: "हिंदी", sublabel: "कृषि स्वास्थ्य मार्गदर्शक", kind: "lang" },
];

export const ALL_59_CROPS: ShowcaseBadgeItem[] = [
  { id: "apple", label: "Apple (सफरचंद)", sublabel: "6 Classes", kind: "fruit" },
  { id: "ash_gourd", label: "Ash Gourd (कोहळा)", sublabel: "4 Classes", kind: "sprout" },
  { id: "banana", label: "Banana (केळी)", sublabel: "16 Classes", kind: "leaf" },
  { id: "bean", label: "Bean (घेवडा)", sublabel: "6 Classes", kind: "sprout" },
  { id: "bell_pepper", label: "Bell Pepper (ढोबळी मिरची)", sublabel: "3 Classes", kind: "sprout" },
  { id: "betel", label: "Betel (नागवेल / पान)", sublabel: "6 Classes", kind: "leaf" },
  { id: "bitter_gourd", label: "Bitter Gourd (कारले)", sublabel: "4 Classes", kind: "sprout" },
  { id: "black_gram", label: "Black Gram (उडीद)", sublabel: "7 Classes", kind: "grain" },
  { id: "blueberry", label: "Blueberry (ब्लूबेरी)", sublabel: "1 Class", kind: "fruit" },
  { id: "bottle_gourd", label: "Bottle Gourd (दुधी भोपळा)", sublabel: "5 Classes", kind: "sprout" },
  { id: "brinjal_eggplant", label: "Brinjal / Eggplant (वांगी)", sublabel: "11 Classes", kind: "sprout" },
  { id: "cabbage", label: "Cabbage (कोबी)", sublabel: "4 Classes", kind: "leaf" },
  { id: "cashew", label: "Cashew (काजू)", sublabel: "5 Classes", kind: "fruit" },
  { id: "cauliflower", label: "Cauliflower (फ्लॉवर)", sublabel: "6 Classes", kind: "leaf" },
  { id: "cherry", label: "Cherry (चेरी)", sublabel: "3 Classes", kind: "fruit" },
  { id: "chilli", label: "Chilli (मिरची)", sublabel: "5 Classes", kind: "sprout" },
  { id: "citrus_orange", label: "Citrus / Orange (संत्रा)", sublabel: "14 Classes", kind: "citrus" },
  { id: "coconut", label: "Coconut (नारळ)", sublabel: "5 Classes", kind: "leaf" },
  { id: "coffee", label: "Coffee (कॉफी)", sublabel: "5 Classes", kind: "leaf" },
  { id: "corn_maize", label: "Corn / Maize (मका)", sublabel: "9 Classes", kind: "grain" },
  { id: "cotton", label: "Cotton (कापूस)", sublabel: "10 Classes", kind: "sprout" },
  { id: "cowpea", label: "Cowpea (चवळी)", sublabel: "4 Classes", kind: "grain" },
  { id: "cucumber", label: "Cucumber (काकडी)", sublabel: "9 Classes", kind: "sprout" },
  { id: "custard_apple", label: "Custard Apple (सीताफळ)", sublabel: "6 Classes", kind: "fruit" },
  { id: "finger_millet_ragi", label: "Finger Millet / Ragi (नाचणी)", sublabel: "5 Classes", kind: "grain" },
  { id: "garlic", label: "Garlic (लसूण)", sublabel: "3 Classes", kind: "sprout" },
  { id: "ginger", label: "Ginger (आले)", sublabel: "3 Classes", kind: "sprout" },
  { id: "grape", label: "Grape (द्राक्षे)", sublabel: "8 Classes", kind: "fruit" },
  { id: "groundnut", label: "Groundnut (भुईमूग)", sublabel: "6 Classes", kind: "grain" },
  { id: "guava", label: "Guava (पेरू)", sublabel: "9 Classes", kind: "fruit" },
  { id: "jamun", label: "Jamun (जांभूळ)", sublabel: "6 Classes", kind: "fruit" },
  { id: "jute", label: "Jute (ताग)", sublabel: "5 Classes", kind: "leaf" },
  { id: "lemon", label: "Lemon (लिंबू)", sublabel: "9 Classes", kind: "citrus" },
  { id: "lentil", label: "Lentil (मसूर)", sublabel: "4 Classes", kind: "grain" },
  { id: "malabar_spinach", label: "Malabar Spinach (मायाळू)", sublabel: "3 Classes", kind: "leaf" },
  { id: "mango", label: "Mango (आंबा)", sublabel: "8 Classes", kind: "fruit" },
  { id: "moringa", label: "Moringa (शेवगा)", sublabel: "4 Classes", kind: "leaf" },
  { id: "okra", label: "Okra (भेंडी)", sublabel: "7 Classes", kind: "sprout" },
  { id: "onion", label: "Onion (कांदा)", sublabel: "10 Classes", kind: "sprout" },
  { id: "papaya", label: "Papaya (पपई)", sublabel: "8 Classes", kind: "fruit" },
  { id: "peach", label: "Peach (पीच)", sublabel: "5 Classes", kind: "fruit" },
  { id: "pomegranate", label: "Pomegranate (डाळिंब)", sublabel: "7 Classes", kind: "fruit" },
  { id: "potato", label: "Potato (बटाटा)", sublabel: "5 Classes", kind: "sprout" },
  { id: "pumpkin", label: "Pumpkin (भोपळा)", sublabel: "5 Classes", kind: "sprout" },
  { id: "radish", label: "Radish (मुळा)", sublabel: "5 Classes", kind: "sprout" },
  { id: "raspberry", label: "Raspberry (रास्पबेरी)", sublabel: "1 Class", kind: "fruit" },
  { id: "rice", label: "Rice (भात / तांदूळ)", sublabel: "13 Classes", kind: "grain" },
  { id: "soybean", label: "Soybean (सोयाबीन)", sublabel: "10 Classes", kind: "grain" },
  { id: "spinach", label: "Spinach (पालक)", sublabel: "5 Classes", kind: "leaf" },
  { id: "squash", label: "Squash (स्क्वॅश)", sublabel: "2 Classes", kind: "sprout" },
  { id: "strawberry", label: "Strawberry (स्ट्रॉबेरी)", sublabel: "3 Classes", kind: "fruit" },
  { id: "sugarcane", label: "Sugarcane (ऊस)", sublabel: "12 Classes", kind: "grain" },
  { id: "sunflower", label: "Sunflower (सूर्यफूल)", sublabel: "4 Classes", kind: "sprout" },
  { id: "tea", label: "Tea (चहा)", sublabel: "10 Classes", kind: "leaf" },
  { id: "tobacco", label: "Tobacco (तंबाखू)", sublabel: "3 Classes", kind: "leaf" },
  { id: "tomato", label: "Tomato (टोमॅटो)", sublabel: "18 Classes", kind: "sprout" },
  { id: "turmeric", label: "Turmeric (हळद)", sublabel: "7 Classes", kind: "leaf" },
  { id: "watermelon", label: "Watermelon (कलिंगड)", sublabel: "4 Classes", kind: "fruit" },
  { id: "wheat", label: "Wheat (गहू)", sublabel: "16 Classes", kind: "grain" },
];

const renderIcon = (item: ShowcaseBadgeItem) => {
  if (item.id === "lang-en") return <Globe className="w-5 h-5 text-[#22C55E] shrink-0" />;
  if (item.id === "lang-mr") return <Languages className="w-5 h-5 text-[#22C55E] shrink-0" />;
  if (item.id === "lang-hi") return <Sparkles className="w-5 h-5 text-[#22C55E] shrink-0" />;
  if (item.id === "apple") return <Apple className="w-5 h-5 text-[#22C55E] shrink-0" />;
  if (item.id === "grape") return <Grape className="w-5 h-5 text-[#22C55E] shrink-0" />;
  if (item.id === "cherry") return <Cherry className="w-5 h-5 text-[#22C55E] shrink-0" />;

  switch (item.kind) {
    case "grain":
      return <Wheat className="w-5 h-5 text-[#22C55E] shrink-0" />;
    case "citrus":
      return <Citrus className="w-5 h-5 text-[#22C55E] shrink-0" />;
    case "fruit":
      return <Apple className="w-5 h-5 text-[#22C55E] shrink-0" />;
    case "leaf":
      return <Leaf className="w-5 h-5 text-[#22C55E] shrink-0" />;
    default:
      return <Sprout className="w-5 h-5 text-[#22C55E] shrink-0" />;
  }
};

export const CropBadgeCard: React.FC<{ item: ShowcaseBadgeItem }> = ({ item }) => (
  <div
    className="flex shrink-0 items-center gap-3 px-4 py-2 rounded-xl transition-colors duration-200 hover:border-[#22C55E] hover:bg-[#0B1E15]"
    style={{
      backgroundColor: "#07130E",
      borderColor: "#1F4A35",
      borderWidth: "1px",
      borderStyle: "solid",
    }}
  >
    {renderIcon(item)}
    <div className="text-left whitespace-nowrap">
      <div className="text-sm font-semibold text-[#F4FBF6]">{item.label}</div>
      <div className="text-[11px] text-[#B6CCBF]">{item.sublabel}</div>
    </div>
  </div>
);

export const Logo01 = () => <CropBadgeCard item={LANGUAGE_ITEMS[0]} />;
export const Logo02 = () => <CropBadgeCard item={LANGUAGE_ITEMS[1]} />;
export const Logo03 = () => <CropBadgeCard item={LANGUAGE_ITEMS[2]} />;
export const Logo04 = () => <CropBadgeCard item={ALL_59_CROPS[55]} />;
export const Logo05 = () => <CropBadgeCard item={ALL_59_CROPS[19]} />;
export const Logo06 = () => <CropBadgeCard item={ALL_59_CROPS[27]} />;
export const Logo07 = () => <CropBadgeCard item={ALL_59_CROPS[0]} />;
export const Logo08 = () => <CropBadgeCard item={ALL_59_CROPS[42]} />;
