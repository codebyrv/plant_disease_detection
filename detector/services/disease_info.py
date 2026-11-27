# Starter information map. Add verified crop-specific advice before deployment.
DISEASE_INFO = {
    "healthy": {
        "symptoms": "No disease class was detected by the model.",
        "prevention": "Continue regular monitoring and good crop hygiene.",
        "treatment": "No treatment is indicated by this prediction.",
    }
}

def get_disease_info(label):
    key = label.lower()
    for known, info in DISEASE_INFO.items():
        if known in key:
            return info
    return {
        "symptoms": "Consult an agricultural expert to confirm the symptoms.",
        "prevention": "Use clean tools, monitor crops and follow local agricultural guidance.",
        "treatment": "Do not apply chemicals based only on an automated prediction. Confirm the diagnosis first.",
    }
