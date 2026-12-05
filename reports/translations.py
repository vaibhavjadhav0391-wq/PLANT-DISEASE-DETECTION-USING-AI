"""Localized text dictionaries for AgriVision AI PDF reports & backend messages."""

from __future__ import annotations

SUPPORTED_LANGUAGES = {"en", "mr", "hi"}


def normalize_lang(lang: str | None) -> str:
    code = (lang or "en").strip().lower()
    return code if code in SUPPORTED_LANGUAGES else "en"


CROP_NAMES: dict[str, dict[str, str]] = {
    "apple": {"en": "Apple", "mr": "सफरचंद (Apple)", "hi": "सेब (Apple)"},
    "ash gourd": {"en": "Ash Gourd", "mr": "कोहळा (Ash Gourd)", "hi": "पेठा / सफेद कद्दू (Ash Gourd)"},
    "banana": {"en": "Banana", "mr": "केळी (Banana)", "hi": "केला (Banana)"},
    "bean": {"en": "Bean", "mr": "घेवडा (Bean)", "hi": "सेम / फली (Bean)"},
    "bell pepper": {"en": "Bell Pepper", "mr": "ढोबळी मिरची (Bell Pepper)", "hi": "शिमला मिर्च (Bell Pepper)"},
    "betel": {"en": "Betel", "mr": "नागवेल / पान (Betel)", "hi": "पान (Betel)"},
    "bitter gourd": {"en": "Bitter Gourd", "mr": "कारले (Bitter Gourd)", "hi": "करेला (Bitter Gourd)"},
    "black gram": {"en": "Black Gram", "mr": "उडीद (Black Gram)", "hi": "उड़द (Black Gram)"},
    "blueberry": {"en": "Blueberry", "mr": "ब्लूबेरी (Blueberry)", "hi": "ब्लूबेरी (Blueberry)"},
    "bottle gourd": {"en": "Bottle Gourd", "mr": "दुधी भोपळा (Bottle Gourd)", "hi": "लौकी (Bottle Gourd)"},
    "brinjal eggplant": {"en": "Brinjal / Eggplant", "mr": "वांगी (Brinjal)", "hi": "बैंगन (Brinjal)"},
    "cabbage": {"en": "Cabbage", "mr": "कोबी (Cabbage)", "hi": "पत्तागोभी (Cabbage)"},
    "cashew": {"en": "Cashew", "mr": "काजू (Cashew)", "hi": "काजू (Cashew)"},
    "cauliflower": {"en": "Cauliflower", "mr": "फ्लॉवर (Cauliflower)", "hi": "फूलगोभी (Cauliflower)"},
    "cherry": {"en": "Cherry", "mr": "चेरी (Cherry)", "hi": "चेरी (Cherry)"},
    "chilli": {"en": "Chilli", "mr": "मिरची (Chilli)", "hi": "मिर्च (Chilli)"},
    "citrus orange": {"en": "Citrus / Orange", "mr": "संत्रा / लिंबूवर्गीय (Citrus)", "hi": "संतरा / नींबूवर्गीय (Citrus)"},
    "coconut": {"en": "Coconut", "mr": "नारळ (Coconut)", "hi": "नारियल (Coconut)"},
    "coffee": {"en": "Coffee", "mr": "कॉफी (Coffee)", "hi": "कॉफी (Coffee)"},
    "corn maize": {"en": "Corn / Maize", "mr": "मका (Corn / Maize)", "hi": "मक्का (Corn / Maize)"},
    "cotton": {"en": "Cotton", "mr": "कापूस (Cotton)", "hi": "कपास (Cotton)"},
    "cowpea": {"en": "Cowpea", "mr": "चवळी (Cowpea)", "hi": "लोबिया (Cowpea)"},
    "cucumber": {"en": "Cucumber", "mr": "काकडी (Cucumber)", "hi": "खीरा (Cucumber)"},
    "custard apple": {"en": "Custard Apple", "mr": "सीताफळ (Custard Apple)", "hi": "शरीफा / सीताफल (Custard Apple)"},
    "finger millet ragi": {"en": "Finger Millet / Ragi", "mr": "नाचणी (Ragi)", "hi": "रागी / मंडुआ (Ragi)"},
    "garlic": {"en": "Garlic", "mr": "लसूण (Garlic)", "hi": "लहसुन (Garlic)"},
    "ginger": {"en": "Ginger", "mr": "आले (Ginger)", "hi": "अदरक (Ginger)"},
    "grape": {"en": "Grape", "mr": "द्राक्षे (Grape)", "hi": "अंगूर (Grape)"},
    "groundnut": {"en": "Groundnut", "mr": "भुईमूग (Groundnut)", "hi": "मूंगफली (Groundnut)"},
    "guava": {"en": "Guava", "mr": "पेरू (Guava)", "hi": "अमरूद (Guava)"},
    "jamun": {"en": "Jamun", "mr": "जांभूळ (Jamun)", "hi": "जामुन (Jamun)"},
    "jute": {"en": "Jute", "mr": "ताग (Jute)", "hi": "जूट (Jute)"},
    "lemon": {"en": "Lemon", "mr": "लिंबू (Lemon)", "hi": "नींबू (Lemon)"},
    "lentil": {"en": "Lentil", "mr": "मसूर (Lentil)", "hi": "मसूर (Lentil)"},
    "malabar spinach": {"en": "Malabar Spinach", "mr": "मायाळू (Malabar Spinach)", "hi": "पोई साग (Malabar Spinach)"},
    "mango": {"en": "Mango", "mr": "आंबा (Mango)", "hi": "आम (Mango)"},
    "moringa": {"en": "Moringa", "mr": "शेवगा (Moringa)", "hi": "सहजन (Moringa)"},
    "okra": {"en": "Okra", "mr": "भेंडी (Okra)", "hi": "भिंडी (Okra)"},
    "onion": {"en": "Onion", "mr": "कांदा (Onion)", "hi": "प्याज (Onion)"},
    "papaya": {"en": "Papaya", "mr": "पपई (Papaya)", "hi": "पपीता (Papaya)"},
    "peach": {"en": "Peach", "mr": "पीच (Peach)", "hi": "आड़ू (Peach)"},
    "pomegranate": {"en": "Pomegranate", "mr": "डाळिंब (Pomegranate)", "hi": "अनार (Pomegranate)"},
    "potato": {"en": "Potato", "mr": "बटाटा (Potato)", "hi": "आलू (Potato)"},
    "pumpkin": {"en": "Pumpkin", "mr": "भोपळा (Pumpkin)", "hi": "कद्दू (Pumpkin)"},
    "radish": {"en": "Radish", "mr": "मुळा (Radish)", "hi": "मूली (Radish)"},
    "raspberry": {"en": "Raspberry", "mr": "रास्पबेरी (Raspberry)", "hi": "रसभरी (Raspberry)"},
    "rice": {"en": "Rice", "mr": "भात / तांदूळ (Rice)", "hi": "धान / चावल (Rice)"},
    "soybean": {"en": "Soybean", "mr": "सोयाबीन (Soybean)", "hi": "सोयाबीन (Soybean)"},
    "spinach": {"en": "Spinach", "mr": "पालक (Spinach)", "hi": "पालक (Spinach)"},
    "squash": {"en": "Squash", "mr": "स्क्वॅश (Squash)", "hi": "स्क्वैश (Squash)"},
    "strawberry": {"en": "Strawberry", "mr": "स्ट्रॉबेरी (Strawberry)", "hi": "स्ट्रॉबेरी (Strawberry)"},
    "sugarcane": {"en": "Sugarcane", "mr": "ऊस (Sugarcane)", "hi": "गन्ना (Sugarcane)"},
    "sunflower": {"en": "Sunflower", "mr": "सूर्यफूल (Sunflower)", "hi": "सूरजमुखी (Sunflower)"},
    "tea": {"en": "Tea", "mr": "चहा (Tea)", "hi": "चाय (Tea)"},
    "tobacco": {"en": "Tobacco", "mr": "तंबाखू (Tobacco)", "hi": "तंबाकू (Tobacco)"},
    "tomato": {"en": "Tomato", "mr": "टोमॅटो (Tomato)", "hi": "टमाटर (Tomato)"},
    "turmeric": {"en": "Turmeric", "mr": "हळद (Turmeric)", "hi": "हल्दी (Turmeric)"},
    "watermelon": {"en": "Watermelon", "mr": "कलिंगड (Watermelon)", "hi": "तरबूज (Watermelon)"},
    "wheat": {"en": "Wheat", "mr": "गहू (Wheat)", "hi": "गेहूं (Wheat)"},
}


