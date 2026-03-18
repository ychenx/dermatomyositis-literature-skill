# Analysis Framework for Dermatomyositis Literature

## Categorization System

### Primary Categories

```yaml
categories:
  1_pathogenesis:
    name: "发病机制研究"
    description: "Disease mechanisms, molecular pathways, immunopathology"
    keywords:
      - pathogenesis, mechanism, pathway
      - type I interferon, IFN signature
      - complement, membrane attack complex
      - inflammation, cytokine
      - T cell, B cell, autoimmunity
    subcategories:
      - interferon pathway
      - complement-mediated injury
      - cellular immunity
      - humoral immunity
      
  2_autoantibodies:
    name: "自身抗体与生物标志物"
    description: "Autoantibody studies, biomarkers, serology"
    keywords:
      - antibody, autoantibody, serology
      - MDA5, Mi-2, TIF1, NXP2, SAE, Jo-1, ARS
      - biomarker, diagnostic marker, prognostic marker
      - HMGCR, SRP
    subcategories:
      - novel antibodies
      - clinical associations
      - diagnostic utility
      - prognostic value
      
  3_diagnosis_imaging:
    name: "诊断与影像学"
    description: "Diagnostic methods, imaging techniques, histopathology"
    keywords:
      - diagnosis, diagnostic criteria
      - MRI, ultrasound, PET, CT, imaging
      - biopsy, histopathology, pathology
      - dermoscopy, skin imaging
      - EMG, electromyography
    subcategories:
      - imaging modalities
      - histopathology
      - diagnostic criteria
      - differential diagnosis
      
  4_treatment:
    name: "治疗进展"
    description: "Therapeutic approaches, clinical trials, drug studies"
    keywords:
      - treatment, therapy, management
      - glucocorticoid, steroid
      - immunosuppressant, DMARD
      - biologic, monoclonal antibody
      - JAK inhibitor, rituximab, IVIG
      - clinical trial, RCT
    subcategories:
      - first-line therapy
      - refractory disease
      - emerging treatments
      - clinical trials
      
  5_prognosis_complications:
    name: "预后与并发症"
    description: "Outcomes, survival, complications"
    keywords:
      - prognosis, outcome, survival
      - ILD, interstitial lung disease
      - pulmonary fibrosis
      - malignancy, cancer, neoplasm
      - calcinosis
      - mortality
    subcategories:
      - ILD/rp-ILD
      - malignancy risk
      - calcinosis
      - long-term outcomes
      
  6_juvenile_dm:
    name: "幼年型皮肌炎"
    description: "Pediatric/juvenile dermatomyositis"
    keywords:
      - juvenile, pediatric, childhood, JDM
      - age < 18
      - calcinosis (pediatric context)
    subcategories:
      - clinical features
      - treatment
      - outcomes
      - calcinosis
      
  7_cancer_associated:
    name: "肿瘤相关性皮肌炎"
    description: "Paraneoplastic DM, malignancy screening"
    keywords:
      - paraneoplastic, malignancy, cancer
      - tumor, neoplasm
      - screening, surveillance
      - TIF1γ (strong association)
    subcategories:
      - cancer screening
      - tumor types
      - timing of diagnosis
```

### Cross-Cutting Themes

```yaml
cross_cutting:
  amyopathic_dm:
    name: "无肌病性皮肌炎"
    triggers: ["amyopathic", "clinically amyopathic", "CADM", "hypomyopathic"]
    
  covid_related:
    name: "COVID-19相关"
    triggers: ["COVID", "SARS-CoV-2", "vaccine", "post-COVID"]
    
  pregnancy:
    name: "妊娠相关"
    triggers: ["pregnancy", "pregnant", "maternal", "fetal"]
```

---

## Analysis Dimensions

### 1. Study Quality Assessment

```yaml
quality_criteria:
  clinical_trial:
    - Randomization method
    - Blinding
    - Sample size adequacy
    - Follow-up duration
    - Outcome measures
    
  cohort_study:
    - Selection bias
    - Confounding control
    - Sample size
    - Follow-up completeness
    
  case_series:
    - Number of cases
    - Representativeness
    - Data completeness
    
  review:
    - Search methodology
    - Inclusion criteria
    - Quality assessment
    - Publication bias
```

### 2. Clinical Relevance Scoring

