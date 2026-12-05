export type LanguageCode = "en" | "mr" | "hi";

export function normalizeLang(lang?: string): LanguageCode {
  if (lang === "mr" || lang === "hi") return lang;
  return "en";
}

export const CROP_TRANSLATIONS: Record<string, Record<LanguageCode, string>> = {
  apple: { en: "Apple", mr: "सफरचंद (Apple)", hi: "सेब (Apple)" },
  "ash gourd": { en: "Ash Gourd", mr: "कोहळा (Ash Gourd)", hi: "पेठा (Ash Gourd)" },
  banana: { en: "Banana", mr: "केळी (Banana)", hi: "केला (Banana)" },
  bean: { en: "Bean", mr: "घेवडा (Bean)", hi: "सेम (Bean)" },
  "bell pepper": { en: "Bell Pepper", mr: "ढोबळी मिरची (Bell Pepper)", hi: "शिमला मिर्च (Bell Pepper)" },
  betel: { en: "Betel", mr: "नागवेल / पान (Betel)", hi: "पान (Betel)" },
  "bitter gourd": { en: "Bitter Gourd", mr: "कारले (Bitter Gourd)", hi: "करेला (Bitter Gourd)" },
  "black gram": { en: "Black Gram", mr: "उडीद (Black Gram)", hi: "उड़द (Black Gram)" },
  blueberry: { en: "Blueberry", mr: "ब्लूबेरी (Blueberry)", hi: "ब्लूबेरी (Blueberry)" },
  "bottle gourd": { en: "Bottle Gourd", mr: "दुधी भोपळा (Bottle Gourd)", hi: "लौकी (Bottle Gourd)" },
  "brinjal eggplant": { en: "Brinjal / Eggplant", mr: "वांगी (Brinjal)", hi: "बैंगन (Brinjal)" },
  cabbage: { en: "Cabbage", mr: "कोबी (Cabbage)", hi: "पत्तागोभी (Cabbage)" },
  cashew: { en: "Cashew", mr: "काजू (Cashew)", hi: "काजू (Cashew)" },
  cauliflower: { en: "Cauliflower", mr: "फ्लॉवर (Cauliflower)", hi: "फूलगोभी (Cauliflower)" },
  cherry: { en: "Cherry", mr: "चेरी (Cherry)", hi: "चेरी (Cherry)" },
  chilli: { en: "Chilli", mr: "मिरची (Chilli)", hi: "मिर्च (Chilli)" },
  "citrus orange": { en: "Citrus / Orange", mr: "संत्रा (Citrus)", hi: "संतरा (Citrus)" },
  coconut: { en: "Coconut", mr: "नारळ (Coconut)", hi: "नारियल (Coconut)" },
  coffee: { en: "Coffee", mr: "कॉफी (Coffee)", hi: "कॉफी (Coffee)" },
  "corn maize": { en: "Corn / Maize", mr: "मका (Corn / Maize)", hi: "मक्का (Corn / Maize)" },
  cotton: { en: "Cotton", mr: "कापूस (Cotton)", hi: "कपास (Cotton)" },
  cowpea: { en: "Cowpea", mr: "चवळी (Cowpea)", hi: "लोबिया (Cowpea)" },
  cucumber: { en: "Cucumber", mr: "काकडी (Cucumber)", hi: "खीरा (Cucumber)" },
  "custard apple": { en: "Custard Apple", mr: "सीताफळ (Custard Apple)", hi: "शरीफा (Custard Apple)" },
  "finger millet ragi": { en: "Finger Millet / Ragi", mr: "नाचणी (Ragi)", hi: "रागी (Ragi)" },
  garlic: { en: "Garlic", mr: "लसूण (Garlic)", hi: "लहसुन (Garlic)" },
  ginger: { en: "Ginger", mr: "आले (Ginger)", hi: "अदरक (Ginger)" },
  grape: { en: "Grape", mr: "द्राक्षे (Grape)", hi: "अंगूर (Grape)" },
  groundnut: { en: "Groundnut", mr: "भुईमूग (Groundnut)", hi: "मूंगफली (Groundnut)" },
  guava: { en: "Guava", mr: "पेरू (Guava)", hi: "अमरूद (Guava)" },
  jamun: { en: "Jamun", mr: "जांभूळ (Jamun)", hi: "जामुन (Jamun)" },
  jute: { en: "Jute", mr: "ताग (Jute)", hi: "जूट (Jute)" },
  lemon: { en: "Lemon", mr: "लिंबू (Lemon)", hi: "नींबू (Lemon)" },
  lentil: { en: "Lentil", mr: "मसूर (Lentil)", hi: "मसूर (Lentil)" },
  "malabar spinach": { en: "Malabar Spinach", mr: "मायाळू (Malabar Spinach)", hi: "पोई साग (Malabar Spinach)" },
  mango: { en: "Mango", mr: "आंबा (Mango)", hi: "आम (Mango)" },
  moringa: { en: "Moringa", mr: "शेवगा (Moringa)", hi: "सहजन (Moringa)" },
  okra: { en: "Okra", mr: "भेंडी (Okra)", hi: "भिंडी (Okra)" },
  onion: { en: "Onion", mr: "कांदा (Onion)", hi: "प्याज (Onion)" },
  papaya: { en: "Papaya", mr: "पपई (Papaya)", hi: "पपीता (Papaya)" },
  peach: { en: "Peach", mr: "पीच (Peach)", hi: "आड़ू (Peach)" },
  pomegranate: { en: "Pomegranate", mr: "डाळिंब (Pomegranate)", hi: "अनार (Pomegranate)" },
  potato: { en: "Potato", mr: "बटाटा (Potato)", hi: "आलू (Potato)" },
  pumpkin: { en: "Pumpkin", mr: "भोपळा (Pumpkin)", hi: "कद्दू (Pumpkin)" },
  radish: { en: "Radish", mr: "मुळा (Radish)", hi: "मूली (Radish)" },
  raspberry: { en: "Raspberry", mr: "रास्पबेरी (Raspberry)", hi: "रसभरी (Raspberry)" },
  rice: { en: "Rice", mr: "भात / तांदूळ (Rice)", hi: "धान / चावल (Rice)" },
  soybean: { en: "Soybean", mr: "सोयाबीन (Soybean)", hi: "सोयाबीन (Soybean)" },
  spinach: { en: "Spinach", mr: "पालक (Spinach)", hi: "पालक (Spinach)" },
  squash: { en: "Squash", mr: "स्क्वॅश (Squash)", hi: "स्क्वैश (Squash)" },
  strawberry: { en: "Strawberry", mr: "स्ट्रॉबेरी (Strawberry)", hi: "स्ट्रॉबेरी (Strawberry)" },
  sugarcane: { en: "Sugarcane", mr: "ऊस (Sugarcane)", hi: "गन्ना (Sugarcane)" },
  sunflower: { en: "Sunflower", mr: "सूर्यफूल (Sunflower)", hi: "सूरजमुखी (Sunflower)" },
  tea: { en: "Tea", mr: "चहा (Tea)", hi: "चाय (Tea)" },
  tobacco: { en: "Tobacco", mr: "तंबाखू (Tobacco)", hi: "तंबाकू (Tobacco)" },
  tomato: { en: "Tomato", mr: "टोमॅटो (Tomato)", hi: "टमाटर (Tomato)" },
  turmeric: { en: "Turmeric", mr: "हळद (Turmeric)", hi: "हल्दी (Turmeric)" },
  watermelon: { en: "Watermelon", mr: "कलिंगड (Watermelon)", hi: "तरबूज (Watermelon)" },
  wheat: { en: "Wheat", mr: "गहू (Wheat)", hi: "गेहूं (Wheat)" },
};