SEVERITY_LABELS: dict[str, dict[str, str]] = {
    "healthy / very low": {
        "en": "Healthy / Very Low",
        "mr": "निरोगी / अत्यंत कमी",
        "hi": "स्वस्थ / बहुत कम",
    },
    "mild": {"en": "Mild", "mr": "सौम्य (प्राथमिक अवस्था)", "hi": "हल्का (प्रारंभिक)"},
    "moderate": {"en": "Moderate", "mr": "मध्यम", "hi": "मध्यम"},
    "severe": {"en": "Severe", "mr": "तीव्र (गंभीर अवस्था)", "hi": "गंभीर"},
}


RISK_LEVELS: dict[str, dict[str, str]] = {
    "high": {"en": "High", "mr": "उच्च धोका", "hi": "उच्च जोखिम"},
    "moderate": {"en": "Moderate", "mr": "मध्यम धोका", "hi": "मध्यम जोखिम"},
    "low": {"en": "Low", "mr": "कमी धोका", "hi": "कम जोखिम"},
}


PDF_STRINGS: dict[str, dict[str, str]] = {
    "en": {
        "report_title": "AgriVision AI Plant Disease Diagnosis Report",
        "generated_prefix": "Generated",
        "model_label": "Model: DINOv2 ViT-B/14 (59 Crops / 387 Classes)",
        "uploaded_leaf_image": "Uploaded Leaf Image",
        "diagnosis_summary": "Diagnosis Summary (DINOv2 ViT-B/14)",
        "field_col": "Field",
        "result_col": "Result",
        "prediction_status": "Prediction Status",
        "status_accepted": "ACCEPTED",
        "status_uncertain": "UNCERTAIN",
        "predicted_crop": "Predicted Crop",
        "predicted_disease": "Predicted Disease",
        "uncertain_suffix": "(Uncertain — manual verification recommended)",
        "model_confidence": "Model Confidence",
        "confidence_note": "softmax probability, not guaranteed accuracy",
        "reliability_note": "Reliability Note",
        "top_5_heading": "Top 5 Alternative Predictions",
        "rank_col": "Rank",
        "condition_col": "Crop & Condition",
        "confidence_col": "Confidence",
        "severity_heading": "Damage Severity Estimate (HSV Image Processing)",
        "severity_body": "{label} — approx. {pct}% of detected leaf area shows discoloration (estimated via HSV color thresholding, independent of AI model confidence).",
        "weather_heading": "Weather Spread Risk",
        "weather_observed": "Observed weather: {temp}°C, {humidity}% humidity ({desc}). ",
        "weather_risk_line": "Risk level: {level}. {note}",
        "advisory_heading": "Treatment Advisory",
        "symptoms_label": "Symptoms",
        "cause_label": "Causal Agent",
        "treatment_label": "Recommended Management",
        "pesticide_label": "Recommended Pesticide",
        "organic_label": "Organic / Biological Care",
        "prevention_label": "Prevention",
        "fertilizer_label": "Fertilizer",
        "watering_label": "Watering",
        "withheld_msg": (
            "Treatment guidance is withheld because the AI prediction status is UNCERTAIN. "
            "Capture a clearer close-up photo in good daylight or consult an agronomist before applying treatments."
        ),
        "kb_fallback_note": (
            "Detected {display_name} in the 59-crop Indian taxonomy. "
            "Detailed local treatment guidance is not yet listed in the offline database; consult a local agricultural officer before spraying."
        ),
        "disclaimer": (
            "AI LIMITATIONS & DISCLAIMER: Predictions are generated by AgriVision AI (DINOv2 ViT-B/14) "
            "and HSV color-threshold severity estimation as decision support only. Confidence scores are softmax "
            "probabilities, not guaranteed diagnostic accuracy. Consult an agricultural expert before chemical treatment."
        ),
    },
    "mr": {
        "report_title": "AgriVision AI — पीक रोग निदान अहवाल (PDF)",
        "generated_prefix": "अहवाल वेळ",
        "model_label": "मॉडेल: DINOv2 ViT-B/14 (५९ पिके / ३८७ वर्ग)",
        "uploaded_leaf_image": "अपलोड केलेला पानाचा फोटो",
        "diagnosis_summary": "निदान सारांश (Diagnosis Summary)",
        "field_col": "तपशील",
        "result_col": "निकाल",
        "prediction_status": "निदान स्थिती (Status)",
        "status_accepted": "खात्रीशीर (ACCEPTED)",
        "status_uncertain": "अनिश्चित (UNCERTAIN)",
        "predicted_crop": "ओळखलेले पीक",
        "predicted_disease": "ओळखलेला रोग / स्थिती",
        "uncertain_suffix": "(अनिश्चित — कृषी तज्ज्ञांचा सल्ला घ्यावा)",
        "model_confidence": "मॉडेल विश्वासार्हता",
        "confidence_note": "सॉफ्टमॅक्स टक्केवारी (अंतिम खात्री नव्हे)",
        "reliability_note": "विश्वासार्हता सूचना",
        "top_5_heading": "शीर्ष ५ संभाव्य अंदाज (Top 5 Predictions)",
        "rank_col": "क्र.",
        "condition_col": "पीक व रोग स्थिती",
        "confidence_col": "शक्यता (%)",
        "severity_heading": "रोग तीव्रता अंदाज (HSV इमेज प्रक्रिया)",
        "severity_body": "{label} — पानाच्या सुमारे {pct}% भागावर रंगबदल / डाग दिसत आहेत (HSV इमेज तपासणीवर आधारित).",
        "weather_heading": "हवामानानुसार रोग प्रसाराचा धोका",
        "weather_observed": "स्थानिक हवामान: {temp}°C तापमान, {humidity}% आर्द्रता ({desc}). ",
        "weather_risk_line": "धोका पातळी: {level}. {note}",
        "advisory_heading": "उपचार व काळजी सल्ला (Treatment Advisory)",
        "symptoms_label": "लक्षणे (Symptoms)",
        "cause_label": "मुख्य कारण (Causal Agent)",
        "treatment_label": "शिफारस केलेले उपचार (Management)",
        "pesticide_label": "फवारणी / कीटकनाशक",
        "organic_label": "सेंद्रिय / जैविक उपाय",
        "prevention_label": "प्रतिबंधात्मक काळजी (Prevention)",
        "fertilizer_label": "खत व्यवस्थापन",
        "watering_label": "पाणी व्यवस्थापन",
        "withheld_msg": (
            "मॉडेलची खात्री अनिश्चित (UNCERTAIN) असल्यामुळे थेट रासायनिक उपचार सुचवलेले नाहीत. "
            "कृपया स्वच्छ दिवसाच्या प्रकाशात पानाचा जवळून फोटो घ्या किंवा कृषी तज्ज्ञांचा सल्ला घ्या."
        ),
        "kb_fallback_note": (
            "५९ भारतीय पिकांच्या यादीतून {display_name} ओळखले आहे. "
            "या वर्गासाठी सविस्तर स्थानिक उपाय ऑफलाईन डेटाबेसमध्ये अद्याप उपलब्ध नाहीत; फवारणीपूर्वी कृषी सेवा केंद्राचा सल्ला घ्या."
        ),
        "disclaimer": (
            "सूचना व अस्वीकरण: हा अहवाल AgriVision AI (DINOv2 ViT-B/14) व HSV इमेज विश्लेषणावर आधारित फक्त मदतीसाठी आहे. "
            "कोणत्याही रासायनिक फवारणीपूर्वी कृपया जवळच्या कृषी अधिकारी किंवा तज्ज्ञांचा सल्ला नक्की घ्यावा."
        ),
    },
    "hi": {
        "report_title": "AgriVision AI — फसल रोग निदान रिपोर्ट (PDF)",
        "generated_prefix": "रिपोर्ट समय",
        "model_label": "मॉडल: DINOv2 ViT-B/14 (59 फसलें / 387 वर्ग)",
        "uploaded_leaf_image": "अपलोड की गई पत्ती की फोटो",
        "diagnosis_summary": "निदान सारांश (Diagnosis Summary)",
        "field_col": "विवरण",
        "result_col": "परिणाम",
        "prediction_status": "निदान स्थिति (Status)",
        "status_accepted": "विश्वसनीय (ACCEPTED)",
        "status_uncertain": "अनिश्चित (UNCERTAIN)",
        "predicted_crop": "पहचानी गई फसल",
        "predicted_disease": "पहचाना गया रोग / स्थिति",
        "uncertain_suffix": "(अनिश्चित — कृषि विशेषज्ञ से जांच कराएं)",
        "model_confidence": "मॉडल विश्वास स्कोर",
        "confidence_note": "सॉफ्टमैक्स संभावना (अंतिम गारंटी नहीं)",
        "reliability_note": "विश्वसनीयता नोट",
        "top_5_heading": "शीर्ष 5 संभावित परिणाम (Top 5 Predictions)",
        "rank_col": "क्र.",
        "condition_col": "फसल और रोग स्थिति",
        "confidence_col": "संभावना (%)",
        "severity_heading": "रोग गंभीरता अनुमान (HSV इमेज प्रोसेसिंग)",
        "severity_body": "{label} — पत्ती के लगभग {pct}% हिस्से पर धब्बे या रंग परिवर्तन दिख रहा है (HSV इमेज विश्लेषण पर आधारित)।",
        "weather_heading": "मौसम के अनुसार रोग फैलने का जोखिम",
        "weather_observed": "वर्तमान मौसम: {temp}°C तापमान, {humidity}% नमी ({desc})। ",
        "weather_risk_line": "जोखिम स्तर: {level}। {note}",
        "advisory_heading": "उपचार एवं देखभाल सलाह (Treatment Advisory)",
        "symptoms_label": "लक्षण (Symptoms)",
        "cause_label": "मुख्य कारण (Causal Agent)",
        "treatment_label": "अनुशंसित उपचार (Management)",
        "pesticide_label": "दवा / कीटनाशक",
        "organic_label": "जैविक / देसी उपाय",
        "prevention_label": "रोकथाम के उपाय (Prevention)",
        "fertilizer_label": "उर्वरक सलाह",
        "watering_label": "सिंचाई सलाह",
        "withheld_msg": (
            "मॉडल का अनुमान अनिश्चित (UNCERTAIN) होने के कारण सीधे रासायनिक उपचार नहीं दिखाए गए हैं। "
            "कृपया साफ रोशनी में पत्ती की नजदीकी फोटो लें या कृषि विशेषज्ञ से सलाह लें।"
        ),
        "kb_fallback_note": (
            "59 भारतीय फसलों की सूची में {display_name} की पहचान हुई है। "
            "इस श्रेणी का विस्तृत स्थानीय उपचार ऑफ़लाइन डेटाबेस में उपलब्ध नहीं है; छिड़काव से पहले कृषि विशेषज्ञ की सलाह लें।"
        ),
        "disclaimer": (
            "चेतावनी व सूचना: यह रिपोर्ट AgriVision AI (DINOv2 ViT-B/14) और HSV इमेज विश्लेषण द्वारा केवल मार्गदर्शन हेतु तैयार की गई है। "
            "किसी भी रासायनिक छिड़काव से पहले स्थानीय कृषि विशेषज्ञ से परामर्श अवश्य लें।"
        ),
    },
}


