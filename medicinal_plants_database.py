#!/usr/bin/env python3
"""
Comprehensive Medicinal Plants Database
Contains detailed information about medicinal plants including traditional uses,
chemical composition, medicinal properties, and leaf characteristics.
"""

class MedicinalPlantsDatabase:
    """Comprehensive database of medicinal plants with detailed information."""

    def __init__(self):
        """Initialize the medicinal plants database."""
        self.plants_data = {
            'Piper Betle (Betel)': {
                'scientific_name': 'Piper betle L.',
                'family': 'Piperaceae',
                'common_names': ['Betel', 'Betel Vine', 'Paan', 'Nagavalli'],
                'origin': 'South and Southeast Asia',
                'description': '''Piper betle is a perennial creeper belonging to the Piperaceae family.
                It is cultivated for its leaves which are used both medicinally and as a wrapper for the betel quid.
                The plant has heart-shaped leaves that are widely cultivated in tropical regions.''',

                'leaf_characteristics': {
                    'shape': 'Heart-shaped (cordate) to ovate',
                    'size': '10-15 cm long, 5-10 cm wide',
                    'color': 'Dark green, glossy on upper surface',
                    'texture': 'Leathery, smooth surface',
                    'venation': 'Pinnate venation with prominent veins',
                    'margin': 'Entire margin, slightly wavy',
                    'apex': 'Acute to acuminate',
                    'base': 'Cordate (heart-shaped)',
                    'petiole': 'Long petiole, 2-5 cm',
                    'aroma': 'Distinct aromatic smell when crushed'
                },

                'traditional_uses': {
                    'primary_uses': [
                        'Treatment of respiratory disorders',
                        'Digestive aid and carminative',
                        'Antiseptic and wound healing',
                        'Oral hygiene and breath freshener',
                        'Treatment of skin infections',
                        'Anti-inflammatory applications'
                    ],
                    'traditional_preparations': [
                        'Fresh leaves chewed directly',
                        'Leaf paste applied externally',
                        'Leaf decoction for internal use',
                        'Betel quid preparation with areca nut and lime',
                        'Essential oil extraction'
                    ],
                    'cultural_significance': [
                        'Important in Ayurvedic medicine',
                        'Used in traditional ceremonies',
                        'Symbol of hospitality in many Asian cultures',
                        'Component of traditional herbal formulations'
                    ]
                },

                'medicinal_properties': {
                    'active_compounds': [
                        'Chavibetol (betel phenol)',
                        'Chavicol',
                        'Allylbenzene',
                        'Cineole',
                        'Estragole',
                        'Eugenol',
                        'Terpinolene',
                        'Caryophyllene',
                        'Tannins',
                        'Alkaloids'
                    ],
                    'pharmacological_actions': [
                        'Antimicrobial activity',
                        'Antioxidant properties',
                        'Anti-inflammatory effects',
                        'Analgesic properties',
                        'Digestive stimulant',
                        'Respiratory relief',
                        'Wound healing promotion',
                        'Immunomodulatory effects'
                    ],
                    'therapeutic_applications': [
                        'Bronchitis and asthma relief',
                        'Cough and cold treatment',
                        'Indigestion and flatulence',
                        'Mouth ulcers and gingivitis',
                        'Skin infections and wounds',
                        'Arthritis and joint pain',
                        'Headache relief',
                        'Fever reduction'
                    ]
                },

                'chemical_composition': {
                    'essential_oil': '0.2-2.3% essential oil content',
                    'phenolic_compounds': 'High phenolic content',
                    'tannins': 'Rich in tannins',
                    'alkaloids': 'Contains various alkaloids',
                    'minerals': ['Calcium', 'Phosphorus', 'Iron', 'Potassium']
                },

                'dosage_and_administration': {
                    'leaf_dosage': '2-4 fresh leaves per day',
                    'precautions': [
                        'Excessive use may cause oral cancer risk',
                        'Not recommended during pregnancy',
                        'May interact with certain medications',
                        'Should be used under professional guidance'
                    ],
                    'contraindications': [
                        'Oral submucous fibrosis patients',
                        'Patients with digestive disorders',
                        'Pregnant and lactating women'
                    ]
                },

                'research_evidence': [
                    'Antimicrobial activity against oral pathogens',
                    'Antioxidant and free radical scavenging',
                    'Anti-inflammatory effects in traditional medicine',
                    'Wound healing properties documented',
                    'Traditional use in respiratory disorders validated'
                ]
            },

            'Syzygium Cumini (Jamun)': {
                'scientific_name': 'Syzygium cumini (L.) Skeels',
                'family': 'Myrtaceae',
                'common_names': ['Jamun', 'Java Plum', 'Black Plum', 'Jambul'],
                'origin': 'Indian subcontinent, Southeast Asia',
                'description': '''Syzygium cumini is a large evergreen tree belonging to the Myrtaceae family.
                It is well-known for its dark purple to black berries and has been used extensively in traditional medicine.
                The tree can grow up to 30 meters in height and has dense foliage.''',

                'leaf_characteristics': {
                    'shape': 'Elliptical to oblong-lanceolate',
                    'size': '6-12 cm long, 2.5-5 cm wide',
                    'color': 'Dark green, lighter beneath',
                    'texture': 'Smooth, leathery surface',
                    'venation': 'Pinnate venation, closely spaced',
                    'margin': 'Entire margin',
                    'apex': 'Acute to acuminate',
                    'base': 'Cuneate to rounded',
                    'petiole': 'Short petiole, 0.5-1 cm',
                    'aroma': 'Slightly aromatic when crushed'
                },

                'traditional_uses': {
                    'primary_uses': [
                        'Diabetes management',
                        'Digestive disorders treatment',
                        'Antidiarrheal applications',
                        'Liver protection',
                        'Antioxidant and anti-aging',
                        'Oral health maintenance'
                    ],
                    'traditional_preparations': [
                        'Leaf decoction for diabetes',
                        'Leaf powder for digestive issues',
                        'Fresh leaf juice',
                        'Bark and leaf combinations',
                        'Traditional herbal formulations'
                    ],
                    'cultural_significance': [
                        'Sacred tree in Hindu tradition',
                        'Used in Ayurvedic medicine for centuries',
                        'Important in traditional Indian medicine',
                        'Symbol of longevity and health'
                    ]
                },

                'medicinal_properties': {
                    'active_compounds': [
                        'Anthocyanins',
                        'Flavonoids (quercetin, kaempferol)',
                        'Tannins',
                        'Alkaloids',
                        'Glycosides',
                        'Phenolic acids',
                        'Terpenoids',
                        'Essential oils'
                    ],
                    'pharmacological_actions': [
                        'Hypoglycemic activity',
                        'Antioxidant properties',
                        'Antimicrobial effects',
                        'Anti-inflammatory actions',
                        'Hepatoprotective effects',
                        'Antidiarrheal properties',
                        'Cardioprotective benefits',
                        'Anticancer potential'
                    ],
                    'therapeutic_applications': [
                        'Type 2 diabetes mellitus',
                        'Diarrhea and dysentery',
                        'Liver disorders',
                        'Hypertension management',
                        'Skin diseases',
                        'Urinary tract infections',
                        'Respiratory disorders',
                        'Digestive complaints'
                    ]
                },

                'chemical_composition': {
                    'polyphenols': 'High polyphenol content',
                    'anthocyanins': 'Rich in anthocyanins',
                    'flavonoids': 'Contains various flavonoids',
                    'tannins': 'Significant tannin content',
                    'minerals': ['Iron', 'Calcium', 'Phosphorus', 'Vitamin C']
                },

                'dosage_and_administration': {
                    'leaf_dosage': '5-10 grams of dried leaves per day',
                    'decoction': 'One cup twice daily',
                    'precautions': [
                        'Monitor blood sugar levels regularly',
                        'May cause hypoglycemia if overdosed',
                        'Consult physician before use with diabetes medications'
                    ],
                    'contraindications': [
                        'Patients with hypoglycemia',
                        'Pregnant women (excessive use)',
                        'Patients with kidney disorders'
                    ]
                },

                'research_evidence': [
                    'Antidiabetic activity well documented',
                    'Antioxidant and free radical scavenging confirmed',
                    'Antimicrobial activity against various pathogens',
                    'Hepatoprotective effects demonstrated',
                    'Traditional antidiarrheal use validated'
                ]
            },

            'Syzygium Jambos (Rose Apple)': {
                'scientific_name': 'Syzygium jambos (L.) Alston',
                'family': 'Myrtaceae',
                'common_names': ['Rose Apple', 'Jambu', 'Pomarrosa'],
                'origin': 'Southeast Asia, cultivated in tropical regions',
                'description': '''Syzygium jambos is a small to medium-sized evergreen tree belonging to the Myrtaceae family.
                It is cultivated for its attractive flowers and edible fruits. The tree has a dense, rounded crown
                and is often grown as an ornamental plant as well as for its medicinal properties.''',

                'leaf_characteristics': {
                    'shape': 'Lanceolate to elliptical',
                    'size': '10-20 cm long, 3-6 cm wide',
                    'color': 'Bright green, reddish when young',
                    'texture': 'Smooth, glossy surface',
                    'venation': 'Pinnate venation',
                    'margin': 'Entire margin',
                    'apex': 'Acuminate',
                    'base': 'Cuneate',
                    'petiole': 'Short petiole',
                    'aroma': 'Aromatic when crushed'
                },

                'traditional_uses': {
                    'primary_uses': [
                        'Treatment of digestive disorders',
                        'Antidiabetic applications',
                        'Antimicrobial treatments',
                        'Anti-inflammatory uses',
                        'Respiratory disorder relief',
                        'Skin care applications'
                    ],
                    'traditional_preparations': [
                        'Leaf decoction for diabetes',
                        'Leaf infusion for digestive issues',
                        'Fresh leaf juice',
                        'Bark and leaf combinations',
                        'Flower and leaf preparations'
                    ],
                    'cultural_significance': [
                        'Used in traditional Malay medicine',
                        'Important in Southeast Asian herbalism',
                        'Cultivated for both food and medicine',
                        'Used in traditional ceremonies'
                    ]
                },

                'medicinal_properties': {
                    'active_compounds': [
                        'Essential oils',
                        'Flavonoids',
                        'Tannins',
                        'Saponins',
                        'Alkaloids',
                        'Phenolic compounds',
                        'Terpenes',
                        'Steroids'
                    ],
                    'pharmacological_actions': [
                        'Antimicrobial activity',
                        'Antioxidant properties',
                        'Anti-inflammatory effects',
                        'Hypoglycemic activity',
                        'Hepatoprotective effects',
                        'Analgesic properties',
                        'Antidiarrheal actions',
                        'Wound healing promotion'
                    ],
                    'therapeutic_applications': [
                        'Diabetes management',
                        'Diarrhea treatment',
                        'Skin infections',
                        'Respiratory infections',
                        'Digestive disorders',
                        'Fever reduction',
                        'Wound healing',
                        'Oral health'
                    ]
                },

                'chemical_composition': {
                    'essential_oils': 'Contains aromatic essential oils',
                    'flavonoids': 'Rich in flavonoids',
                    'tannins': 'High tannin content',
                    'saponins': 'Contains saponins',
                    'vitamins': ['Vitamin C', 'Vitamin A']
                },

                'dosage_and_administration': {
                    'leaf_dosage': '3-6 grams of dried leaves per day',
                    'decoction': 'One cup daily',
                    'precautions': [
                        'Monitor for allergic reactions',
                        'May interact with diabetes medications',
                        'Use under medical supervision'
                    ],
                    'contraindications': [
                        'Known hypersensitivity',
                        'Severe liver disorders',
                        'Pregnancy (large doses)'
                    ]
                },

                'research_evidence': [
                    'Antimicrobial activity confirmed',
                    'Antioxidant properties demonstrated',
                    'Traditional antidiabetic use supported',
                    'Anti-inflammatory effects documented',
                    'Wound healing properties validated'
                ]
            },

            'Tabernaemontana Divaricata (Crape Jasmine)': {
                'scientific_name': 'Tabernaemontana divaricata (L.) R.Br.',
                'family': 'Apocynaceae',
                'common_names': ['Crape Jasmine', 'Crepe Jasmine', 'East Indian Rosebay'],
                'origin': 'Tropical Asia, widely cultivated',
                'description': '''Tabernaemontana divaricata is an evergreen shrub belonging to the Apocynaceae family.
                It is well-known for its beautiful flowers and medicinal properties. The plant grows up to 3 meters
                in height and is commonly cultivated as an ornamental plant in tropical gardens.''',

                'leaf_characteristics': {
                    'shape': 'Elliptical to oblong',
                    'size': '8-15 cm long, 3-6 cm wide',
                    'color': 'Dark green, glossy',
                    'texture': 'Smooth, leathery',
                    'venation': 'Pinnate venation',
                    'margin': 'Entire margin',
                    'apex': 'Acute to acuminate',
                    'base': 'Cuneate to rounded',
                    'petiole': 'Short petiole',
                    'aroma': 'Milky sap when broken'
                },

                'traditional_uses': {
                    'primary_uses': [
                        'Treatment of skin diseases',
                        'Pain relief applications',
                        'Antimicrobial treatments',
                        'Anti-inflammatory uses',
                        'Wound healing',
                        'Eye disorder treatments'
                    ],
                    'traditional_preparations': [
                        'Leaf paste for external application',
                        'Leaf decoction for internal use',
                        'Latex for skin treatments',
                        'Flower and leaf combinations',
                        'Root and leaf preparations'
                    ],
                    'cultural_significance': [
                        'Important in Ayurvedic medicine',
                        'Used in traditional Chinese medicine',
                        'Sacred plant in some cultures',
                        'Popular ornamental and medicinal plant'
                    ]
                },

                'medicinal_properties': {
                    'active_compounds': [
                        'Alkaloids (including indole alkaloids)',
                        'Triterpenoids',
                        'Steroids',
                        'Flavonoids',
                        'Tannins',
                        'Saponins',
                        'Glycosides',
                        'Essential oils'
                    ],
                    'pharmacological_actions': [
                        'Analgesic and antinociceptive',
                        'Anti-inflammatory effects',
                        'Antimicrobial activity',
                        'Antioxidant properties',
                        'Wound healing promotion',
                        'Antipyretic effects',
                        'Antidiabetic potential',
                        'Hepatoprotective effects'
                    ],
                    'therapeutic_applications': [
                        'Rheumatoid arthritis',
                        'Skin infections and wounds',
                        'Fever and inflammation',
                        'Toothache and oral problems',
                        'Eye infections',
                        'Digestive disorders',
                        'Respiratory complaints',
                        'Hypertension'
                    ]
                },

                'chemical_composition': {
                    'alkaloids': 'Rich in indole alkaloids',
                    'triterpenoids': 'Contains various triterpenoids',
                    'flavonoids': 'Flavonoid content present',
                    'essential_oils': 'Aromatic essential oils',
                    'minerals': ['Calcium', 'Potassium', 'Magnesium']
                },

                'dosage_and_administration': {
                    'leaf_dosage': '2-5 grams of dried leaves per day',
                    'external_use': 'Apply paste as needed',
                    'precautions': [
                        'Contains latex - may cause skin irritation',
                        'Monitor for allergic reactions',
                        'Use under professional guidance'
                    ],
                    'contraindications': [
                        'Known hypersensitivity to plant',
                        'Pregnancy and lactation',
                        'Children under 12 years'
                    ]
                },

                'research_evidence': [
                    'Analgesic and anti-inflammatory effects confirmed',
                    'Antimicrobial activity documented',
                    'Wound healing properties validated',
                    'Traditional uses supported by pharmacological studies',
                    'Antioxidant activity demonstrated'
                ]
            },

            'Trigonella Foenum-graecum (Fenugreek)': {
                'scientific_name': 'Trigonella foenum-graecum L.',
                'family': 'Fabaceae',
                'common_names': ['Fenugreek', 'Methi', 'Greek Hay'],
                'origin': 'Western Asia, Mediterranean region',
                'description': '''Trigonella foenum-graecum is an annual herb belonging to the Fabaceae family.
                It is widely cultivated for its seeds and leaves, both of which have medicinal and culinary uses.
                The plant grows up to 60 cm in height and has trifoliate leaves with small white flowers.''',

                'leaf_characteristics': {
                    'shape': 'Trifoliate compound leaves',
                    'size': '2-5 cm per leaflet',
                    'color': 'Green, slightly bluish tint',
                    'texture': 'Smooth surface',
                    'venation': 'Pinnate venation in leaflets',
                    'margin': 'Serrated margin',
                    'apex': 'Obtuse to acute',
                    'base': 'Rounded',
                    'petiole': 'Long common petiole',
                    'aroma': 'Strong aromatic smell'
                },

                'traditional_uses': {
                    'primary_uses': [
                        'Diabetes management',
                        'Lactation promotion',
                        'Digestive aid',
                        'Anti-inflammatory treatments',
                        'Skin care applications',
                        'Hair care treatments'
                    ],
                    'traditional_preparations': [
                        'Fresh leaves as vegetable',
                        'Leaf paste for external use',
                        'Leaf decoction for internal use',
                        'Seed and leaf combinations',
                        'Traditional herbal formulations'
                    ],
                    'cultural_significance': [
                        'Important in Ayurvedic medicine',
                        'Used in traditional Middle Eastern medicine',
                        'Popular culinary and medicinal herb',
                        'Symbol of fertility and abundance'
                    ]
                },

                'medicinal_properties': {
                    'active_compounds': [
                        'Saponins',
                        'Alkaloids (trigonelline)',
                        'Flavonoids',
                        'Mucilage',
                        'Vitamins (A, B1, C)',
                        'Minerals (Iron, Calcium)',
                        'Amino acids',
                        'Essential oils'
                    ],
                    'pharmacological_actions': [
                        'Hypoglycemic activity',
                        'Galactagogue effects',
                        'Anti-inflammatory actions',
                        'Antioxidant properties',
                        'Antimicrobial effects',
                        'Hepatoprotective benefits',
                        'Cardioprotective effects',
                        'Immunomodulatory actions'
                    ],
                    'therapeutic_applications': [
                        'Type 2 diabetes mellitus',
                        'Lactation insufficiency',
                        'Digestive disorders',
                        'Skin inflammation',
                        'Hair loss treatment',
                        'Anemia treatment',
                        'Cholesterol management',
                        'Arthritis relief'
                    ]
                },

                'chemical_composition': {
                    'saponins': 'High saponin content',
                    'alkaloids': 'Contains trigonelline',
                    'mucilage': 'Rich in mucilage',
                    'vitamins': 'Good source of vitamins',
                    'minerals': ['Iron', 'Calcium', 'Phosphorus', 'Magnesium']
                },

                'dosage_and_administration': {
                    'leaf_dosage': '5-10 grams of fresh leaves per day',
                    'culinary_use': 'As vegetable in diet',
                    'precautions': [
                        'May cause allergic reactions',
                        'Monitor blood sugar levels',
                        'May interact with diabetes medications'
                    ],
                    'contraindications': [
                        'Pregnancy (excessive use)',
                        'Patients with hormone-sensitive cancers',
                        'Patients with bleeding disorders'
                    ]
                },

                'research_evidence': [
                    'Antidiabetic activity well established',
                    'Galactagogue effects confirmed',
                    'Antioxidant properties documented',
                    'Anti-inflammatory effects validated',
                    'Traditional uses supported by clinical studies'
                ]
            }
        }

    def get_plant_info(self, plant_name):
        """Get detailed information about a specific plant."""
        return self.plants_data.get(plant_name, None)

    def get_all_plant_names(self):
        """Get list of all plant names in the database."""
        return list(self.plants_data.keys())

    def search_plants(self, keyword):
        """Search plants by keyword in name or description."""
        results = []
        keyword_lower = keyword.lower()

        for plant_name, plant_info in self.plants_data.items():
            if (keyword_lower in plant_name.lower() or
                keyword_lower in plant_info['description'].lower() or
                keyword_lower in str(plant_info['traditional_uses']['primary_uses']).lower()):
                results.append(plant_name)

        return results

    def get_medicinal_uses_summary(self, plant_name):
        """Get a summary of medicinal uses for a plant."""
        plant_info = self.get_plant_info(plant_name)
        if not plant_info:
            return None

        uses = plant_info['traditional_uses']['primary_uses']
        return ", ".join(uses[:3]) + ("..." if len(uses) > 3 else "")

    def get_leaf_characteristics_summary(self, plant_name):
        """Get a summary of leaf characteristics for a plant."""
        plant_info = self.get_plant_info(plant_name)
        if not plant_info:
            return None

        chars = plant_info['leaf_characteristics']
        return f"{chars['shape']}, {chars['size']}, {chars['color']}"

    def format_detailed_report(self, plant_name):
        """Format a detailed report for a plant."""
        plant_info = self.get_plant_info(plant_name)
        if not plant_info:
            return f"No information found for plant: {plant_name}"

        report = f"""
{'='*80}
MEDICINAL PLANT DETAILED REPORT
{'='*80}

SCIENTIFIC INFORMATION
{'-'*40}
Scientific Name: {plant_info['scientific_name']}
Family: {plant_info['family']}
Common Names: {', '.join(plant_info['common_names'])}
Origin: {plant_info['origin']}

DESCRIPTION
{'-'*40}
{plant_info['description'].strip()}

LEAF CHARACTERISTICS
{'-'*40}
"""
        chars = plant_info['leaf_characteristics']
        for characteristic, value in chars.items():
            report += f"• {characteristic.title()}: {value}\n"

        report += f"""

TRADITIONAL USES
{'-'*40}
Primary Uses:
"""
        for use in plant_info['traditional_uses']['primary_uses']:
            report += f"• {use}\n"

        report += "\nTraditional Preparations:\n"
        for prep in plant_info['traditional_uses']['traditional_preparations']:
            report += f"• {prep}\n"

        report += "\nCultural Significance:\n"
        for sig in plant_info['traditional_uses']['cultural_significance']:
            report += f"• {sig}\n"

        report += f"""

MEDICINAL PROPERTIES
{'-'*40}
Active Compounds:
"""
        for compound in plant_info['medicinal_properties']['active_compounds']:
            report += f"• {compound}\n"

        report += "\nPharmacological Actions:\n"
        for action in plant_info['medicinal_properties']['pharmacological_actions']:
            report += f"• {action}\n"

        report += "\nTherapeutic Applications:\n"
        for app in plant_info['medicinal_properties']['therapeutic_applications']:
            report += f"• {app}\n"

        report += f"""

CHEMICAL COMPOSITION
{'-'*40}
"""
        comp = plant_info['chemical_composition']
        for component, value in comp.items():
            report += f"• {component.title()}: {value}\n"

        report += f"""

DOSAGE & ADMINISTRATION
{'-'*40}
"""
        dosage = plant_info['dosage_and_administration']
        if 'leaf_dosage' in dosage:
            report += f"Leaf Dosage: {dosage['leaf_dosage']}\n"

        report += "\nPrecautions:\n"
        for precaution in dosage['precautions']:
            report += f"• {precaution}\n"

        report += "\nContraindications:\n"
        for contra in dosage['contraindications']:
            report += f"• {contra}\n"

        report += f"""

RESEARCH EVIDENCE
{'-'*40}
"""
        for evidence in plant_info['research_evidence']:
            report += f"• {evidence}\n"

        report += f"\n{'='*80}\n"

        return report