export function translateCropName(raw: string | undefined, lang: LanguageCode): string {
  if (!raw) return "-";
  const key = raw.trim().toLowerCase().replace(/_/g, " ");
  return CROP_TRANSLATIONS[key]?.[lang] || raw;
}

export function translateSeverityLabel(raw: string | undefined, lang: LanguageCode): string {
  if (!raw) {
    if (lang === "mr") return "निरोगी / अत्यंत कमी";
    if (lang === "hi") return "स्वस्थ / बहुत कम";
    return "Healthy / Very Low";
  }
  const key = raw.trim().toLowerCase();
  if (lang === "mr") {
    if (key.includes("healthy") || key.includes("very low")) return "निरोगी / अत्यंत कमी";
    if (key.includes("mild")) return "सौम्य (प्राथमिक अवस्था)";
    if (key.includes("moderate")) return "मध्यम";
    if (key.includes("severe")) return "तीव्र (गंभीर अवस्था)";
  } else if (lang === "hi") {
    if (key.includes("healthy") || key.includes("very low")) return "स्वस्थ / बहुत कम";
    if (key.includes("mild")) return "हल्का (प्रारंभिक)";
    if (key.includes("moderate")) return "मध्यम";
    if (key.includes("severe")) return "गंभीर";
  }
  return raw;
}

