from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.clock import Clock
from kivy.core.audio import SoundLoader
import webbrowser

# ------------------------------
# DATA (Simulated Backend)
# ------------------------------

FAMILY_CONTACTS = [
    {"name": "Father", "number": "+919876543210"},
    {"name": "Mother", "number": "+919812345678"},
    {"name": "Brother", "number": "+919800112233"}
]

MEDICAL_PROFILE = {
    "Blood Group": "O+",
    "Allergies": "None",
    "Condition": "Asthma"
}