def main():
    """Main function to test the medicinal plants database."""
    print("Medicinal Plants Database Test")
    print("="*50)

    # Initialize database
    db = MedicinalPlantsDatabase()

    # Test getting plant information
    plant_name = "Piper Betle (Betel)"
    print(f"\nTesting with: {plant_name}")

    plant_info = db.get_plant_info(plant_name)
    if plant_info:
        print("Plant information retrieved successfully")
        print(f"Scientific Name: {plant_info['scientific_name']}")
        print(f"Family: {plant_info['family']}")
        print(f"Number of active compounds: {len(plant_info['medicinal_properties']['active_compounds'])}")
    else:
        print("Failed to retrieve plant information")

    # Test search functionality
    print("\nTesting search functionality:")
    search_results = db.search_plants("diabetes")
    print(f"Plants related to 'diabetes': {search_results}")

    # Test summary functions
    print("\nTesting summary functions:")
    uses_summary = db.get_medicinal_uses_summary(plant_name)
    print(f"Uses summary: {uses_summary}")

    leaf_summary = db.get_leaf_characteristics_summary(plant_name)
    print(f"Leaf characteristics: {leaf_summary}")

    # Test detailed report
    print("\nTesting detailed report:")
    report = db.format_detailed_report(plant_name)
    print("Detailed report generated successfully!")
    print(f"Report length: {len(report)} characters")

    print("\nAll tests completed successfully!")
    print(f"Total plants in database: {len(db.get_all_plant_names())}")

if __name__ == "__main__":
    main()