"""
schemes_data.py
---------------
Static dictionary/list of Indian government agricultural schemes with localized languages.
Contains Central schemes, Telangana state schemes, and Andhra Pradesh state schemes.
Used by the Kisan AI Assistant to provide searching and information display.
"""

GOVERNMENT_SCHEMES = {
    "English": [
        # --- CENTRAL SCHEMES ---
        {
            "category": "central",
            "name": "Mahatma Gandhi National Rural Employment Guarantee Act (MGNREGA)",
            "benefits": "Guarantees 100 days of wage employment per year to rural households. Helps farmers earn additional income during non-farming seasons.",
            "eligibility": "Adult members of rural households willing to do unskilled manual work.",
            "application_process": "Apply at the local Gram Panchayat for a Job Card."
        },
        {
            "category": "central",
            "name": "Pradhan Mantri Kisan Samman Nidhi (PM-KISAN)",
            "benefits": "Income support of ₹6,000 per year in three equal installments to reduce financial burden and support crop production.",
            "eligibility": "Small and marginal farmers; all landholding farmers' families with cultivable land.",
            "application_process": "Register online through the PM-KISAN portal (pmkisan.gov.in) or via local Common Service Centres (CSCs)."
        },
        {
            "category": "central",
            "name": "Sub-Mission on Agricultural Mechanization (SMAM)",
            "benefits": "Provides 40–60% subsidy on farm equipment like tractors, rotavators, seed drills to reduce manual labor and save time.",
            "eligibility": "All farmers, specially small and marginal farmers across India.",
            "application_process": "Apply through the Direct Benefit Transfer (DBT) portal of the Ministry of Agriculture or state agriculture department."
        },
        {
            "category": "central",
            "name": "Pradhan Mantri Fasal Bima Yojana (PMFBY)",
            "benefits": "Provides crop insurance against crop loss due to natural disasters, pests, or diseases at a very low premium.",
            "eligibility": "All farmers growing notified crops in a notified area during the season.",
            "application_process": "Enrollment through banks (for loanee farmers) or via the PMFBY portal (pmfby.gov.in)."
        },
        {
            "category": "central",
            "name": "Kisan Credit Card (KCC)",
            "benefits": "Provides short-term loans with low interest rates and flexible repayment to buy seeds, fertilizers, and equipment.",
            "eligibility": "All farmers, tenant farmers, and sharecroppers.",
            "application_process": "Apply at any cooperative, regional rural, or commercial bank."
        },
        {
            "category": "central",
            "name": "Pradhan Mantri Kisan Maan-Dhan Yojana",
            "benefits": "Pension support providing ₹3000 per month after the age of 60 years for financial security in old age.",
            "eligibility": "Small and marginal farmers aged between 18 and 40 years.",
            "application_process": "Register at Common Service Centres (CSCs) or State Nodal Officers."
        },
        {
            "category": "central",
            "name": "PM Kusum Yojana",
            "benefits": "Provides subsidies up to 60–90% for installing solar-powered water pumps to reduce electricity costs.",
            "eligibility": "Farmers, groups of farmers, cooperatives, and panchayats.",
            "application_process": "Apply through the state renewable energy nodal agency."
        },
        {
            "category": "central",
            "name": "Agriculture Infrastructure Fund",
            "benefits": "Low-interest loans for building infrastructure such as warehouses, cold storage, and processing units.",
            "eligibility": "Farmers, FPOs, PACS, and agri-entrepreneurs.",
            "application_process": "Apply through the Agri Infra Fund portal via participating lending institutions."
        },
        {
            "category": "central",
            "name": "Soil Health Card Scheme",
            "benefits": "Provides information on soil nutrient status and recommends appropriate dosage of nutrients.",
            "eligibility": "Applicable to all farmers across India.",
            "application_process": "State Govts collect soil samples. Check soilhealth.dac.gov.in for details."
        },
        {
            "category": "central",
            "name": "Paramparagat Krishi Vikas Yojana (PKVY)",
            "benefits": "Promotes organic farming. Provides financial assistance of ₹50,000 per hectare for 3 years.",
            "eligibility": "Farmers willing to form a cluster of 20 hectares or 50 acres for organic farming.",
            "application_process": "Submit application through local agriculture department offices or gram panchayat."
        },
        {
            "category": "central",
            "name": "National Agriculture Market (e-NAM)",
            "benefits": "A pan-India electronic trading portal networking existing APMC mandis for betting crop sales.",
            "eligibility": "Farmers, traders, and FPOs connected to APMC mandis.",
            "application_process": "Register on the e-NAM portal (enam.gov.in) or mobile app."
        },
        
        # --- TELANGANA SCHEMES ---
        {
            "category": "ts",
            "name": "Rythu Bima",
            "benefits": "Provides ₹5 lakh life insurance coverage to the farmer’s family in case of death, fully paid by the government.",
            "eligibility": "Farmers aged between 18 and 59 years holding pattadar passbooks in Telangana.",
            "application_process": "Enrolled automatically through Agriculture Extension Officers (AEOs) using the Dharani portal data."
        },
        {
            "category": "ts",
            "name": "Rythu Bandhu (Investment Support Scheme)",
            "benefits": "Provides ₹5,000 per acre per season (total ₹10,000 per year) directly to bank accounts to purchase seeds, fertilizers, and pesticides.",
            "eligibility": "All land-owning farmers in Telangana.",
            "application_process": "Automatically credited to eligible farmers registered with the state agriculture department."
        },
        {
            "category": "ts",
            "name": "Crop Loan Waiver Scheme (Telangana)",
            "benefits": "Waives off outstanding agricultural loans up to ₹2 lakhs to relieve farmers from debt burden.",
            "eligibility": "Farmers in Telangana with outstanding crop loans up to the specified cutoff date.",
            "application_process": "Processed by the banks and state government; money credited directly to loan accounts."
        },
        
        # --- ANDHRA PRADESH SCHEMES ---
        {
            "category": "ap",
            "name": "Rythu Bharosa",
            "benefits": "Provides ₹13,500 per year for agricultural activities to purchase seeds, fertilizers, and pesticides.",
            "eligibility": "Eligible farmers and tenant farmers in Andhra Pradesh.",
            "application_process": "Apply through the local Village Secretariat (Grama Sachivalayam)."
        }
    ],
    
    "Hindi": [
        # --- CENTRAL SCHEMES ---
        {
            "category": "central",
            "name": "महात्मा गांधी राष्ट्रीय ग्रामीण रोजगार गारंटी अधिनियम (MGNREGA)",
            "benefits": "ग्रामीण परिवारों को प्रति वर्ष 100 दिनों के मजदूरी रोजगार की गारंटी। गैर-कृषि मौसम के दौरान अतिरिक्त आय अर्जित करने में मदद करता है।",
            "eligibility": "अकुशल शारीरिक श्रम करने के इच्छुक ग्रामीण परिवारों के वयस्क सदस्य।",
            "application_process": "जॉब कार्ड के लिए स्थानीय ग्राम पंचायत में आवेदन करें।"
        },
        {
            "category": "central",
            "name": "प्रधानमंत्री किसान सम्मान निधि (PM-KISAN)",
            "benefits": "किसानों को प्रति वर्ष ₹6,000 की आय सहायता (तीन समान किश्तों में) ताकि आर्थिक बोझ कम हो सके।",
            "eligibility": "सभी भूमिधारक किसान परिवार।",
            "application_process": "पीएम-किसान पोर्टल (pmkisan.gov.in) या सीएससी (CSC) के माध्यम से ऑनलाइन पंजीकरण करें।"
        },
        {
            "category": "central",
            "name": "कृषि यंत्रीकरण पर उप-मिशन (SMAM)",
            "benefits": "मैनुअल श्रम को कम करने के लिए ट्रैक्टर, रोटावेटर, सीड ड्रिल जैसे कृषि उपकरणों पर 40-60% की सब्सिडी प्रदान करता है।",
            "eligibility": "सभी किसान, विशेष रूप से छोटे और सीमांत किसान।",
            "application_process": "कृषि मंत्रालय के प्रत्यक्ष लाभ हस्तांतरण (DBT) पोर्टल के माध्यम से आवेदन करें।"
        },
        {
            "category": "central",
            "name": "प्रधानमंत्री फसल बीमा योजना (PMFBY)",
            "benefits": "प्राकृतिक आपदाओं, कीटों या बीमारियों के कारण फसल खराब होने पर बहुत कम प्रीमियम पर बीमा कवर प्रदान करता है।",
            "eligibility": "अधिसूचित क्षेत्र में अधिसूचित फसलें उगाने वाले सभी किसान।",
            "application_process": "बैंकों के माध्यम से या PMFBY पोर्टल के माध्यम से पंजीकरण किया जा सकता है।"
        },
        {
            "category": "central",
            "name": "किसान क्रेडिट कार्ड (KCC)",
            "benefits": "बीज, उर्वरक और उपकरण खरीदने के लिए कम ब्याज दरों पर अल्पकालिक ऋण (short-term loans) प्रदान करता है।",
            "eligibility": "सभी किसान, काश्तकार किसान और बटाईदार।",
            "application_process": "किसी भी सहकारी, क्षेत्रीय ग्रामीण या वाणिज्यिक बैंक में आवेदन करें।"
        },
        {
            "category": "central",
            "name": "प्रधानमंत्री किसान मान-धन योजना (PM-KMY)",
            "benefits": "वृद्धावस्था में वित्तीय सुरक्षा के लिए 60 वर्ष की आयु के बाद प्रति माह ₹3000 की पेंशन सहायता।",
            "eligibility": "18 से 40 वर्ष की आयु के छोटे और सीमांत किसान।",
            "application_process": "सामान्य सेवा केंद्रों (CSC) में अपना पंजीकरण कराएं।"
        },
        {
            "category": "central",
            "name": "पीएम कुसुम योजना (PM Kusum)",
            "benefits": "बिजली की लागत को कम करने के लिए सौर ऊर्जा से चलने वाले पानी के पंप स्थापित करने के लिए 60-90% तक की सब्सिडी प्रदान करता है।",
            "eligibility": "किसान, किसानों के समूह, सहकारी समितियां और पंचायतें।",
            "application_process": "राज्य नोडल एजेंसी के माध्यम से आवेदन करें।"
        },
        {
            "category": "central",
            "name": "कृषि अवसंरचना कोष (Agriculture Infrastructure Fund)",
            "benefits": "गोदामों, कोल्ड स्टोरेज और प्रसंस्करण इकाइयों के निर्माण के लिए कम ब्याज वाले ऋण और वित्तीय सहायता प्रदान करता है।",
            "eligibility": "किसान, एफपीओ (FPO), पैक्स (PACS) और कृषि उद्यमी।",
            "application_process": "एग्री इंफ्रा फंड पोर्टल के माध्यम से आवेदन करें।"
        },
        {
            "category": "central",
            "name": "सॉयल हेल्थ कार्ड (मृदा स्वास्थ्य कार्ड) योजना",
            "benefits": "किसानों को उनकी मिट्टी की पोषक स्थिति और उपयोग किए जाने वाले उर्वरकों की उचित खुराक की सिफारिश प्रदान करता है।",
            "eligibility": "भारत भर के सभी किसानों पर लागू।",
            "application_process": "राज्य सरकारें मिट्टी के नमूने एकत्र करती हैं। विवरण के लिए soilhealth.dac.gov.in देखें।"
        },
        {
            "category": "central",
            "name": "परंपरागत कृषि विकास योजना (PKVY)",
            "benefits": "जैविक खेती को बढ़ावा देता है। 3 वर्षों के लिए प्रति हेक्टेयर ₹50,000 की सहायता।",
            "eligibility": "जैविक खेती के लिए 20 हेक्टेयर या 50 एकड़ का क्लस्टर बनाने के इच्छुक किसान।",
            "application_process": "स्थानीय कृषि विभाग या ग्राम पंचायत के माध्यम से आवेदन जमा करें।"
        },
        {
            "category": "central",
            "name": "राष्ट्रीय कृषि बाजार (e-NAM)",
            "benefits": "कृषि वस्तुओं के लिए अखिल भारतीय ऑनलाइन ट्रेडिंग पोर्टल।",
            "eligibility": "APMC मंडियों से जुड़े किसान और व्यापारी।",
            "application_process": "ई-नाम पोर्टल (enam.gov.in) पर पंजीकरण करें।"
        },
        
        # --- TELANGANA SCHEMES ---
        {
            "category": "ts",
            "name": "रायथू बीमा (Rythu Bima)",
            "benefits": "किसान की मृत्यु होने पर परिवार को ₹5 लाख का जीवन बीमा कवर प्रदान करता है। प्रीमियम का भुगतान सरकार करती है।",
            "eligibility": "तेलंगाना में 18 से 59 वर्ष के आयु वर्ग के किसान जिनके पास पट्टादार पासबुक है।",
            "application_process": "कृषि विस्तार अधिकारियों (AEOs) द्वारा धरणी पोर्टल डेटा का उपयोग करके स्वचालित रूप से पंजीकृत।"
        },
        {
            "category": "ts",
            "name": "रायथू बंधु (Rythu Bandhu)",
            "benefits": "बीज, उर्वरक और कीटनाशक खरीदने के लिए बैंक खातों में सीधे ₹5,000 प्रति एकड़ प्रति मौसम (कुल ₹10,000 प्रति वर्ष) प्रदान करता है।",
            "eligibility": "तेलंगाना में सभी भूमि-स्वामी किसान।",
            "application_process": "पंजीकृत किसानों के खाते में स्वतः क्रेडिट किया जाता है।"
        },
        {
            "category": "ts",
            "name": "कृषि ऋण माफी योजना (Crop Loan Waiver Scheme)",
            "benefits": "किसानों को ऋण मुक्त करने के लिए ₹2 लाख तक के बकाया कृषि ऋण को माफ करता है।",
            "eligibility": "कटऑफ़ तिथि तक बकाया फसल ऋण वाले तेलंगाना के किसान।",
            "application_process": "सरकारों और बैंकों द्वारा सीधे ऋण खातों में पैसा जमा किया जाता है।"
        },
        
        # --- ANDHRA PRADESH SCHEMES ---
        {
            "category": "ap",
            "name": "रायथू भरोसा (Rythu Bharosa)",
            "benefits": "किसानों को बीज, उर्वरक और कीटनाशक खरीदने के लिए कृषि गतिविधियों के लिए प्रति वर्ष लगभग ₹13,500 प्रदान करता है।",
            "eligibility": "आंध्र प्रदेश में पात्र किसान और काश्तकार किसान।",
            "application_process": "स्थानीय ग्राम सचिवालय के माध्यम से आवेदन करें।"
        }
    ],

    "Telugu": [
         # --- CENTRAL SCHEMES ---
        {
            "category": "central",
            "name": "మహాత్మా గాంధీ జాతీయ గ్రామీణ ఉపాధి హామీ చట్టం (MGNREGA)",
            "benefits": "గ్రామీణ కుటుంబాలకు సంవత్సరానికి 100 రోజుల వేతన ఉపాధి హామీ ఇస్తుంది. వ్యవసాయేతర కాలాల్లో అదనపు ఆదాయం పొందడానికి సహాయపడుతుంది.",
            "eligibility": "నైపుణ్యం లేని శారీరక పని చేయడానికి ఇష్టపడే గ్రామీణ కుటుంబాల వయోజన సభ్యులు.",
            "application_process": "జాబ్ కార్డ్ కోసం స్థానిక గ్రామ పంచాయతీలో దరఖాస్తు చేసుకోండి."
        },
        {
            "category": "central",
            "name": "ప్రధాన మంత్రి కిసాన్ సమ్మాన్ నిధి (PM-KISAN)",
            "benefits": "రైతులకు పెట్టుబడి సహాయం కింద సంవత్సరానికి ₹6,000 (మూడు సమాన వాయిదాలలో) అందిస్తుంది.",
            "eligibility": "తమ పేరు మీద సాగు భూమి ఉన్న రైతులందరూ (ముఖ్యంగా చిన్న మరియు సన్నకారు రైతులు).",
            "application_process": "PM-KISAN పోర్టల్ (pmkisan.gov.in) ద్వారా లేదా స్థానిక ఉమ్మడి సేవా కేంద్రాల (CSCs) ద్వారా ఆన్‌లైన్‌లో నమోదు చేసుకోండి."
        },
        {
            "category": "central",
            "name": "సబ్-మిషన్ ఆన్ అగ్రికల్చరల్ మెకనైజేషన్ (SMAM)",
            "benefits": "ట్రాక్టర్లు, రోటవేటర్లు, సీడ్ డ్రిల్స్ వంటి వ్యవసాయ పరికరాలపై 40-60% సబ్సిడీని అందిస్తుంది.",
            "eligibility": "భారతదేశం అంతటా ఉన్న రైతులందరూ.",
            "application_process": "వ్యవసాయ మంత్రిత్వ శాఖ యొక్క DBT పోర్టల్ ద్వారా దరఖాస్తు చేసుకోండి."
        },
        {
            "category": "central",
            "name": "ప్రధాన మంత్రి ఫసల్ బీమా యోజన (PMFBY)",
            "benefits": "ప్రకృతి వైపరీత్యాలు, తెగుళ్లు లేదా వ్యాధుల కారణంగా పంట నష్టం జరిగితే అతి తక్కువ ప్రీమియంతో సమగ్ర బీమా రక్షణ అందిస్తుంది.",
            "eligibility": "నోటిఫై చేయబడిన ప్రాంతంలో సాగు చేస్తున్న రైతులందరూ.",
            "application_process": "బ్యాంకుల ద్వారా లేదా PMFBY పోర్టల్ ద్వారా నమోదు చేసుకోవచ్చు."
        },
        {
            "category": "central",
            "name": "కిసాన్ క్రెడిట్ కార్డ్ (KCC)",
            "benefits": "విత్తనాలు, ఎరువులు కొనడానికి తక్కువ వడ్డీ తో స్వల్పకాలిక వ్యవసాయ రుణాలు అందిస్తుంది.",
            "eligibility": "రైతులు మరియు కౌలు రైతులందరూ అర్హులు.",
            "application_process": "ఏదైనా సహకార, ప్రాంతీయ గ్రామీణ లేదా వాణిజ్య బ్యాంకులో దరఖాస్తు చేసుకోండి."
        },
        {
            "category": "central",
            "name": "ప్రధాన మంత్రి కిసాన్ మాన్-ధన్ యోజన (PM-KMY)",
            "benefits": "వృద్ధాప్యంలో ఆర్థిక భద్రత కోసం 60 సంవత్సరాల వయస్సు తర్వాత నెలకు ₹3000 పెన్షన్ మద్దతు.",
            "eligibility": "18 నుండి 40 సంవత్సరాల మధ్య వయస్సు గల చిన్న మరియు సన్నకారు రైతులు.",
            "application_process": "ఉమ్మడి సేవా కేంద్రాలలో (CSCs) నమోదు చేసుకోండి."
        },
        {
            "category": "central",
            "name": "పీఎం కుసుమ్ యోజన (PM Kusum)",
            "benefits": "విద్యుత్ ఖర్చులను ఆదా చేయడానికి సోలార్ పంపుల ఏర్పాటుకు 60-90% వరకు రాయితీ అందిస్తుంది.",
            "eligibility": "రైతులు, రైతుల సమూహాలు, సహకార సంఘాలు మరియు పంచాయతీలు.",
            "application_process": "రాష్ట్ర పునరుత్పాదక శక్తి నోడల్ ఏజెన్సీ ద్వారా దరఖాస్తు చేయండి."
        },
        {
            "category": "central",
            "name": "వ్యవసాయ మౌలిక సదుపాయాల నిధి (Agriculture Infrastructure Fund)",
            "benefits": "గోదాములు, కోల్డ్ స్టోరేజీల నిర్మాణం కోసం తక్కువ వడ్డీ తో రుణాలు మరియు ఆర్థిక సహాయం.",
            "eligibility": "రైతులు, FPOలు, PACS మరియు వ్యవసాయ పారిశ్రామికవేత్తలు.",
            "application_process": "అగ్రి ఇన్‌ఫ్రా ఫండ్ పోర్టల్ ద్వారా దరఖాస్తు చేసుకోండి."
        },
        {
            "category": "central",
            "name": "సాయిల్ హెల్త్ కార్డ్ స్కీమ్ (నేల ఆరోగ్య కార్డు)",
            "benefits": "రైతులకు వారి నేల యొక్క పోషక స్థితి మరియు వాడాల్సిన ఎరువుల మోతాదును సిఫార్సు చేస్తుంది.",
            "eligibility": "భారతదేశం అంతటా ఉన్న రైతులందరికీ ఇది వర్తిస్తుంది.",
            "application_process": "రాష్ట్ర ప్రభుత్వాలు మట్టి నమూనాలను సేకరించి కార్డులను అందజేస్తాయి."
        },
        {
            "category": "central",
            "name": "పరంపరాగత్ కృషి వికాస్ యోజన (PKVY)",
            "benefits": "సేంద్రీయ వ్యవసాయాన్ని ప్రోత్సహించడానికి 3 సంవత్సరాలకు హెక్టారుకు ₹50,000 ఆర్థిక సహాయం ఇస్తుంది.",
            "eligibility": "సేంద్రియ సాగు కోసం 20 హెక్టార్ల క్లస్టర్‌ను ఏర్పాటు చేయాలనుకునే రైతులు.",
            "application_process": "స్థానిక వ్యవసాయ శాఖ కార్యాలయాల ద్వారా దరఖాస్తును సమర్పించండి."
        },
        {
            "category": "central",
            "name": "నేషనల్ అగ్రికల్చర్ మార్కెట్ (e-NAM)",
            "benefits": "పాత APMC మార్కెట్‌లను అనుసంధానించే ఆన్‌లైన్ ట్రేడింగ్ పోర్టల్.",
            "eligibility": "APMC మార్కెట్‌లకు అనుసంధానించబడిన రైతులు మరియు వ్యాపారులు వాడుకోవచ్చు.",
            "application_process": "e-NAM (enam.gov.in) పోర్టల్ లో నమోదు చేసుకోండి."
        },
        
        # --- TELANGANA SCHEMES ---
        {
            "category": "ts",
            "name": "రైతు బీమా (Rythu Bima)",
            "benefits": "రైతు మరణిస్తే వారి కుటుంబానికి ప్రభుత్వం పూర్తి ప్రీమియం చెల్లించి ₹5 లక్షల జీవిత బీమా కవరేజీని అందిస్తుంది.",
            "eligibility": "తెలంగాణలో పట్టాదారు పాస్‌బుక్‌లు కలిగి ఉన్న 18 మరియు 59 సంవత్సరాల మధ్య వయస్సు ఉన్న రైతులు.",
            "application_process": "ధరణి పోర్టల్ ద్వారా వ్యవసాయ విస్తరణ అధికారుల (AEOs) సహాయంతో ఆటోమేటిక్‌గా నమోదు చేయబడుతుంది."
        },
        {
            "category": "ts",
            "name": "రైతు బంధు (Rythu Bandhu)",
            "benefits": "విత్తనాలు, ఎరువులు మరియు పురుగుమందులు కొనుగోలు చేయడానికి ఎకరాకు ₹5,000 (సంవత్సరానికి మొత్తం ₹10,000) మీ బ్యాంకు ఖాతాలకు నేరుగా అందించబడుతుంది.",
            "eligibility": "తెలంగాణలో సొంత వ్యవసాయ భూమి ఉన్న రైతులందరూ.",
            "application_process": "రాష్ట్ర వ్యవసాయ శాఖ వద్ద నమోదైన అర్హులైన రైతుల బ్యాంకు ఖాతాలకు ఆటోమేటిక్‌గా జమ చేయబడుతుంది."
        },
        {
            "category": "ts",
            "name": "పంట రుణ మాఫీ పథకం (Crop Loan Waiver Telangana)",
            "benefits": "రైతులను అప్పుల బాధ నుండి విముక్తి చేయడానికి ₹2 లక్షల వరకు ఉన్న రైతు వ్యవసాయ రుణాలను రద్దు చేస్తుంది.",
            "eligibility": "నిర్ణీత కటాఫ్ తేదీ వరకు వ్యవసాయ రుణాలు తీసుకున్న తెలంగాణ రైతులు.",
            "application_process": "బ్యాంకులు మరియు రాష్ట్ర ప్రభుత్వం ద్వారా ప్రాసెస్ చేయబడి లోన్ ఖాతాలకు నేరుగా డబ్బు జమ అవుతుంది."
        },
        
        # --- ANDHRA PRADESH SCHEMES ---
        {
            "category": "ap",
            "name": "రైతు భరోసా (Rythu Bharosa)",
            "benefits": "విత్తనాలు, ఎరువులు కొనుగోలు చేయడానికి వ్యవసాయ పనుల కోసం సంవత్సరానికి సుమారు ₹13,500 పెట్టుబడి సాయం అందిస్తుంది.",
            "eligibility": "ఆంధ్రప్రదేశ్‌లోని అర్హులైన రైతులు మరియు కౌలు రైతులు.",
            "application_process": "స్థానిక గ్రామ సచివాలయం (Grama Sachivalayam) ద్వారా దరఖాస్తు చేసుకోండి."
        }
    ]
}

def search_schemes(query: str, lang: str = "English") -> list[dict]:
    """
    Search schemes by name or description in the specified language.
    Returns all schemes for that language if query is empty.
    """
    target_schemes = GOVERNMENT_SCHEMES.get(lang, GOVERNMENT_SCHEMES["English"])
    
    if not query or not query.strip():
        return target_schemes
        
    query = query.lower().strip()
    results = []
    
    for scheme in target_schemes:
        name_match = query in scheme["name"].lower()
        benefit_match = query in scheme["benefits"].lower()
        if name_match or benefit_match:
            results.append(scheme)
            
    return results
