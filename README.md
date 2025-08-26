# Zoran-PostQuantum-Security

**PostQuantum-Security** est la brique de Zoran aSiM qui prépare l’ère post-quantique.  
Elle implémente des **primitives mock Kyber/Dilithium** et le protocole **Z5** (compression + signature).  

## 🚀 Fonctionnalités
- Simulation de clés post-quantiques (Kyber-like, Dilithium-like).  
- Génération / vérification de signatures Z5.  
- Journal d’événements (`pq_log.json`).  
- Démo reproductible (`demo.py`).  

## 📖 Démonstration
```bash
python demo.py
```

## 📜 Exemple
```json
{
  "action": "sign",
  "message": "hello",
  "signature": "Z5::c3VwZXJfc2lnbmF0dXJl"
}
```

## 🔗 Liens associés
- White Paper : *“Post-Quantum Safeguards in Zoran aSiM”* (à paraître).  
- Contact : tabary01@gmail.com  

## 📄 Licence
MIT — usage libre.  
© 2025, Frédéric Tabary — Projet Zoran aSiM
