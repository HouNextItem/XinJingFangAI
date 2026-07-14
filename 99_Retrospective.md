# Retrospective

## 2026-06-28 | Prototype Initialization | Good Practice

- Scenario: The project folder already existed but the initial source files were placed in the root of the project folder.
- Highlight: Reading the project proposal first made it possible to define a tighter MVP around demo value instead of implementing a vague full platform.
- Handling: Created the standard Workspace project structure, moved original materials into `01_Original_Materials`, added product strategy notes, and built a self-contained HTML prototype in `04_Outputs`.
- Future Rule: For portfolio-oriented product projects, prefer a directly demoable front-end prototype first, then add low-code or agent-platform implementations as supporting evidence.

## 2026-07-13 | Questionnaire Prompt Preparation | Good Practice

- Scenario: The questionnaire optimization task needed to preserve the user's original questionnaire while using Zotero literature and TCM references as constraints.
- Highlight: Exporting Zotero full-text indexes into `02_Working_Files` made the literature basis explicit without modifying the original proposal or questionnaire.
- Handling: Located the five named Zotero items, exported indexed full text, checked the TCM references for seven-emotion/five-emotion boundaries, and created a structured prompt for the later formal questionnaire optimization task.
- Future Rule: For research-questionnaire work, first separate prompt design, evidence extraction, and final questionnaire drafting so the source questionnaire remains auditable.

## 2026-07-13 | Questionnaire Prompt v2 | Process Optimization

- Scenario: The user clarified that the original questionnaire should remain unchanged only inside the prompt as source material, while the final optimized questionnaire may revise the original items.
- Highlight: The questionnaire also needs to support later indicator construction, data analysis, model quantification, and product requirement analysis.
- Handling: Added a v2 prompt with explicit length control, 5-point Likert recommendation, attention-check items, digital-age anxiety literature search instructions, product-expectation trimming, and an indicator-mapping output requirement.
- Future Rule: When designing survey prompts, distinguish source preservation from final instrument revision, and require an indicator mapping table if the survey will later feed models or dashboards.

## 2026-07-13 | Questionnaire Prompt v3 | User Preference

- Scenario: The user clarified the intended sample, survey purpose, product-language level, TCM depth, and pre-survey workflow.
- Highlight: The questionnaire should target college students while practically expecting mostly undergraduate respondents, and it should serve survey research, statistical analysis, and product design at the same time.
- Handling: Added a v3 prompt that defines the pre-survey workflow, keeps学历层次 while focusing on undergraduate readability, integrates existence anxiety into modern self-positioning pressure, softens gender-norm items, uses medium TCM distinctiveness without diagnosis, avoids high-risk mental-health questions, and requires output C: questionnaire, indicator mapping, and data analysis plan.
- Future Rule: Before generating a formal questionnaire, ask a short clarification round about sample scope, construct sensitivity, product-language level, ethics boundary, and expected output depth.

## 2026-07-13 | Questionnaire Prompt v4 | Process Optimization

- Scenario: The user added two reference questionnaires: a local professional-team PDF on older adults' mental health service survey and an online Wenjuanxing adoption-intention questionnaire.
- Highlight: Reference questionnaires are useful for structure, wording, explanation cards, construct grouping, and product-adoption variables, but should not override project-specific literature, TCM boundaries, or student readability.
- Handling: Added a v4 prompt that assigns each design step to the appropriate source or plugin: Zotero for named project literature, academic-research-suite for modern anxiety and survey-method research, TCM skill for five-emotion boundaries, project files for positioning, and reference questionnaires for structure and product-expectation design.
- Future Rule: When external questionnaires are supplied as examples, explicitly state what can be borrowed, what cannot be copied, and which professional source has priority for each module.

## 2026-07-13 | Questionnaire Prompt v5 | Process Optimization

- Scenario: The user clarified that the local professional-team questionnaire and Wenjuanxing questionnaire should be used only as references, while professional questionnaire design should still rely on Zotero, academic-research-suite, and TCM skill research.
- Highlight: A reusable questionnaire prompt should not only list references, but also specify the research order, evidence priority, plugin usage, and what each reference is allowed or not allowed to influence.
- Handling: Added a v5 prompt that separates project positioning, literature grounding, TCM boundary-setting, modern digital-anxiety research, survey-method research, local questionnaire structure learning, and product-adoption construct adaptation.
- Future Rule: For complex survey design, include a source-to-module mapping table and a “do not copy directly” boundary for every external reference questionnaire.
## 2026-07-13 | Questionnaire Prompt v6 Final | User Preference

- Scenario: The user confirmed final prompt constraints for the questionnaire: balanced research/product goals, 55-65 items, integrated identity-role pressure, product module integrating AI/consulting/product status, and medium-to-strong TCM distinctiveness without diagnosis.
- Highlight: The final questionnaire-generation prompt should encode user preferences as design constraints while still allowing later pre-survey-based adjustment.
- Handling: Added `20260713_Questionnaire_Optimization_Prompt_v6_Final.md` as the final prompt version for generating the pre-survey questionnaire.
- Future Rule: When a prompt is used as the basis for formal artifact generation, create a clearly named final version instead of only editing prior drafts.