export function translateRiskLabel(raw: string | undefined, lang: LanguageCode): string {
  if (!raw) {
    if (lang === "mr") return "उपलब्ध नाही";
    if (lang === "hi") return "उपलब्ध नहीं";
    return "Not Available";
  }
  const key = raw.trim().toLowerCase();
  if (lang === "mr") {
    if (key === "high") return "उच्च धोका";
    if (key === "moderate") return "मध्यम धोका";
    if (key === "low") return "कमी धोका";
  } else if (lang === "hi") {
    if (key === "high") return "उच्च जोखिम";
    if (key === "moderate") return "मध्यम जोखिम";
    if (key === "low") return "कम जोखिम";
  }
  return raw;
}

export const TRANSLATIONS = {
  en: {
    nav: {
      home: "Home",
      features: "Features",
      howItWorks: "How It Works",
      technologies: "Technologies",
      team: "Team",
      launchApp: "Launch App",
      launchScannerMobile: "Launch Plant Scanner",
    },
    hero: {
      pill: "Next-Gen Agricultural Intelligence Engine",
      title1: "Detect Earlier.",
      titleHighlight: "Grow Smarter.",
      title2: "Protect Every Leaf.",
      subtitle:
        "Upload any crop leaf photograph. AgriVision AI classifies 387 crop and disease categories across 59 crops, estimates leaf damage severity, and correlates live weather risk in seconds.",
      launchBtn: "Launch Live Plant Scanner",
      exploreBtn: "Explore 387 Disease Classes",
      cropsBadge: "59 Crops • 387 Crop & Disease Classes",
      developedBy: "Developed by Shrutee Bhosale, Priya Tathe, Khushi Chaudhari & Vaishnavi Divte",
    },
    logoCloud: {
      titleMain: "भाषा व पिके • Multilingual Indian Crop Diagnostics",
      titleSub: "across 59 crops & 387 classes",
      viewAll: "View All 59 Supported Crops",
      hideAll: "Hide 59 Crops Directory",
    },
    features: {
      badge: "Advanced Agronomy Features",
      heading: "Designed for Precision Agriculture",
      subheading:
        "Plant Disease Detection Using AI bridges state-of-the-art computer vision with field-ready agronomy decision support.",
      footerTag: "Production Pipeline",
    },
    howItWorks: {
      badge: "Photo Processing Pipeline",
      heading: "What Happens After You Upload a Leaf Photo",
      subheading:
        "Follow the exact five steps your uploaded photo goes through — from camera capture to your downloadable diagnosis PDF.",
      steps: [
        {
          title: "Upload Leaf Photo",
          description:
            "You pick a leaf image or snap a photo with your camera. The image (and optional GPS location) is sent to the backend.",
        },
        {
          title: "Quality & Leaf Check",
          description:
            "First, the image clarity and size are checked. Next, CLIP AI confirms it is a real plant leaf and rejects non-plant photos.",
        },
        {
          title: "AI Disease Scan",
          description:
            "DINOv2 AI inspects the leaf across 59 crops and 387 classes to identify the disease and confidence.",
        },
        {
          title: "Severity & Weather Risk",
          description:
            "OpenCV measures how much leaf area is damaged, while live temperature and humidity check if the disease may spread.",
        },
        {
          title: "Treatment & PDF Report",
          description:
            "When confident, organic and chemical care steps are matched from our database and saved into a downloadable PDF report.",
        },
      ],
    },
    tech: {
      badge: "Core Architecture & Technology Stack",
      title: "Built with Industry-Leading AI Technologies",
      description:
        "Engineered with DINOv2 ViT-B/14 (59 crops / 387 classes), CLIP zero-shot plant validation, HSV severity estimation, and live meteorological risk correlation.",
    },
    team: {
      badge: "Project Contributors",
      heading: "Project Team Members",
      subheading: "Plant Disease Detection Using AI — Developed and presented by:",
      role: "Project Developer",
      memberPrefix: "MEMBER",
    },
    footer: {
      tagline: "for supporting smart farming",
    },
    scanner: {
      backToHome: "Back to Home",
      engineBadge: "AgriVision AI Engine (387 Classes)",
      title: "Analyze Your Plant",
      subtitle:
        "Upload a clear photograph of a crop leaf or open your camera to receive AgriVision AI diagnosis across 59 crops, damage severity, weather risk, and agronomic advisory.",
      capturePhoto: "Capture Photo",
      cancel: "Cancel",
      dropTitle: "Drop your plant leaf photo here",
      dropSub: "Supports high-res PNG, JPG, JPEG, WEBP up to 25MB",
      browseFiles: "Browse Files",
      uploadImage: "Upload Image",
      openCamera: "Open Camera",
      analyzeBtn: "Analyze Plant Health",
      analyzingDefault: "Analyzing Leaf...",
      stepValidating: "Validating plant leaf photo...",
      stepScanning: "Running DINOv2 India Engine (59 crops / 387 classes)...",
      stepReport: "Analyzing severity, weather risk & generating PDF report...",
      statusPrefix: "Prediction Status:",
      statusAccepted: "Accepted",
      statusUncertain: "Uncertain",
      uncertainTitle: "Uncertain Leaf Condition",
      predictedCrop: "Predicted Crop:",
      predictedDisease: "Predicted Disease:",
      tentative: "(Tentative)",
      ambiguous: "• Close crop alternatives detected",
      modelConfidence: "Model Confidence",
      confidenceSub: "Softmax score · not guaranteed accuracy",
      downloadPdf: "Download PDF Report",
      uploadedLeafImage: "Uploaded Leaf Image",
      previewTag: "Preview",
      top5Title: "Top 5 Alternative Predictions",
      classesTag: "387 Classes",
      diseaseSeverity: "Disease Severity",
      affectedLeafArea: "Affected Leaf Area:",
      unavailable: "Unavailable",
      severityNote: "HSV color-threshold image estimate (separate from model confidence)",
      weatherSpreadRisk: "Weather Spread Risk",
      weatherUnavailablePrefix: "Live weather unavailable",
      weatherLocationHint:
        "Allow browser location access to correlate live local temperature and humidity with disease spread risk.",
      treatmentAdvisory: "Treatment Advisory",
      symptomsHeading: "Symptoms & Pathology",
      symptomsFallback: "Inspect leaves for characteristic lesions and discoloration.",
      causalAgent: "Causal Agent:",
      managementHeading: "Management & Fungicide",
      managementFallback:
        "Consult local agricultural extension guidelines before chemical application.",
      recommendedAgent: "Recommended Agent:",
      organicHeading: "Organic / Biological Solutions",
      organicFallback: "Use field sanitation and approved biological controls.",
      preventativeHeading: "Preventative Crop Care",
      preventativeFallback:
        "Maintain plant spacing, avoid overhead irrigation, and practice crop rotation.",
      fertilizer: "Fertilizer:",
      watering: "Watering:",
      withheldTitle: "Treatment Advisory Withheld:",
      withheldBody:
        "Because the prediction status is Uncertain, specific treatment recommendations are not shown. Please upload a clearer close-up photo or consult an agricultural expert.",
      scanAnother: "Scan Another Leaf",
    },
  },
  mr: {
    nav: {
      home: "मुख्यपृष्ठ",
      features: "वैशिष्ट्ये",
      howItWorks: "प्रक्रिया",
      technologies: "तंत्रज्ञान",
      team: "टीम",
      launchApp: "अ‍ॅप उघडा",
      launchScannerMobile: "पीक स्कॅनर उघडा",
    },
    hero: {
      pill: "आधुनिक कृषी बुद्धिमत्ता प्रणाली (AI Engine)",
      title1: "रोग लवकर ओळखा.",
      titleHighlight: "स्मार्ट शेती करा.",
      title2: "प्रत्येक पिकाचे रक्षण करा.",
      subtitle:
        "कोणत्याही पिकाच्या पानाचा फोटो अपलोड करा. AgriVision AI ५९ पिके व ३८७ रोग वर्गांमधून काही सेकंदांत निदान, रोग तीव्रता, हवामान धोका आणि PDF अहवाल देते.",
      launchBtn: "पीक रोग स्कॅनर सुरू करा",
      exploreBtn: "३८७ रोग वर्ग पहा",
      cropsBadge: "५९ पिके • ३८७ पीक व रोग वर्ग",
      developedBy: "निर्मिती: श्रुती भोसले, प्रिया ताठे, खुशी चौधरी आणि वैष्णवी दिवटे",
    },
    logoCloud: {
      titleMain: "भाषा व पिके • बहुभाषिक भारतीय पीक निदान",
      titleSub: "५९ पिके आणि ३८७ रोग वर्गांसाठी",
      viewAll: "सर्व ५९ पिके पहा",
      hideAll: "५९ पिकांची यादी बंद करा",
    },
    features: {
      badge: "प्रगत कृषी वैशिष्ट्ये",
      heading: "अचूक शेतीसाठी खास डिझाइन",
      subheading:
        "शेतकऱ्यांच्या मदतीसाठी आधुनिक AI दृष्टी आणि त्वरित पीक आरोग्य सल्ला एकाच ठिकाणी.",
      footerTag: "सक्रिय प्रणाली",
    },
    howItWorks: {
      badge: "फोटो तपासणी प्रक्रिया",
      heading: "पानाचा फोटो टाकल्यानंतर पुढे काय होते?",
      subheading:
        "फोटो अपलोड केल्यापासून मराठी PDF अहवाल मिळेपर्यंतचे नेमके ५ सोपे टप्पे पहा.",
      steps: [
        {
          title: "पानाचा फोटो अपलोड करा",
          description:
            "तुम्ही पानाचा फोटो निवडता किंवा कॅमेऱ्याने काढता. फोटो आणि (असल्यास) GPS लोकेशन सर्व्हरकडे पाठवले जाते.",
        },
        {
          title: "फोटो गुणवत्ता व पान तपासणी",
          description:
            "आधी फोटो स्पष्ट व योग्य आकाराचा आहे का ते तपासले जाते. नंतर CLIP AI खात्री करते की फोटो झाडाच्या पानाचाच आहे.",
        },
        {
          title: "AI रोग निदान तपासणी",
          description:
            "DINOv2 AI मॉडेल ५९ पिके व ३८७ वर्गांमधून पिकाचा रोग आणि त्याची टक्केवारी (Confidence) अचूक ओळखते.",
        },
        {
          title: "तीव्रता व हवामान धोका",
          description:
            "OpenCV पानाचा किती % भाग खराब झाला आहे ते मोजते, तर तापमान व आर्द्रतेनुसार रोग वाढण्याचा धोका तपासला जातो.",
        },
        {
          title: "उपाय व मराठी PDF अहवाल",
          description:
            "खात्रीशीर निदान झाल्यावर सेंद्रिय व रासायनिक उपाय शोधून डाउनलोड करण्याजोगा मराठी PDF अहवाल तयार होतो.",
        },
      ],
    },
    tech: {
      badge: "मुख्य तंत्रज्ञान व प्रणाली",
      title: "अत्याधुनिक AI तंत्रज्ञानावर आधारित",
      description:
        "DINOv2 ViT-B/14 (५९ पिके / ३८७ वर्ग), CLIP पान तपासणी, HSV तीव्रता मोजमाप आणि हवामान धोका विश्लेषण यांनी सुसज्ज.",
    },
    team: {
      badge: "प्रकल्प निर्माते",
      heading: "प्रकल्प टीम सदस्य",
      subheading: "Plant Disease Detection Using AI — प्रकल्प निर्माण व सादरीकरण:",
      role: "प्रकल्प विकसक",
      memberPrefix: "सदस्य",
    },
    footer: {
      tagline: "स्मार्ट शेती आणि शेतकऱ्यांच्या मदतीसाठी",
    },
    scanner: {
      backToHome: "मुख्यपृष्ठावर जा",
      engineBadge: "AgriVision AI प्रणाली (३८७ वर्ग)",
      title: "पिकाची तपासणी करा",
      subtitle:
        "पानाचा स्पष्ट फोटो अपलोड करा किंवा कॅमेरा उघडून ५९ पिकांमधील निदान, तीव्रता, हवामान धोका आणि मराठी PDF अहवाल मिळवा.",
      capturePhoto: "फोटो काढा",
      cancel: "रद्द करा",
      dropTitle: "पानाचा फोटो येथे टाका",
      dropSub: "PNG, JPG, JPEG, WEBP (25MB पर्यंत) चालतात",
      browseFiles: "फाईल निवडा",
      uploadImage: "फोटो अपलोड करा",
      openCamera: "कॅमेरा उघडा",
      analyzeBtn: "रोग तपासा (Analyze)",
      analyzingDefault: "पानाची तपासणी सुरू आहे...",
      stepValidating: "पानाचा फोटो तपासला जात आहे...",
      stepScanning: "DINOv2 मॉडेलने (५९ पिके / ३८७ वर्ग) तपासणी सुरू आहे...",
      stepReport: "तीव्रता, हवामान धोका व मराठी PDF अहवाल तयार होत आहे...",
      statusPrefix: "निदान स्थिती:",
      statusAccepted: "खात्रीशीर (Accepted)",
      statusUncertain: "अनिश्चित (Uncertain)",
      uncertainTitle: "अनिश्चित पान स्थिती",
      predictedCrop: "ओळखलेले पीक:",
      predictedDisease: "ओळखलेला रोग:",
      tentative: "(प्राथमिक अंदाज)",
      ambiguous: "• मिळतेजुळते इतर पीक पर्याय आढळले",
      modelConfidence: "मॉडेल विश्वासार्हता",
      confidenceSub: "सॉफ्टमॅक्स टक्केवारी · अंतिम खात्री नव्हे",
      downloadPdf: "मराठी PDF अहवाल डाउनलोड करा",
      uploadedLeafImage: "अपलोड केलेला पानाचा फोटो",
      previewTag: "प्रीव्ह्यू",
      top5Title: "शीर्ष ५ संभाव्य अंदाज",
      classesTag: "३८७ वर्ग",
      diseaseSeverity: "रोगाची तीव्रता",
      affectedLeafArea: "खराब झालेला पानाचा भाग:",
      unavailable: "उपलब्ध नाही",
      severityNote: "HSV रंग तपासणी अंदाज (मॉडेल टक्केवारीपेक्षा स्वतंत्र)",
      weatherSpreadRisk: "हवामानानुसार प्रसाराचा धोका",
      weatherUnavailablePrefix: "स्थानिक हवामान माहिती उपलब्ध नाही",
      weatherLocationHint:
        "तापमान व आर्द्रतेनुसार रोग वाढण्याचा धोका पाहण्यासाठी ब्राउझरमध्ये लोकेशनची परवानगी द्या.",
      treatmentAdvisory: "उपचार व काळजी सल्ला",
      symptomsHeading: "लक्षणे (Symptoms)",
      symptomsFallback: "पानांवरील डाग व रंगबदलाचे काळजीपूर्वक निरीक्षण करा.",
      causalAgent: "मुख्य कारण:",
      managementHeading: "उपाय व फवारणी (Management)",
      managementFallback: "रासायनिक फवारणीपूर्वी जवळच्या कृषी सेवा केंद्राचा सल्ला घ्या.",
      recommendedAgent: "शिफारस केलेले औषध:",
      organicHeading: "सेंद्रिय / जैविक उपाय",
      organicFallback: "शेताची स्वच्छता ठेवा आणि सेंद्रिय नियंत्रण वापरा.",
      preventativeHeading: "प्रतिबंधात्मक काळजी",
      preventativeFallback: "रोपांमधील योग्य अंतर ठेवा आणि वरून पाणी देणे टाळा.",
      fertilizer: "खत व्यवस्थापन:",
      watering: "पाणी व्यवस्थापन:",
      withheldTitle: "उपचार सल्ला थांबवला आहे:",
      withheldBody:
        "निदान अनिश्चित (Uncertain) असल्यामुळे थेट औषधोपचार दाखवलेले नाहीत. कृपया स्वच्छ प्रकाशात जवळून फोटो घ्या किंवा कृषी तज्ज्ञांचा सल्ला घ्या.",
      scanAnother: "दुसरे पान तपासा",
    },
  },
  hi: {
    nav: {
      home: "होम",
      features: "विशेषताएं",
      howItWorks: "कैसे काम करता है",
      technologies: "तकनीक",
      team: "टीम",
      launchApp: "ऐप खोलें",
      launchScannerMobile: "फसल स्कैनर खोलें",
    },
    hero: {
      pill: "आधुनिक कृषि बुद्धिमत्ता प्रणाली (AI Engine)",
      title1: "रोग जल्दी पहचानें.",
      titleHighlight: "स्मार्ट खेती करें.",
      title2: "हर फसल की सुरक्षा करें.",
      subtitle:
        "किसी भी फसल की पत्ती की फोटो अपलोड करें। AgriVision AI 59 फसलों और 387 रोग श्रेणियों में कुछ ही सेकंड में निदान, गंभीरता, मौसम जोखिम और PDF रिपोर्ट देता है।",
      launchBtn: "लाइव प्लांट स्कैनर शुरू करें",
      exploreBtn: "387 रोग श्रेणियां देखें",
      cropsBadge: "59 फसलें • 387 फसल व रोग श्रेणियां",
      developedBy: "निर्माता: श्रुती भोसले, प्रिया ताठे, खुशी चौधरी और वैष्णवी दिवटे",
    },
    logoCloud: {
      titleMain: "भाषा व फसलें • बहुभाषी भारतीय फसल निदान",
      titleSub: "59 फसलों और 387 श्रेणियों में",
      viewAll: "सभी 59 फसलें देखें",
      hideAll: "59 फसलों की सूची छिपाएं",
    },
    features: {
      badge: "उन्नत कृषि विशेषताएं",
      heading: "सटीक खेती के लिए बनाया गया",
      subheading:
        "किसानों की मदद के लिए आधुनिक कंप्यूटर विज़न और तुरंत कृषि परामर्श एक साथ।",
      footerTag: "प्रोडक्शन पाइपलाइन",
    },
    howItWorks: {
      badge: "फोटो प्रोसेसिंग प्रक्रिया",
      heading: "पत्ती की फोटो अपलोड करने के बाद क्या होता है?",
      subheading:
        "फोटो अपलोड से लेकर डाउनलोड करने योग्य हिंदी PDF रिपोर्ट बनने तक के 5 आसान चरण देखें।",
      steps: [
        {
          title: "पत्ती की फोटो अपलोड करें",
          description:
            "आप पत्ती की फोटो चुनते हैं या कैमरे से खींचते हैं। फोटो और (यदि हो) GPS लोकेशन बैकएंड पर भेजी जाती है।",
        },
        {
          title: "गुणवत्ता और पत्ती की जांच",
          description:
            "पहले फोटो का आकार और स्पष्टता जांची जाती है। फिर CLIP AI पुष्टि करता है कि यह असली पौधे की पत्ती है।",
        },
        {
          title: "AI रोग पहचान स्कैन",
          description:
            "DINOv2 AI मॉडल 59 फसलों और 387 वर्गों में से फसल, रोग का नाम और विश्वास स्कोर पहचानता है।",
        },
        {
          title: "गंभीरता और मौसम जोखिम",
          description:
            "OpenCV पत्ती के खराब हिस्से का प्रतिशत मापता है, जबकि तापमान और नमी से रोग फैलने का जोखिम आंका जाता है।",
        },
        {
          title: "उपचार और हिंदी PDF रिपोर्ट",
          description:
            "विश्वसनीय निदान होने पर जैविक व रासायनिक उपचार मिलाकर डाउनलोड करने योग्य हिंदी PDF रिपोर्ट बनती है।",
        },
      ],
    },
    tech: {
      badge: "मुख्य तकनीक और आर्किटेक्चर",
      title: "अग्रणी AI तकनीकों से निर्मित",
      description:
        "DINOv2 ViT-B/14 (59 फसलें / 387 वर्ग), CLIP पत्ती सत्यापन, HSV गंभीरता अनुमान और लाइव मौसम जोखिम विश्लेषण से सुसज्जित।",
    },
    team: {
      badge: "प्रोजेक्ट योगदानकर्ता",
      heading: "प्रोजेक्ट टीम सदस्य",
      subheading: "Plant Disease Detection Using AI — विकास एवं प्रस्तुति:",
      role: "प्रोजेक्ट डेवलपर",
      memberPrefix: "सदस्य",
    },
    footer: {
      tagline: "स्मार्ट खेती के समर्थन के लिए",
    },
    scanner: {
      backToHome: "होम पर वापस जाएं",
      engineBadge: "AgriVision AI इंजन (387 वर्ग)",
      title: "अपनी फसल की जांच करें",
      subtitle:
        "पत्ती की साफ फोटो अपलोड करें या कैमरा खोलकर 59 फसलों में रोग निदान, गंभीरता, मौसम जोखिम और हिंदी PDF रिपोर्ट पाएं।",
      capturePhoto: "फोटो खींचें",
      cancel: "रद्द करें",
      dropTitle: "पत्ती की फोटो यहां डालें",
      dropSub: "PNG, JPG, JPEG, WEBP (25MB तक) समर्थित हैं",
      browseFiles: "फ़ाइल चुनें",
      uploadImage: "फोटो अपलोड करें",
      openCamera: "कैमरा खोलें",
      analyzeBtn: "फसल स्वास्थ्य जांचें",
      analyzingDefault: "पत्ती का विश्लेषण हो रहा है...",
      stepValidating: "पत्ती की फोटो सत्यापित हो रही है...",
      stepScanning: "DINOv2 मॉडल (59 फसलें / 387 वर्ग) द्वारा जांच जारी है...",
      stepReport: "गंभीरता, मौसम जोखिम और हिंदी PDF रिपोर्ट तैयार हो रही है...",
      statusPrefix: "निदान स्थिति:",
      statusAccepted: "विश्वसनीय (Accepted)",
      statusUncertain: "अनिश्चित (Uncertain)",
      uncertainTitle: "अनिश्चित पत्ती स्थिति",
      predictedCrop: "पहचानी गई फसल:",
      predictedDisease: "पहचाना गया रोग:",
      tentative: "(संभावित)",
      ambiguous: "• मिलते-जुलते अन्य फसल विकल्प मिले",
      modelConfidence: "मॉडल विश्वास स्कोर",
      confidenceSub: "सॉफ्टमैक्स संभावना · अंतिम गारंटी नहीं",
      downloadPdf: "हिंदी PDF रिपोर्ट डाउनलोड करें",
      uploadedLeafImage: "अपलोड की गई पत्ती की फोटो",
      previewTag: "प्रीव्यू",
      top5Title: "शीर्ष 5 संभावित परिणाम",
      classesTag: "387 वर्ग",
      diseaseSeverity: "रोग की गंभीरता",
      affectedLeafArea: "प्रभावित पत्ती क्षेत्र:",
      unavailable: "उपलब्ध नहीं",
      severityNote: "HSV रंग जांच अनुमान (मॉडल विश्वास स्कोर से अलग)",
      weatherSpreadRisk: "मौसम से फैलने का जोखिम",
      weatherUnavailablePrefix: "लाइव मौसम उपलब्ध नहीं",
      weatherLocationHint:
        "तापमान और नमी के आधार पर रोग फैलने का जोखिम देखने के लिए ब्राउज़र लोकेशन की अनुमति दें।",
      treatmentAdvisory: "उपचार एवं देखभाल सलाह",
      symptomsHeading: "लक्षण (Symptoms)",
      symptomsFallback: "पत्तियों पर धब्बों और रंग परिवर्तन की ध्यान से जांच करें।",
      causalAgent: "मुख्य कारण:",
      managementHeading: "उपचार एवं फफूंदनाशक",
      managementFallback: "रासायनिक छिड़काव से पहले स्थानीय कृषि विशेषज्ञ की सलाह लें।",
      recommendedAgent: "अनुशंसित दवा:",
      organicHeading: "जैविक / देसी उपाय",
      organicFallback: "खेत की सफाई रखें और अनुमोदित जैविक नियंत्रण अपनाएं।",
      preventativeHeading: "रोकथाम के उपाय",
      preventativeFallback: "पौधों के बीच उचित दूरी रखें और ऊपर से सिंचाई से बचें।",
      fertilizer: "उर्वरक:",
      watering: "सिंचाई:",
      withheldTitle: "उपचार सलाह रोकी गई:",
      withheldBody:
        "निदान अनिश्चित (Uncertain) होने के कारण विशेष उपचार नहीं दिखाए गए हैं। कृपया साफ रोशनी में नजदीकी फोटो अपलोड करें या कृषि विशेषज्ञ से सलाह लें।",
      scanAnother: "दूसरी पत्ती जांचें",
    },
  },
} as const;