```yaml
relevance_matrix:
  diagnosis:
    weight: 1.0
    indicators:
      - New diagnostic criteria
      - Novel biomarker
      - Imaging advancement
      
  treatment:
    weight: 1.2
    indicators:
      - New therapeutic option
      - Clinical trial result
      - Treatment guideline
      
  prognosis:
    weight: 1.0
    indicators:
      - Prognostic factor
      - Outcome prediction
      - Risk stratification
      
  safety:
    weight: 0.8
    indicators:
      - Adverse events
      - Safety profile
      - Drug interactions
```

### 3. Novelty Assessment

```yaml
novelty_levels:
  high:
    - First-in-class treatment
    - Novel mechanism discovery
    - New autoantibody
    - Practice-changing trial
    
  medium:
    - Confirmatory study
    - Extension of previous work
    - New combination therapy
    - Population-specific findings
    
  low:
    - Case report (routine)
    - Small case series
    - Narrative review
```

---

## Trend Analysis Framework

### 1. Topic Frequency Tracking

```yaml
frequency_analysis:
  by_category:
    method: Count papers per category
    output: Bar chart, percentage
    
  by_antibody:
    method: Count antibody mentions
    output: Heatmap, trends
    
  by_treatment:
    method: Count treatment mentions
    output: Treatment landscape
    
  by_complication:
    method: Count complication studies
    output: Complication focus areas
```

### 2. Emerging Themes Detection

```yaml
emerging_detection:
  criteria:
    - New keyword appearance
    - Increasing frequency
    - Novel methodology
    - Emerging treatment class
    
  examples:
    - "JAK inhibitors in DM" (emerging 2022+)
    - "Anti-MDA5 and RP-ILD" (established, continuing)
    - "Type I interferon signature" (established)
    - "Gut microbiome" (emerging)
```

### 3. Research Gap Identification

```yaml
gap_analysis:
  methods:
    - Category with few papers
    - Understudied populations
    - Treatment areas lacking RCTs
    - Complications without studies
    
  common_gaps:
    - Long-term follow-up studies
    - Pediatric-specific RCTs
    - Head-to-head treatment comparisons
    - Quality of life studies
```

---

## Summary Generation Rules

### 1. Paper-Level Summary

```markdown
**格式:**
[Title]
- **来源:** [Journal] | [Date]
- **类型:** [Study type]
- **人群:** [Population] (N=XX)
- **主要发现:** [1-2 sentences]
- **抗体:** [If relevant]
- **临床意义:** [1 sentence]
```

### 2. Category-Level Summary

```markdown
**格式:**
## [Category Name] (XX篇)

**主要进展:**
1. [Progress 1]
2. [Progress 2]

**代表性研究:**
- [Study 1]: [Finding]
- [Study 2]: [Finding]

**临床启示:**
- [Implication 1]
```

### 3. Overall Summary

```markdown
**格式:**
## 研究趋势

**热点领域:**
1. [Hot topic 1] - [Number] studies
2. [Hot topic 2] - [Number] studies

**重要发现:**
1. [Finding 1]
2. [Finding 2]

**新兴方向:**
1. [Direction 1]
2. [Direction 2]

**研究缺口:**
1. [Gap 1]
2. [Gap 2]
```

---

## Autoantibody Quick Reference for Analysis

| 抗体 | 发生率 | 临床特征 | ILD风险 | 肿瘤风险 | 预后 |
|------|--------|----------|---------|----------|------|
| **anti-MDA5** | 10-30% | CADM, RP, 溃疡 | **高** | 低 | 差 |
| **anti-Mi-2** | 10-20% | 典型皮疹 | 低 | 低 | **好** |
| **anti-TIF1γ** | 15-25% | 广泛皮疹 | 低 | **高** | 中 |
| **anti-NXP2** | 5-15% | 水肿, 钙质 | 中 | 中 | 中 |
| **anti-SAE** | 5-10% | 吞咽困难 | 中 | 中 | 中 |
| **anti-Jo-1** | 20-30% | ARS综合征 | **高** | 低 | 中 |
| **anti-ARS** | 1-5% each | Mechanic's hands | **高** | 低 | 中 |
| **anti-HMGCR** | 5-10% | IMNM | 低 | 低 | 中 |

---

## Quality Checklist for Analysis

```yaml
before_finalizing:
  structure:
    - [ ] All categories covered
    - [ ] Statistics accurate
    - [ ] Paper counts match
    
  content:
    - [ ] Key findings highlighted
    - [ ] Limitations noted
    - [ ] Clinical relevance clear
    
  accuracy:
    - [ ] Paper details verified
    - [ ] Antibody associations correct
    - [ ] No duplicate entries
    
  completeness:
    - [ ] All fetched papers processed
    - [ ] High-relevance papers detailed
    - [ ] Low-relevance papers listed
```
