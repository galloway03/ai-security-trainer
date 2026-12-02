# A minimal AI bill of materials in CycloneDX JSON.
# It records a third-party model and its training data.
import json
bom = {
    "bomFormat": "CycloneDX",
    "specVersion": "1.5",
    "version": 1,
    "components": [
        {"bom-ref": "model-1",
         "type": "machine-learning-model",
         "publisher": "Example Vendor",
         "name": "support-classifier", "version": "2.3.0",
         "modelCard": {"modelParameters": {
             "task": "text-classification",
             "datasets": [{"ref": "data-1"}]}}},
        {"bom-ref": "data-1", "type": "data",
         "name": "support-tickets-2024", "version": "1",
         "data": [{"type": "dataset",
                   "name": "support-tickets-2024",
                   "classification": "confidential"}]},
    ],
}
print(json.dumps(bom, indent=1))
