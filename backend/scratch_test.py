import sys
import os

# Add backend directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.threat_classifier import ThreatClassifier
from models.anomaly_detector import AnomalyDetector

try:
    print("Initializing models...")
    classifier = ThreatClassifier()
    detector = AnomalyDetector()
    print("Successfully initialized models.")
    
    print("\nTest Classifier predict:")
    res = classifier.predict(1350.0, 195.0, 'HTTP', 0.22, 7.15)
    print("Classifier result:", res)
    
    print("\nTest Anomaly detect:")
    anom = detector.detect(15.4, 0.08, 3, 180.0)
    print("Anomaly result:", anom)
    print("\nSuccess: both models executed correctly.")
except Exception as e:
    import traceback
    print("\n--- FAILURE TRACE ---")
    traceback.print_exc()
