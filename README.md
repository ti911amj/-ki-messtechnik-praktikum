# Technische Grundlagen der Künstlichen Intelligenz — Praktikum

Praktikumsarbeiten aus dem Modul **Technische Grundlagen der KI** im Studiengang KI an der HTWG Konstanz.  
Schwerpunkt: Messtechnik, Signalverarbeitung und Regelungstechnik mit Python.

## Versuche

### Versuch 1 — IR-Abstandssensor Charakterisierung
**Thema:** Kalibrierung und statistische Auswertung eines Infrarot-Abstandssensors

- Messung der Sensor-Kennlinie (Spannung → Abstand, 50–600 mm)
- Power-Law Regression im logarithmischen Raum: `U = a · d^b`
- Statistische Auswertung: Mittelwert, Standardabweichung
- **Fehlerfortpflanzung** mit 68%- und 95%-Konfidenzintervallen
- Messung realer Objekte (DIN A4 Blatt) mit Unsicherheitsangabe

### Versuch 2 — Kamera-Kalibrierung & Flat-Field Korrektur
**Thema:** Korrektur systematischer Bildfehler in Kamerasensoren

- Dark-Frame Subtraktion (thermisches Rauschen entfernen)
- Flat-Field / Weißbild-Normierung für gleichmäßige Ausleuchtung
- Hot-Pixel und Dead-Pixel Detektion per Schwellenwertanalyse
- Rauschreduktion: Standardabweichung um ~50% gesenkt
- Auswertung von Grauwertkeil-Aufnahmen (4 Graustufen)

### Versuch 3 — FFT & Audiosignal-Analyse
**Thema:** Frequenzanalyse akustischer Signale mit Fourier-Transformation

- Aufnahme und Analyse von Audiosignalen aus verschiedenen Raumrichtungen
- **Fast Fourier Transform (FFT)** zur Frequenzzerlegung
- Spektrogramm-Visualisierung
- Zeit- und Frequenzbereichsanalyse von Sensormessdaten (CSV)

### Versuch 4 — LTI-Systeme & Digitale Filter
**Thema:** Systemidentifikation und FFT-basiertes Filterdesign

- Simulation eines RLC-Reihenschwingkreises (ODE-Lösung mit `solve_ivp`)
- Impulsantwort, Frequenzgang und **Bode-Diagramm**
- Resonanzfrequenz: analytisch vs. simuliert
- FFT-basierte Digitalfilter: Lowpass (0–600 Hz), Bandpass, Highpass
- Audiosignal in 3 Frequenzbänder aufgeteilt und rekonstruiert

### Versuch 5 — Regelungstechnik (P/PI/PD/PID)
**Thema:** Entwurf und Simulation von Reglern für ein Mehrmassensystem

- Modellierung eines Schubverbunds (Lok + 2 Waggons) als gekoppelte ODEs
- Implementierung von P-, PI-, PD- und PID-Regler als Python-Klassen
- Stabilitätsanalyse: Grenzverstärkung experimentell bestimmt
- Optimale Reglerparameter: Kp=1.5, Tn=7 (PI) / Kp=1, Tv=0.1 (PD)
- Stellgrößenbeschränkung (±5 kN) und Auswirkung auf Regelgüte

## Technologien

```
Python 3      NumPy       SciPy (solve_ivp, fft)
Matplotlib    Pandas      librosa (Audio)
Jupyter       OpenCV      IPython.display
```

## Ausführen

```bash
cd Versuch_X_Name
jupyter notebook
```

---

*HTWG Konstanz — Studiengang Künstliche Intelligenz*