def translate_crop(crop_name: str | None, lang: str) -> str:
    if not crop_name:
        return "-"
    key = crop_name.strip().lower().replace("_", " ")
    if key in CROP_NAMES:
        return CROP_NAMES[key].get(lang, crop_name)
    return crop_name


def translate_severity(label: str | None, lang: str) -> str:
    if not label:
        return "-"
    key = label.strip().lower()
    if key in SEVERITY_LABELS:
        return SEVERITY_LABELS[key].get(lang, label)
    return label


def translate_risk_level(level: str | None, lang: str) -> str:
    if not level:
        return "-"
    key = level.strip().lower()
    if key in RISK_LEVELS:
        return RISK_LEVELS[key].get(lang, level)
    return level


def translate_weather_note(risk_level: str | None, note: str | None, lang: str) -> str:
    if lang == "en" or not risk_level:
        return note or ""
    lvl = risk_level.strip().lower()
    if lang == "mr":
        if lvl == "high":
            return "सध्याची आर्द्रता आणि तापमान बुरशीजन्य रोग वेगाने पसरण्यासाठी अनुकूल आहे. पानांची नियमित तपासणी करा आणि प्रतिबंधक काळजी घ्या."
        if lvl == "moderate":
            return "हवामानाची स्थिती काही प्रमाणात रोग वाढीस पोषक आहे. शेतातील ओलावा व निचऱ्याकडे लक्ष ठेवा."
        return "सध्याचे हवामान रोग वेगाने पसरण्यासाठी फारसे अनुकूल नाही, तरीही नियमित निरीक्षण सुरू ठेवा."
    if lang == "hi":
        if lvl == "high":
            return "वर्तमान नमी और तापमान फफूंद जनित रोग तेजी से फैलने के लिए अनुकूल है। फसल की नियमित निगरानी करें और बचाव के उपाय अपनाएं।"
        if lvl == "moderate":
            return "मौसम की स्थिति कुछ हद तक रोग बढ़ने में सहायक हो सकती है। खेत में जल निकासी और नमी पर ध्यान दें।"
        return "वर्तमान मौसम रोग तेजी से फैलने के अनुकूल नहीं है, फिर भी नियमित जांच जारी रखें।"
    return note or ""
