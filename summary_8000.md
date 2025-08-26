# Zoran-PostQuantum-Security — Vers une IA post-quantique

## 🌍 Contexte
Les ordinateurs quantiques mettront à mal la cryptographie classique (RSA, ECC).  
Le NIST standardise déjà des primitives (Kyber, Dilithium).  

**Zoran aSiM** doit prouver sa capacité à rester sécurisé **dans un futur quantique**.  

## ⚙️ Fonctionnement
- **Kyber-mock** : génération de paires clés/pub.  
- **Dilithium-mock** : signatures.  
- **Z5 protocol** : compression (zlib+base64) + entête `Z5::`.  
- **Audit** : chaque opération loggée dans `pq_log.json`.  

## 📜 Exemple concret
```json
{
  "public_key": "Kyber::abcd1234",
  "private_key": "Kyber::xyz789",
  "signature": "Z5::c3VwZXJfZGF0YQ=="
}
```

## 🧪 Démonstration
`demo.py` illustre :  
- génération d’une paire de clés,  
- signature d’un message,  
- vérification de la signature.  

## 📊 Objectifs
- Offrir une **preuve technique** que Zoran anticipe la cryptographie post-quantique.  
- Préparer l’interopérabilité avec RGPD / AI Act.  

## 🔗 Suites
- White Paper : *“Post-Quantum Safeguards in Zoran aSiM”*.  
- Intégration future avec EthicChain et Audit Register.
