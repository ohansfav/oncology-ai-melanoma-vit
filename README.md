# Melanoma Dermoscopy (Vision Transformers)

Portfolio repository focused on Melanoma using Vision Transformer + calibration.

## Repository Layout

`	ext
oncology-ai-melanoma-vit/
??? pipeline.py
??? requirements.txt
??? README.md
`

## Clinical Focus

- Cancer type: Melanoma
- Primary modality: Dermoscopy images
- Method family: Vision Transformer + calibration

## Candidate Public Datasets

- ISIC 2018/2019/2020

## Thesis-Grade Research Gap

Clinically safe uncertainty and fairness calibration across skin tones and devices.

## Initial Research Questions

1. Which failure modes are clinically unacceptable for this cancer context?
2. How should operating thresholds be selected for screening versus triage?
3. Which uncertainty quantification strategy best correlates with real diagnostic error?
4. How does dataset shift affect model safety and calibration?

## MVP Technical Plan

1. Build strict dataset schema and split protocol.
2. Establish baseline model with transparent metrics.
3. Add calibration and threshold analysis.
4. Add interpretability and subgroup evaluation.
5. Package reproducible CLI pipeline for portfolio demonstration.

## Evaluation Core

- Discrimination: ROC-AUC, PR-AUC
- Clinical utility: sensitivity/specificity at operating points
- Reliability: Brier score, calibration curve
- Safety: subgroup gap analysis and error taxonomy

## Notes for Future Thesis Expansion

- Add prospective-style temporal split and external validation.
- Define a clinical decision policy simulator.
- Include uncertainty-based referral strategy.
- Add deployment-ready audit logs and model cards.
