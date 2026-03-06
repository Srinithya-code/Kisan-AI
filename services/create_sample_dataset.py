"""
create_sample_dataset.py
------------------------
Creates a sample agricultural Q&A dataset so the system works
immediately even without the real KCC CSV file.

Run this ONCE if you don't have raw_kcc.csv:
    python services/create_sample_dataset.py

Output:
    data/raw_kcc.csv   — 50 sample agricultural Q&A rows
"""

import os
import csv

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_PATH = os.path.join(BASE_DIR, "data", "raw_kcc.csv")

# Sample KCC-format agricultural Q&A data
SAMPLE_DATA = [
    ("Karnataka", "Dharwad", "Mustard", "pest", "How to control aphids in mustard crop?", "Spray neem oil 5% or Dimethoate 30 EC @ 1 ml/litre of water. Repeat after 10 days if needed."),
    ("Maharashtra", "Pune", "Wheat", "disease", "What are symptoms of wheat rust?", "Orange or brown pustules on leaves and stems. Apply Propiconazole 25 EC @ 1 ml/litre or Mancozeb 75 WP @ 2.5 g/litre."),
    ("Punjab", "Ludhiana", "Paddy", "pest", "How to manage brown plant hopper in paddy?", "Drain water from field, apply Imidacloprid 17.8 SL @ 0.3 ml/litre or Buprofezin 25 SC @ 1 ml/litre."),
    ("Tamil Nadu", "Coimbatore", "Cotton", "pest", "How to control bollworm in cotton?", "Use pheromone traps, spray Spinosad 45 SC @ 0.3 ml/litre or Emamectin Benzoate 5 SG @ 0.4 g/litre."),
    ("Andhra Pradesh", "Guntur", "Chilli", "disease", "What is the treatment for chilli anthracnose?", "Spray Mancozeb 75 WP @ 2 g/litre or Carbendazim 50 WP @ 1 g/litre. Remove infected fruits."),
    ("Gujarat", "Anand", "Groundnut", "disease", "How to control leaf spot in groundnut?", "Apply Chlorothalonil 75 WP @ 2 g/litre or Mancozeb @ 2.5 g/litre. Spray at 15-day intervals."),
    ("Rajasthan", "Jodhpur", "Bajra", "pest", "How to control stem borer in bajra?", "Apply Carbofuran 3G in leaf whorls @ 15 kg/hectare. Spray Monocrotophos 36 SL @ 1.5 ml/litre."),
    ("Uttar Pradesh", "Lucknow", "Tomato", "disease", "How to manage early blight in tomato?", "Remove infected leaves, spray Mancozeb 75 WP @ 2 g/litre or Azoxystrobin 23 SC @ 1 ml/litre."),
    ("Bihar", "Patna", "Potato", "disease", "How to control late blight in potato?", "Spray Metalaxyl-M + Mancozeb 72 WP @ 2 g/litre. Maintain good drainage and avoid overhead irrigation."),
    ("Haryana", "Karnal", "Sugarcane", "pest", "How to control red rot in sugarcane?", "Use disease-free setts, treat with Carbendazim 50 WP @ 1 g/litre before planting. Remove infected plants."),
    ("Madhya Pradesh", "Indore", "Soybean", "pest", "How to protect soybean from girdle beetle?", "Apply Thiacloprid 21.7 SC @ 1 ml/litre or Triazophos 40 EC @ 1.5 ml/litre at early infestation."),
    ("Karnataka", "Mysore", "Ragi", "disease", "How to manage blast disease in ragi?", "Use resistant varieties, spray Tricyclazole 75 WP @ 0.6 g/litre or Isoprothiolane 40 EC @ 1.5 ml/litre."),
    ("Kerala", "Thrissur", "Banana", "disease", "What is Panama wilt and how to control it?", "Panama wilt is caused by Fusarium. Remove infected plants, treat soil with Trichoderma @ 5 kg/acre mixed with compost."),
    ("West Bengal", "Burdwan", "Jute", "pest", "How to control bihar hairy caterpillar in jute?", "Apply Quinalphos 25 EC @ 2 ml/litre or spray NSKE 5% (Neem Seed Kernel Extract)."),
    ("Odisha", "Cuttack", "Paddy", "disease", "How to control bacterial blight in paddy?", "Spray Streptocycline 100 ppm + Copper Oxychloride 0.3%. Avoid excess nitrogen fertilizer."),
    ("Assam", "Dibrugarh", "Tea", "pest", "How to control red spider mite in tea?", "Spray Dicofol 18.5 EC @ 2 ml/litre or Hexythiazox 5 EC @ 0.5 ml/litre. Avoid dusty conditions."),
    ("Karnataka", "Belgaum", "Sunflower", "pest", "How to protect sunflower from Alternaria blight?", "Spray Mancozeb 75 WP @ 2 g/litre or Iprodione 50 WP @ 1 g/litre. Ensure proper plant spacing."),
    ("Maharashtra", "Nashik", "Grape", "disease", "How to manage downy mildew in grapes?", "Spray Fosetyl-Al 80 WP @ 2.5 g/litre or Metalaxyl + Mancozeb 72 WP @ 2 g/litre before rain."),
    ("Punjab", "Amritsar", "Wheat", "nutrient", "What is the dose of urea for wheat?", "Apply 120-150 kg urea per hectare in three splits: at sowing, tillering, and jointing stage."),
    ("Uttar Pradesh", "Varanasi", "Paddy", "nutrient", "How much fertilizer is required for paddy?", "Apply NPK at 120:60:60 kg/ha. Apply nitrogen in three splits and phosphorus, potassium at transplanting."),
    ("Gujarat", "Vadodara", "Cotton", "nutrient", "What is the fertilizer schedule for cotton?", "Apply 150:75:75 kg NPK/ha. Apply P and K as basal dose, N in three splits at 30, 60 and 90 DAS."),
    ("Rajasthan", "Bikaner", "Bajra", "water", "When should bajra be irrigated?", "Irrigate at critical stages: germination, tillering, flowering and grain filling. Avoid waterlogging."),
    ("Tamil Nadu", "Madurai", "Sugarcane", "water", "How many irrigations does sugarcane need?", "Sugarcane requires 8-12 irrigations depending on soil type. Critical stages are germination, tillering and grand growth."),
    ("Andhra Pradesh", "Kurnool", "Groundnut", "water", "When to irrigate groundnut crop?", "Irrigate at pod development and seed filling stages. Total 4-6 irrigations are sufficient."),
    ("Kerala", "Palakkad", "Paddy", "water", "How to manage water in paddy field?", "Maintain 2-3 cm standing water during active tillering. Drain water 10 days before harvest."),
    ("Madhya Pradesh", "Bhopal", "Soybean", "nutrient", "What is the seed treatment for soybean?", "Treat seeds with Rhizobium culture @ 250 g/10 kg seed and Trichoderma viride @ 5 g/kg seed."),
    ("Haryana", "Hisar", "Mustard", "disease", "How to control white rust in mustard?", "Spray Metalaxyl-M 8% + Mancozeb 64% WP @ 2.5 g/litre. Remove and destroy infected plant parts."),
    ("Bihar", "Gaya", "Maize", "pest", "How to control fall armyworm in maize?", "Apply Emamectin Benzoate 5 SG @ 0.4 g/litre or Spinetoram 11.7 SC @ 0.5 ml/litre in whorls."),
    ("Karnataka", "Hassan", "Coffee", "pest", "How to control coffee berry borer?", "Collect and destroy fallen berries. Spray Chlorpyriphos 20 EC @ 2 ml/litre. Use pheromone traps."),
    ("Maharashtra", "Aurangabad", "Mango", "disease", "How to control powdery mildew in mango?", "Spray Sulphur 80 WP @ 3 g/litre or Carbendazim 50 WP @ 1 g/litre at pre-flowering stage."),
    ("Punjab", "Patiala", "Paddy", "pest", "How to manage white backed plant hopper in paddy?", "Drain water for 3-4 days. Apply Buprofezin 25 SC @ 1 ml/litre targeting the base of tillers."),
    ("Rajasthan", "Kota", "Coriander", "disease", "How to control stem rot in coriander?", "Avoid excess moisture. Treat seed with Carbendazim @ 2 g/kg. Drench soil with Copper Oxychloride."),
    ("Tamil Nadu", "Salem", "Turmeric", "pest", "How to control rhizome rot in turmeric?", "Treat rhizomes with Mancozeb 75 WP @ 3 g/litre. Improve drainage. Apply Trichoderma to soil."),
    ("West Bengal", "Howrah", "Potato", "nutrient", "What is the fertilizer dose for potato?", "Apply N:P:K at 180:100:150 kg/ha. Split nitrogen into two doses: at planting and 45 days after."),
    ("Gujarat", "Surat", "Chickpea", "pest", "How to control pod borer in chickpea?", "Apply Carbaryl 50 WP @ 2 g/litre or Quinalphos 25 EC @ 2 ml/litre. Set up pheromone traps."),
    ("Andhra Pradesh", "Vijayawada", "Tomato", "pest", "How to manage fruit borer in tomato?", "Spray Spinosad 45 SC @ 0.3 ml/litre or Chlorpyriphos 20 EC @ 2 ml/litre. Remove infected fruits."),
    ("Uttar Pradesh", "Agra", "Pea", "disease", "How to control powdery mildew in peas?", "Spray Sulphur 80 WP @ 3 g/litre or Karathane @ 1 ml/litre. Sow tolerant varieties."),
    ("Maharashtra", "Kolhapur", "Onion", "disease", "How to control purple blotch in onion?", "Spray Mancozeb 75 WP @ 2 g/litre or Iprodione 50 WP @ 1 g/litre at 10-day intervals."),
    ("Karnataka", "Tumkur", "Coconut", "pest", "How to control coconut rhinoceros beetle?", "Fill crown with sand and naphthalene balls. Apply Chlorpyriphos in base of affected palms."),
    ("Bihar", "Muzaffarpur", "Lychee", "pest", "How to control lychee mite?", "Spray Dicofol 18.5 EC @ 2 ml/litre or Wettable Sulphur 80 WP @ 3 g/litre. Remove infested shoots."),
    ("Madhya Pradesh", "Jabalpur", "Arhar", "pest", "How to manage pod borer in arhar (pigeonpea)?", "Intercrop with Sorghum or Maize. Spray Endosulfan 35 EC @ 2 ml/litre or Indoxacarb @ 1 ml/litre."),
    ("Haryana", "Rohtak", "Paddy", "weed", "How to control weeds in transplanted paddy?", "Apply Butachlor 50 EC @ 2 litre/ha as pre-emergence within 3 days of transplanting."),
    ("Tamil Nadu", "Tirunelveli", "Groundnut", "pest", "How to control leaf miner in groundnut?", "Spray Monocrotophos 36 SL @ 1.5 ml/litre or Dimethoate 30 EC @ 2 ml/litre at first infestation."),
    ("Gujarat", "Mehsana", "Castor", "pest", "How to control semilooper in castor?", "Apply Quinalphos 25 EC @ 2 ml/litre or Chlorpyriphos 20 EC @ 2 ml/litre. Pick and destroy larvae."),
    ("Karnataka", "Shimoga", "Areca nut", "disease", "How to control yellow leaf disease of arecanut?", "Control brown plant hopper vector. Remove affected bunches. Apply balanced fertilizer with boron."),
    ("West Bengal", "Murshidabad", "Mulberry", "pest", "How to manage thrips in mulberry?", "Spray Dimethoate 30 EC @ 2 ml/litre. Remove infested portions. Avoid excessive nitrogen."),
    ("Uttar Pradesh", "Kanpur", "Brinjal", "pest", "How to control shoot and fruit borer in brinjal?", "Remove affected shoots and fruits. Spray Carbaryl 50 WP @ 2 g/litre or Cypermethrin @ 0.5 ml/litre."),
    ("Maharashtra", "Latur", "Sorghum", "disease", "How to manage grain mold in sorghum?", "Use resistant varieties. Spray Thiram 75 WP @ 2.5 g/litre at flowering. Harvest at right maturity."),
    ("Andhra Pradesh", "Nellore", "Paddy", "pest", "How to control leaf folder in paddy?", "Clip infected leaves in nursery. Spray Chlorpyrifos 20 EC @ 2 ml/litre or Monocrotophos @ 1.5 ml/litre."),
    ("Punjab", "Jalandhar", "Citrus", "disease", "How to control citrus canker?", "Spray Copper Oxychloride 50 WP @ 3 g/litre. Remove infected branches. Avoid mechanical injury."),
]

HEADERS = ["StateName", "DistrictName", "Crop", "QueryType", "QueryText", "KccAns"]

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(HEADERS)
        writer.writerows(SAMPLE_DATA)
    print(f"[DONE] Sample dataset created → {OUTPUT_PATH}  ({len(SAMPLE_DATA)} rows)")

if __name__ == "__main__":
    main()
