# Prediction of Elevated Crowding Risk in London Underground Stations

### A reproducible statistical learning study under partial observability

## Overview

This repository contains a fully reproducible research study
investigating whether **elevated daily crowding risk** in major London
Underground stations can be predicted using only **information available
prior to the day of operation**.

The work is designed to emulate **real-world planning constraints**
where high-resolution operational data is unavailable, and prediction
must rely on:

-   calendar structure\
-   slow-moving contextual baselines\
-   short-term temporal dynamics

The study evaluates predictive signal through a **structured ablation
hierarchy (E0--E3)** using probabilistic classification and calibrated
evaluation.

------------------------------------------------------------------------

## Research question

> **Can elevated crowding risk be predicted in a partially observable
> urban transport system\
> using only pre-available contextual and recent temporal information?**

------------------------------------------------------------------------

## Key contributions

-   Formalisation of **tail-risk prediction under partial
    observability**
-   Construction of a **reproducible feature pipeline** from public TfL
    footfall data
-   Structured **ablation framework (E0--E3)** isolating signal sources
-   Evaluation using **ROC-AUC, log-loss, and calibration**
-   Fully **deterministic and reproducible experimental workflow**

------------------------------------------------------------------------

## Repository structure

    data/        → raw and processed datasets  
    notebooks/   → exploratory analysis and figure generation   
    experiments/ → configuration and experiment runner  
    results/     → generated metrics, tables, and figures
    report/      → independent research and technical report PDFs

------------------------------------------------------------------------

## Reproducibility

To reproduce the full study:

``` bash
git clone https://github.com/jth220/tfl-feature-overcrowding.git
cd tfl-feature-overcrowding

pip install -r requirements.txt
python experiments/run_all.py
```

All figures, tables, and metrics in the report are generated from this
pipeline.

------------------------------------------------------------------------

## Dataset

Publicly available **Transport for London station footfall data**\
covering daily entries and exits for:

-   Camden Town\
-   Oxford Circus\
-   Tottenham Court Road

Daily **total passenger flow** is used as a stable proxy for relative
crowding intensity.

------------------------------------------------------------------------

## Experimental design

Four nested models isolate predictive signal:

-   **E0 --- Intercept only**\
    Baseline class probability.

-   **E1 --- Calendar features**\
    Day-of-week, seasonality, holidays.

-   **E2 --- Calendar + slow contextual baselines**\
    Long-run station flow level and variability.

-   **E3 --- Full model with recent temporal dynamics**\
    Short-term lagged behaviour added to contextual regime.

Performance is compared using **discrimination, calibration, and
log-loss**.

------------------------------------------------------------------------