## 2026-07-13 | Pre-Survey Questionnaire v1 | Delivery Standard

- Scenario: The final prompt was used to generate the first complete pre-survey questionnaire for XinJingFangAI.
- Highlight: The deliverable needs to serve both research analysis and later product design, so the questionnaire should include item wording, module structure, indicator mapping, open questions, quality-control checks, and follow-up analysis guidance in one auditable file.
- Handling: Created `04_Outputs/20260713_XinJingFangAI_PreSurvey_Questionnaire_v1.md` with five modules, 63 numbered questions, two attention-check items, non-diagnostic TCM five-emotion wording, AI/product expectation items, indicator mapping, and pre-survey adjustment guidance.
- Future Rule: For survey deliverables that will feed product indicators, always pair the questionnaire with an indicator mapping table and data-quality rules rather than delivering only item text.

## 2026-07-13 | Respondent Questionnaire v1 | Delivery Standard

- Scenario: The professional questionnaire design document needed to be converted into a version suitable for actual respondents.
- Highlight: Respondent-facing questionnaires should remove internal research notes, indicator mapping, and technical language, while keeping a clear introduction, module-level guidance, answer options, and attention-check items.
- Handling: Created `04_Outputs/20260713_XinJingFangAI_Respondent_Questionnaire_v1.md` with a concise opening note, six respondent-facing sections, unified Likert instructions, 63 questions, and a closing note.
- Future Rule: For every research-facing questionnaire design document, create a separate respondent-facing version before distribution or Wenjuanxing import.

## 2026-07-13 | Respondent Questionnaire v1.1 | User Preference

- Scenario: The respondent-facing questionnaire needed better distribution structure before use.
- Highlight: Open-ended questions should be embedded in their related modules instead of isolated as a separate section, and respondent-facing items should clearly show subdimension labels, question type, and answer options.
- Handling: Created `04_Outputs/20260713_XinJingFangAI_Respondent_Questionnaire_v1.1.md`, grouped items by anxiety or pressure subtype, embedded Q60-Q63 into the corresponding modules, clarified all question types, expanded 5-point scale options under each scale item, and revised Q51-Q53.
- Future Rule: Before importing a questionnaire into Wenjuanxing, prepare a respondent-facing version that mirrors the actual page flow and explicitly labels question type and options for every item.

## 2026-07-13 | Feishu Questionnaire Form Publishing | Process Optimization / Pitfall

- Scenario: The respondent questionnaire v1.1 needed to be published as a Feishu Base form for pre-survey distribution.
- Highlight: Feishu Base/Form operations should use `--as user` after user authorization; bot identity can lack Base/Drive scopes even when the CLI itself is installed.
- Pitfall: Newly created Base forms include default placeholder fields/questions, and the primary field cannot be deleted, so it should be updated into Q1 while other placeholders are removed.
- Handling: Created the Base form with 63 questions, verified question count and public Drive permissions, and documented the remaining share-token limitation in `04_Outputs/20260713_XinJingFangAI_Feishu_Form_Publish_Summary_v1.md`.
- Future Rule: For Feishu form publishing, avoid passing Chinese JSON or URLs containing `&` through PowerShell directly; prefer Python `subprocess.run([...])` with UTF-8 encoding and argument arrays.

## 2026-07-13 | Frontend Visual Direction v2 | User Preference / Design Standard

- Scenario: The project needed a stronger frontend showcase style based on the awesome-design-md reference and the XinJingFangAI positioning.
- Highlight: The preferred direction is Claude-like warm AI product design, with light-to-medium TCM herbal cues and a small amount of structured data/dashboard feeling.
- Handling: Created `04_Outputs/20260713_XinJingFangAI_Concept_Prototype_v2.html` as a new concept prototype instead of overwriting v1, emphasizing pre-survey, indicator profile, multi-agent workflow, knowledge/database layers, chat window, and advice cards.
- Future Rule: For this project, avoid a strong hospital, ancient-style TCM, or pure analytics-dashboard look; keep the UI warm, credible, productized, and interview-friendly.

## 2026-07-13 | Teacher Review Questionnaire DOCX | Delivery Standard

- Scenario: The respondent-facing questionnaire needed a Word version suitable for sending to a teacher for review.
- Highlight: For teacher review, keep the full question structure but simplify repeated Likert options: explain the 1-5 scale once at the beginning, then use `选项：1 / 2 / 3 / 4 / 5` for individual Likert items.
- Handling: Created `04_Outputs/20260713_XinJingFangAI_Teacher_Review_Questionnaire_v1.docx` and reusable export script `03_Scripts/20260713_create_teacher_review_questionnaire_docx.py`.
- Future Rule: For questionnaire DOCX exports, run structural QA to confirm real question count, first/last question, simplified scale options, and absence of duplicated long scale labels before delivery.
