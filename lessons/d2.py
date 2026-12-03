"""Domain 2 lesson enrichment. Code snippets are read from lessons/code and were executed to capture output.

Every factual claim names its source in parentheses, and each source below was opened and checked.
Worked examples are made up for teaching and are titled "Illustrative scenario".
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from d1 import code  # same runner: executes the snippet and stores its real output

SRC = {
    "aiact": {"title": "Regulation (EU) 2024/1689 (AI Act), consolidated text as amended, in force from July 27, 2026 (EUR-Lex)", "url": "https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf"},
    "omnibus": {"title": "Regulation (EU) 2026/1744 (Digital Omnibus on AI), EUR-Lex record", "url": "https://eur-lex.europa.eu/eli/reg/2026/1744/oj?locale=en"},
    "art14": {"title": "EU AI Act, Article 14: Human oversight (artificialintelligenceact.eu)", "url": "https://artificialintelligenceact.eu/article/14/"},
    "nistrmf": {"title": "NIST: AI Risk Management Framework", "url": "https://www.nist.gov/itl/ai-risk-management-framework"},
    "nistcore": {"title": "NIST AI RMF, Section 5: AI RMF Core", "url": "https://airc.nist.gov/airmf-resources/airmf/5-sec-core/"},
    "iso42001": {"title": "ISO/IEC 42001:2023, Artificial intelligence: Management system (IEC Webstore)", "url": "https://webstore.iec.ch/publication/90574"},
    "gdpr22": {"title": "GDPR Article 22: Automated individual decision-making, including profiling", "url": "https://gdpr-text.com/read/article-22/"},
    "cfr1607": {"title": "29 CFR 1607.4: Uniform Guidelines on Employee Selection Procedures (Cornell LII)", "url": "https://www.law.cornell.edu/cfr/text/29/1607.4"},
    "hardt": {"title": "Hardt, Price & Srebro, Equality of Opportunity in Supervised Learning (arXiv 1610.02413, 2016)", "url": "https://arxiv.org/abs/1610.02413v1"},
    "kleinberg": {"title": "Kleinberg, Mullainathan & Raghavan, Inherent Trade-Offs in the Fair Determination of Risk Scores (arXiv 1609.05807, 2016)", "url": "https://arxiv.org/abs/1609.05807"},
    "compas": {"title": "ProPublica: How We Analyzed the COMPAS Recidivism Algorithm (May 23, 2016)", "url": "https://www.propublica.org/article/how-we-analyzed-the-compas-recidivism-algorithm"},
    "amazon": {"title": "Euronews/Reuters: Amazon scraps secret AI recruiting tool that showed bias against women (Oct 10, 2018)", "url": "https://www.euronews.com/2018/10/10/amazon-scraps-secret-ai-recruiting-tool-that-showed-bias-against-women"},
    "garante": {"title": "Lewis Silkin: OpenAI faces €15 million fine as the Italian Garante strikes again (Jan 14, 2025)", "url": "https://www.lewissilkin.com/en/insights/2025/01/14/openai-faces-15-million-fine-as-the-italian-garante-strikes-again-102jtqc"},
    "zillow": {"title": "GeekWire: Zillow to shutter home-buying business and lay off 2,000 employees (Nov 2, 2021)", "url": "https://www.geekwire.com/2021/zillow-shutter-home-buying-business-lay-off-2k-employees-big-real-estate-bet-falters"},
    "clearview": {"title": "EDPB: Dutch Supervisory Authority imposes a fine on Clearview because of illegal data collection for facial recognition (2024)", "url": "https://www.edpb.europa.eu/news/national-news/2024/dutch-supervisory-authority-imposes-fine-clearview-because-illegal-data_en"},
    "openai": {"title": "OpenAI: March 20 ChatGPT outage: Here's what happened", "url": "https://openai.com/index/march-20-chatgpt-outage"},
    "cdx15": {"title": "CycloneDX: Introducing OWASP CycloneDX v1.5 (June 26, 2023)", "url": "https://cyclonedx.org/news/cyclonedx-v1.5-released"},
    "cdxml": {"title": "CycloneDX use case: AI models and model cards", "url": "https://cyclonedx.org/use-cases/ai-models-and-model-cards/"},
    "dutch": {"title": "netzpolitik.org: Childcare benefits scandal, Dutch government to pay million-euro fine over racist data discrimination (2022)", "url": "https://netzpolitik.org/2022/childcare-benefits-scandal-dutch-government-to-pay-million-euro-fine-over-racist-data-discrimination/"},
    "dutchiapp": {"title": "IAPP: Dutch DPA fines tax authority 2.75M euros", "url": "https://iapp.org/news/a/dutch-dpa-fines-tax-authority-2-75m-euros"},
    "arup": {"title": "Fortune: Arup confirmed as victim of $25 million deepfake scam (May 17, 2024)", "url": "https://fortune.com/europe/2024/05/17/arup-deepfake-fraud-scam-victim-hong-kong-25-million-cfo/"},
    "sp80050": {"title": "NIST SP 800-50 Rev. 1: Building a Cybersecurity and Privacy Learning Program (Sept 2024)", "url": "https://csrc.nist.gov/pubs/sp/800/50/r1/final"},
}

L = {}

L["2.1"] = {
 "sections": [
  {"title": "Why AI needs its own governance", "body":
   "Ordinary IT governance asks whether a system is secure, available and approved. AI adds new questions. Its output is probabilistic, it can change as data changes, and it can make or shape decisions about people.\n\n"
   "Governance answers four things: what AI do we have, who owns each use, how risky is it, and which rules apply. You can't answer the last three without the first, which is why an inventory of AI use cases is the usual starting point."},
  {"title": "The EU AI Act, as amended in 2026", "body":
   "The EU AI Act sorts AI by risk. Some practices are banned outright, such as social scoring, untargeted scraping of facial images to build face recognition databases, and emotion recognition at work or in schools except for medical or safety reasons (EU AI Act, Art. 5(1)(c), (e), (f)).\n\n"
   "The Digital Omnibus on AI, Regulation (EU) 2026/1744, amended the Act and entered into force on July 27, 2026 (Omnibus record). It added two bans: AI that creates realistic intimate images of an identifiable person without their explicit consent, and AI that creates child sexual abuse material (EU AI Act, Art. 5(1)(ba), (bb)). These bans apply from December 2, 2026 (EU AI Act, Art. 113).\n\n"
   "High-risk systems include those used in the areas listed in Annex III, such as education, employment and creditworthiness checks (EU AI Act, Annex III, points 3, 4 and 5(b)). The Omnibus moved the start of these duties: Annex III systems from December 2, 2027, and AI built into products covered by Annex I from August 2, 2028 (EU AI Act, Art. 113). Study materials written before mid-2026 may still show August 2, 2026 for these.\n\n"
   "Some systems carry transparency duties instead. People must be told when they're interacting with an AI system unless it's obvious, and deepfakes must be disclosed (EU AI Act, Art. 50(1), (4)). Duties for general-purpose AI models have applied since August 2, 2025 (EU AI Act, Art. 113).\n\n"
   "Fines reach up to €35 million or 7% of worldwide annual turnover for banned practices, and up to €15 million or 3% for most other breaches (EU AI Act, Art. 99)."},
  {"title": "NIST AI RMF and ISO/IEC 42001", "body":
   "The NIST AI Risk Management Framework was released on January 26, 2023, and is voluntary. NIST added a Generative AI Profile (NIST AI 600-1) on July 26, 2024 (NIST AI RMF page). Its four functions are Govern, which runs across everything, plus Map, Measure and Manage (NIST AI RMF Core).\n\n"
   "ISO/IEC 42001:2023, published December 18, 2023, \"specifies the requirements\" for establishing, running and continually improving an AI management system (IEC Webstore). Because it's a requirements standard, organizations can be audited against it. That's the key difference from the NIST AI RMF, which is guidance."},
  {"title": "GDPR still applies", "body":
   "AI-specific laws sit on top of existing ones. Under GDPR, people have the right not to be subject to a decision based solely on automated processing that has legal or similarly significant effects (GDPR, Art. 22(1)). Exceptions exist for contracts, laws that allow it, and explicit consent. For contract and consent, the controller must at least let the person get human involvement, give their view and challenge the decision (GDPR, Art. 22(2)–(3))."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The first 30 days",
   "scenario": "A new Chief AI Officer finds AI in use across the company but no list of it. Teams want approval for new projects right away.",
   "takeaway": "Build the inventory first: each use case, its owner, its data and who it affects. Then triage by risk and apply the policy. Approving new projects before you know what exists leaves the biggest risks unseen."},
  {"title": "Illustrative scenario: Which rules apply?",
   "scenario": "A bank in the EU plans to use a model that scores loan applicants' creditworthiness. A manager will see the score before deciding.",
   "takeaway": "Creditworthiness scoring is an Annex III high-risk area (point 5(b)). Deployers of such systems must do a fundamental rights impact assessment before use (EU AI Act, Art. 27). GDPR Article 22 matters if decisions become solely automated. The NIST AI RMF can still structure the work, voluntarily."},
 ],
 "cases": [
  {"title": "Italy's regulator and ChatGPT (2023–2024)",
   "body": "In March 2023, Italy's data protection authority, the Garante, temporarily restricted ChatGPT in Italy. It was lifted within about a month after OpenAI agreed to changes. On December 20, 2024, the Garante fined OpenAI €15 million. It found OpenAI had processed users' data to train ChatGPT without first identifying an adequate legal basis, fell short on transparency and age checks, and didn't notify the Garante of a March 20, 2023 data breach. It also ordered a six-month public information campaign. OpenAI said it would appeal.",
   "lesson": "Regulators can act on AI under existing privacy law, without waiting for AI-specific rules. A governance program has to map every law that applies, not only AI laws.",
   "source": SRC["garante"]["title"], "url": SRC["garante"]["url"]},
 ],
 "code": [
  code("c21_inventory.py", "Triage an AI use-case inventory",
       "A first pass over an inventory that flags entries for review. It looks for areas that may be high-risk, transparency duties and missing owners.",
       "This only raises flags. Whether a system is legally high-risk depends on its exact purpose and the full text of the Act, so flagged items go to legal review."),
 ],
 "terms": [
  {"term": "Provider", "definition": "Under the EU AI Act, whoever develops an AI system (or has it developed) and puts it on the market or into service under its own name."},
  {"term": "Deployer", "definition": "Under the EU AI Act, an organization or person using an AI system under its authority, other than for personal non-professional use."},
  {"term": "High-risk AI system", "definition": "A system in a category the EU AI Act lists, such as Annex III uses in employment or credit. It carries the heaviest duties."},
  {"term": "FRIA", "definition": "Fundamental rights impact assessment. Required by Article 27 of the EU AI Act for certain deployers of high-risk systems."},
  {"term": "AI management system", "definition": "The policies, roles and processes an organization uses to run AI responsibly. ISO/IEC 42001 sets requirements for one."},
  {"term": "Use-case inventory", "definition": "A central list of every AI use, with its owner, data, users and risk level."},
 ],
 "check": [
  {"q": "Which is voluntary guidance and which sets auditable requirements: the NIST AI RMF or ISO/IEC 42001?", "a": "The NIST AI RMF is voluntary guidance. ISO/IEC 42001 sets requirements for an AI management system that organizations can be audited against."},
  {"q": "After the 2026 Digital Omnibus, when do EU AI Act duties for Annex III high-risk systems start?", "a": "December 2, 2027 (Article 113 as amended). AI built into Annex I products follows on August 2, 2028."},
  {"q": "What three safeguards does GDPR Article 22(3) require at minimum?", "a": "The right to obtain human intervention, to express one's point of view and to contest the decision."},
 ],
 "sources": [SRC["aiact"], SRC["omnibus"], SRC["nistrmf"], SRC["nistcore"], SRC["iso42001"], SRC["gdpr22"], SRC["garante"]],
}

L["2.2"] = {
 "sections": [
  {"title": "From principles to checks", "body":
   "Principles like fairness, transparency and accountability only matter once they become tests someone runs and records. For fairness, that means measuring outcomes for different groups and comparing them.\n\n"
   "Bias usually comes from the data, not from intent. Historical data repeats past decisions. Some groups may be under-sampled. Labels can carry human judgment. Features like ZIP code or school name can stand in for a protected attribute even after that attribute is removed."},
  {"title": "Three common fairness measures", "body":
   "Demographic parity compares selection rates: is each group selected at a similar rate?\n\n"
   "Equal opportunity compares true positive rates: among people who truly qualify, is each group selected at a similar rate? Equalized odds also compares false positive rates. Both come from Hardt, Price and Srebro's 2016 paper, which defines criteria that depend only on the predictions, the true outcomes and the protected attribute (Hardt et al., 2016).\n\n"
   "These measures can conflict. Kleinberg, Mullainathan and Raghavan proved that, outside highly constrained special cases, no method can satisfy three common fairness conditions at once (Kleinberg et al., 2016). So teams have to choose which measure fits the decision and write down why."},
  {"title": "The four-fifths rule", "body":
   "In US employment, federal guidelines treat a group's selection rate below four-fifths (80%) of the highest group's rate as generally evidence of adverse impact (29 CFR 1607.4(D)). It's a rough screen, not a verdict: the same rule says smaller differences can still be adverse impact, and larger ones may not be when sample sizes are small."},
  {"title": "Explaining decisions", "body":
   "Global explanations describe how a model behaves overall, such as which features matter most. Local explanations say why one decision came out the way it did. A person challenging a decision needs a local explanation; an auditor reviewing the model usually needs both."},
 ],
 "examples": [
  {"title": "Illustrative scenario: Removing the protected attribute",
   "scenario": "A lender drops race from its model's inputs and declares the model fair. The model still uses ZIP code and the applicant's high school.",
   "takeaway": "Those features can act as proxies, so bias can remain. Fairness has to be shown by testing outcomes across groups, not assumed from the inputs."},
  {"title": "Illustrative scenario: Picking the right measure",
   "scenario": "A clinic uses a model to decide who gets a follow-up screening. Missing a sick patient is the worst outcome.",
   "takeaway": "Equal opportunity fits here: compare how often truly sick patients are flagged in each group. Equal selection rates alone wouldn't show whether sick patients in one group are being missed."},
 ],
 "cases": [
  {"title": "COMPAS risk scores (2016)",
   "body": "ProPublica analyzed the COMPAS recidivism tool in Broward County, Florida. Black defendants who didn't reoffend within two years were nearly twice as likely as white defendants to be rated higher risk (45% vs. 23%). White defendants who did reoffend were more often labeled low risk (48% vs. 28%). Yet overall accuracy was similar for both groups, around 62%.",
   "lesson": "A model can be equally accurate overall and still make different kinds of mistakes for different groups. That's the conflict between fairness measures in practice.",
   "source": SRC["compas"]["title"], "url": SRC["compas"]["url"]},
  {"title": "Amazon's experimental recruiting tool (reported 2018)",
   "body": "Reuters reported that Amazon built a tool from 2014 to rate job applicants. Trained on about 10 years of résumés, mostly from men, it penalized résumés containing the word \"women's\" and downgraded graduates of two all-women's colleges. Amazon edited out those terms but couldn't be sure the system wouldn't find other ways to discriminate. The team was disbanded in early 2017. Sources said recruiters looked at its recommendations but never relied on them alone.",
   "lesson": "Historical data teaches historical patterns. Fixing the obvious proxies doesn't prove the rest are gone, so outcome testing has to continue.",
   "source": SRC["amazon"]["title"], "url": SRC["amazon"]["url"]},
 ],
 "code": [
  code("c22_fairness.py", "Selection rates, the four-fifths ratio and equal opportunity",
       "Made-up outcomes for two groups of 100 applicants. The script computes each group's selection rate and true positive rate.",
       "Group B is selected at half Group A's rate, well under four-fifths. Qualified people in Group B are also selected less often, so the equal opportunity gap points the same way."),
 ],
 "terms": [
  {"term": "Proxy variable", "definition": "A feature that closely tracks a protected attribute, such as ZIP code tracking race."},
  {"term": "Demographic parity", "definition": "Groups are selected at similar rates."},
  {"term": "Equal opportunity", "definition": "Among people who truly qualify, groups are selected at similar rates (equal true positive rates)."},
  {"term": "Equalized odds", "definition": "Groups have similar true positive rates and similar false positive rates."},
  {"term": "Adverse impact", "definition": "A selection practice that disadvantages a group. US guidelines use the four-fifths rule as a first screen."},
 ],
 "check": [
  {"q": "Group A is selected at 60% and Group B at 42%. Does the four-fifths rule flag this?", "a": "Yes. 42 ÷ 60 = 0.70, below 0.80, which is generally treated as evidence of adverse impact."},
  {"q": "Why can't a team simply satisfy every fairness measure at once?", "a": "Kleinberg et al. proved that, outside highly constrained special cases, common fairness conditions can't all hold together. Teams must choose and document."},
  {"q": "What did the COMPAS analysis show about overall accuracy?", "a": "It was similar across groups, yet the types of errors differed sharply between them."},
 ],
 "sources": [SRC["hardt"], SRC["kleinberg"], SRC["cfr1607"], SRC["compas"], SRC["amazon"]],
}

L["2.3"] = {
 "sections": [
  {"title": "Start from harms", "body":
   "AI risk management starts by asking what could go wrong for people, the business and other systems. Then you estimate how likely each harm is and how bad it would be. In NIST AI RMF terms, Map establishes the context and the risks, Measure analyzes and tracks them, and Manage prioritizes and acts on them (NIST AI RMF Core).\n\n"
   "Autonomy changes the picture. A model that only suggests has a person between it and the harm. An agent that acts can cause harm directly, and the more systems it connects to, the larger the blast radius."},
  {"title": "Tiers decide the controls", "body":
   "Organizations group AI uses into risk tiers so controls are proportionate. A low tier might need an inventory entry and basic testing. A high tier might need bias testing, red teaming, human approval of actions and sign-off from a senior owner.\n\n"
   "Some regulations require a specific assessment. Under the EU AI Act, public bodies, private bodies providing public services, and deployers of creditworthiness or life and health insurance pricing systems must assess the impact on fundamental rights before using a high-risk system (EU AI Act, Art. 27)."},
  {"title": "Treat, record and revisit", "body":
   "The four treatments are mitigate, transfer, avoid and accept. Acceptance must come from a business owner with the authority to accept it, and it should be written down.\n\n"
   "AI risk doesn't stay still. Reassess when the model is updated, when monitoring shows drift, when a new data source or new use is added, when a new vulnerability is published and after any incident."},
 ],
 "examples": [
  {"title": "Illustrative scenario: Same model, different risk",
   "scenario": "A summarization model is used internally to summarize policies. Another team wants to connect the same model to an agent that can issue customer refunds.",
   "takeaway": "The model hasn't changed, but the risk has. Acting on money with no person in between raises impact and autonomy, so the second use needs its own assessment and stronger controls."},
  {"title": "Illustrative scenario: Who signs?",
   "scenario": "Testing shows a chatbot sometimes gives wrong refund policy answers. The engineering lead wants to accept the risk to hit a launch date.",
   "takeaway": "The accountable business owner accepts business risk, in writing, after seeing the evidence. Engineering can recommend, but shouldn't accept it on the business's behalf."},
 ],
 "cases": [
  {"title": "Zillow Offers shuts down (2021)",
   "body": "On November 2, 2021, Zillow said it would close Zillow Offers, its program that bought homes directly from sellers, and lay off about 25% of staff, roughly 2,000 people. CEO Rich Barton said \"the unpredictability in forecasting home prices far exceeds what we anticipated.\" The company reported a write-down of more than $500 million tied to the shutdown and an adjusted Homes segment loss of $380.1 million for the quarter.",
   "lesson": "When a business depends on forecasts, forecasting risk is business risk. Set limits on exposure, watch for changing conditions and decide in advance what would make you stop.",
   "source": SRC["zillow"]["title"], "url": SRC["zillow"]["url"]},
 ],
 "code": [
  code("c23_risk.py", "A simple risk register with tiers",
       "Each use gets a likelihood and impact score from 1 to 5. A use that acts on its own moves up one tier. A reassessment check follows.",
       "The scales and cut-offs are examples. Each organization sets its own, documents them and applies them the same way every time."),
 ],
 "terms": [
  {"term": "Blast radius", "definition": "How far harm can spread if a system fails or is misused."},
  {"term": "Risk tier", "definition": "A level, such as low, medium or high, that decides how much testing and oversight a use needs."},
  {"term": "Risk acceptance", "definition": "A documented decision by an authorized owner to live with a remaining risk."},
  {"term": "Reassessment trigger", "definition": "An event, such as a model update or incident, that requires reviewing a risk again."},
 ],
 "check": [
  {"q": "In the NIST AI RMF, which function analyzes and tracks identified risks?", "a": "Measure. Map identifies context and risks, and Manage prioritizes and responds."},
  {"q": "Name three events that should trigger an AI risk reassessment.", "a": "Any three of: model update, drift, new data source, new use, new vulnerability, incident."},
  {"q": "Why does giving a model the ability to act raise its risk tier?", "a": "There's no person between the output and the harm, and the harm can spread through every connected system."},
 ],
 "sources": [SRC["nistcore"], SRC["aiact"], SRC["zillow"]],
}

L["2.4"] = {
 "sections": [
  {"title": "Data rules follow the data", "body":
   "Personal data, health data, financial data and export-controlled data keep their legal obligations when they're used to train a model. If regulated data gets into a training set, the dataset, and possibly the model trained on it, may need to be handled under the same rules. Removing data from a trained model is much harder than keeping it out, so classification belongs before the pipeline."},
  {"title": "Lawful basis and public data", "body":
   "Under privacy law, using personal data needs a lawful basis, and data being publicly visible doesn't supply one. In 2024, Italy's regulator found OpenAI had trained ChatGPT on users' data without first identifying an adequate legal basis (Garante decision, reported by Lewis Silkin).\n\n"
   "Copyright and licensing of training data are also unsettled in many places. Check the license of every dataset, record where data came from, and get legal advice before relying on fair use or similar exceptions."},
  {"title": "Retention and deletion", "body":
   "Set how long training data, prompts and logs are kept, and delete them on schedule. Record the consent or other lawful basis at the point of collection, so you can show it later. Plan for deletion requests that touch data already used in training."},
 ],
 "examples": [
  {"title": "Illustrative scenario: Fine-tuning on support tickets",
   "scenario": "A team wants to fine-tune a model on three years of customer support tickets. Some tickets contain email addresses, card numbers and identity numbers pasted in by customers.",
   "takeaway": "Run classification before training, remove or mask regulated fields, and confirm the privacy notice covers this use. Once the data is in the model's weights, cleaning it up is far harder."},
  {"title": "Illustrative scenario: \"It's on the internet\"",
   "scenario": "A developer proposes scraping public social media profiles to train a model that matches faces to names.",
   "takeaway": "Public availability isn't a lawful basis, and facial data used to identify people is biometric data, a special category under GDPR. This plan needs legal review before any data is collected."},
 ],
 "cases": [
  {"title": "Clearview AI fined €30.5 million in the Netherlands (2024)",
   "body": "On May 16, 2024, the Dutch data protection authority fined Clearview AI €30.5 million. It found Clearview had no legal basis for processing the personal data of people in the Netherlands, that the biometric data involved is a special category under GDPR Article 9, that people weren't properly informed, and that access requests went unanswered. It also issued four orders to stop the violations, each backed by penalties for non-compliance.",
   "lesson": "Biometric data is among the most protected kinds of data. Building an AI product on personal data without a lawful basis creates large, ongoing liability.",
   "source": SRC["clearview"]["title"], "url": SRC["clearview"]["url"]},
 ],
 "code": [
  code("c24_gate.py", "A classification gate before training",
       "Before records enter a training set, a check looks for email addresses, US Social Security numbers and card numbers. Card matches are confirmed with the Luhn checksum to cut false alarms.",
       "Patterns like these only catch obvious cases. Real pipelines add stronger detectors, named-entity recognition and human review, but the idea is the same: hold data before it enters the model."),
 ],
 "terms": [
  {"term": "Lawful basis", "definition": "The legal ground, such as consent or legitimate interest, that permits processing personal data."},
  {"term": "Special category data", "definition": "GDPR's most protected data, including health and biometric data used to identify someone."},
  {"term": "Regulatory contamination", "definition": "When regulated data enters a dataset or model, so its obligations may extend to the whole artifact."},
  {"term": "Data provenance", "definition": "A record of where data came from, under what terms, and how it was changed."},
 ],
 "check": [
  {"q": "Does public availability of personal data make it lawful to train on?", "a": "No. A lawful basis is still needed, and licenses and copyright may also apply."},
  {"q": "Why classify data before the training pipeline rather than after?", "a": "Removing data from a trained model is far harder than keeping it out in the first place."},
  {"q": "What kind of GDPR data was at the center of the Clearview fine?", "a": "Biometric data, which is a special category under Article 9."},
 ],
 "sources": [SRC["garante"], SRC["clearview"]],
}

L["2.5"] = {
 "sections": [
  {"title": "Accountability stays with you", "body":
   "Buying an AI service moves work to a provider, not responsibility. If the provider's model leaks your customers' data or gives harmful answers, your organization still answers for it. Due diligence and the contract are how you manage that."},
  {"title": "What to ask and what to sign", "body":
   "Ask for independent evidence such as SOC 2 reports or ISO/IEC 27001 or 42001 certificates, model documentation, a list of subprocessors and clear data use terms. The most important question: will the provider use your prompts or data to train its models?\n\n"
   "Put the answers in the contract: security commitments, incident notification within a set time, audit rights, where data is stored, and deletion of your data when the contract ends."},
  {"title": "Know your components", "body":
   "A software bill of materials (SBOM) lists the components inside software. An AI bill of materials (AIBOM) extends this to models and datasets. CycloneDX version 1.5, released June 26, 2023, added support for machine learning bills of materials (CycloneDX v1.5 announcement). It has component types for machine learning models and for data, and a model card section for details such as the task and training datasets (CycloneDX AI use case)."},
  {"title": "Shared responsibility", "body":
   "The provider secures its platform, infrastructure and model. You secure your data, user access, prompts, integrations and how the output is used. Confidential computing and trusted execution environments (TEEs) can protect data while it's being processed, which helps when you can't fully trust the host."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The training clause",
   "scenario": "A vendor's standard terms say customer inputs \"may be used to improve our services.\" Your legal team is about to sign.",
   "takeaway": "That wording could allow training on your confidential data. Ask for an explicit no-training commitment, or an opt-out, in the contract before you sign."},
  {"title": "Illustrative scenario: The vendor's breach",
   "scenario": "Your AI provider has a security incident. You learn about it from the news two weeks later.",
   "takeaway": "Your own notification duties may already be running. Contracts should require notification within a set number of hours and cooperation with your investigation."},
 ],
 "cases": [
  {"title": "ChatGPT data exposure from an open-source bug (2023)",
   "body": "On March 20, 2023, OpenAI took ChatGPT offline after some users could see other users' chat titles. The cause was a bug in redis-py, an open-source Redis client library. About 1.2% of ChatGPT Plus subscribers active in a nine-hour window may have had payment details shown to another user: name, email, payment address, card type, the last four card digits and expiry date. Full card numbers weren't exposed. OpenAI patched the bug, added checks that cached data matched the requesting user and notified affected users.",
   "lesson": "Your provider's dependencies are part of your supply chain. Ask how providers manage them, and make sure the contract covers incident notification.",
   "source": SRC["openai"]["title"], "url": SRC["openai"]["url"]},
 ],
 "code": [
  code("c25_aibom.py", "A minimal AI bill of materials",
       "A CycloneDX record for a third-party model and the dataset it was trained on. The model card links the model to its training data.",
       "We checked this output against the official CycloneDX 1.5 JSON schema, and it passed with no errors. Real AIBOMs add hashes, licenses, suppliers and more model card detail."),
 ],
 "terms": [
  {"term": "SBOM", "definition": "Software bill of materials: a list of the components and versions inside software."},
  {"term": "AIBOM", "definition": "AI bill of materials: an SBOM extended to models, datasets and their relationships."},
  {"term": "Subprocessor", "definition": "A third party your provider uses to process your data."},
  {"term": "Shared responsibility", "definition": "The split of security duties between the provider and the customer."},
  {"term": "TEE", "definition": "Trusted execution environment: protected hardware that keeps data private while it's processed."},
 ],
 "check": [
  {"q": "What's the most important data question to ask an AI provider?", "a": "Whether it uses your prompts or data to train its models, and whether that's barred in the contract."},
  {"q": "Which CycloneDX version added machine learning bills of materials?", "a": "Version 1.5, released June 26, 2023."},
  {"q": "In the ChatGPT March 2023 incident, where did the bug come from?", "a": "An open-source library, redis-py, that the service depended on."},
 ],
 "sources": [SRC["cdx15"], SRC["cdxml"], SRC["openai"]],
}

L["2.6"] = {
 "sections": [
  {"title": "Three levels of human involvement", "body":
   "Human-in-the-loop means a person approves before an action takes effect. Human-on-the-loop means the system acts while a person monitors and can step in. Human-out-of-the-loop means no one oversees it in real time. The higher the impact, the closer the person should be."},
  {"title": "What real oversight requires", "body":
   "For high-risk systems, the EU AI Act says the people overseeing them must be able to understand the system's capacities and limits, stay aware of automation bias, correctly interpret its output, decide not to use or to override its output, and stop it with a \"stop\" button or similar procedure (EU AI Act, Art. 14(4)(a)–(e)). Deployers must give oversight to people with the necessary competence, training and authority, and the support they need (EU AI Act, Art. 26(2)).\n\n"
   "In practice, name the roles who can intervene, override and sign off, and keep records: model documentation, decision logs and exception records."},
  {"title": "Shadow AI", "body":
   "Shadow AI is AI used without approval, such as staff pasting work into a personal chatbot account. Detect it with proxy and CASB logs and expense reports. Then respond with a clear policy and an approved alternative. A ban with no alternative tends to push use out of sight."},
  {"title": "Synthetic content", "body":
   "Providers of systems that generate synthetic audio, images, video or text must mark the output in a machine-readable way so it can be detected as AI-generated. Deployers who publish deepfakes must disclose that the content is artificial (EU AI Act, Art. 50(2), (4)).\n\nThese duties apply from August 2, 2026 (EU AI Act, Art. 113). Generators already on the market before that date have until December 2, 2026 to add machine-readable marking (EU AI Act, Art. 111(4))."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The rubber stamp",
   "scenario": "Claims staff must review every AI fraud flag, but they have 30 seconds per case and are measured on speed. They approve 99.8% of flags.",
   "takeaway": "That's human-in-the-loop on paper only. Real oversight needs time, training, authority to disagree and tracking of how often reviewers override the model."},
  {"title": "Illustrative scenario: Finding shadow AI",
   "scenario": "Proxy logs show the finance team uploading large amounts of data to an unapproved chatbot site every month-end.",
   "takeaway": "Talk to the team, find out what job they're doing, and give them an approved tool that does it safely. Then update the policy and keep monitoring."},
 ],
 "cases": [
  {"title": "The Dutch childcare benefits scandal (fined 2021)",
   "body": "The Dutch Tax Administration used applicants' nationality in deciding on childcare benefits, and an automated risk system treated non-Dutch nationality as a risk factor. Tens of thousands of parents were wrongly ordered to repay benefits, often for minor errors, and many families were pushed into financial ruin. The cabinet resigned in January 2021. In December 2021, the Dutch data protection authority fined the Tax Administration €2.75 million, calling the processing \"unlawful, discriminatory and therefore improper.\"",
   "lesson": "People in the loop didn't stop the harm. Oversight needs bias testing, a way for affected people to challenge decisions and staff with the authority to question the system.",
   "source": SRC["dutch"]["title"], "url": SRC["dutch"]["url"]},
 ],
 "code": [
  code("c26_shadow.py", "Spotting shadow AI in proxy logs",
       "A few made-up proxy log lines are checked against a list of generative AI sites and the organization's approved tools.",
       "Detection is only the first step. The response is a conversation and an approved alternative, not just a block."),
 ],
 "terms": [
  {"term": "Human-in-the-loop", "definition": "A person approves each action before it takes effect."},
  {"term": "Human-on-the-loop", "definition": "The system acts on its own while a person monitors and can intervene."},
  {"term": "Automation bias", "definition": "The tendency to trust automated output too much, even when it's wrong."},
  {"term": "Shadow AI", "definition": "AI tools used without the organization's approval or oversight."},
  {"term": "Deepfake", "definition": "AI-generated or manipulated media that falsely appears real."},
 ],
 "check": [
  {"q": "Name two abilities Article 14(4) of the EU AI Act says overseers must have.", "a": "Any two of: understand the system's capacities and limits, stay aware of automation bias, interpret output correctly, override or disregard output, and stop the system."},
  {"q": "Why is banning AI tools on its own a weak response to shadow AI?", "a": "It pushes use out of sight. Pair detection with an approved alternative and a clear policy."},
  {"q": "Who must disclose a deepfake under Article 50(4)?", "a": "The deployer that publishes it."},
 ],
 "sources": [SRC["aiact"], SRC["art14"], SRC["dutch"], SRC["dutchiapp"]],
}

L["2.7"] = {
 "sections": [
  {"title": "What the law now asks", "body":
   "Since the 2026 amendments, the EU AI Act says providers and deployers \"shall take measures to support the development of AI literacy\" of their staff and others operating AI systems on their behalf. They must consider people's technical knowledge, experience, education and training, and the context of use. The Act adds that this \"does not require\" guaranteeing any specific level of AI literacy for any individual (EU AI Act, Art. 4(1)). Older materials may quote the earlier wording about ensuring \"a sufficient level\" of literacy.\n\n"
   "For high-risk systems, the bar is higher: the people assigned to oversight need the necessary competence, training and authority (EU AI Act, Art. 26(2))."},
  {"title": "Build it as a program", "body":
   "NIST SP 800-50 Rev. 1, published in September 2024, describes a life cycle approach to building a cybersecurity and privacy learning program. It ties learning to behavior change and to a culture that supports risk management, and it includes ways to measure and improve the program (NIST SP 800-50r1).\n\n"
   "For AI, start with a skills assessment, then tailor content by role. Developers need secure integration and testing. Operators need monitoring and incident handling. Executives need risk decisions and accountability. Everyone needs acceptable use, data handling and how to report a concern."},
  {"title": "Measure behavior, not attendance", "body":
   "Completion rates show who sat through training, not what changed. Better measures are fewer policy violations, more AI issues reported, better results in simulations and fewer secrets pasted into prompts. A rise in reported issues is often a good sign: people know what to look for and trust the process."},
 ],
 "examples": [
  {"title": "Illustrative scenario: One course for everyone",
   "scenario": "A company gives all staff the same one-hour AI awareness video. Developers then ship a chatbot with no prompt injection testing.",
   "takeaway": "General awareness doesn't teach developers secure integration. Role-based training would have covered injection testing for the people building the system."},
  {"title": "Illustrative scenario: Reading the numbers",
   "scenario": "After training, 97% of staff completed the course and reports of AI issues went from 4 to 19 a quarter. A manager worries the reports mean things got worse.",
   "takeaway": "More reports usually mean people now recognize problems and know where to send them. Look at whether the underlying violations went down."},
 ],
 "cases": [
  {"title": "A deepfake video call costs Arup $25 million (2024)",
   "body": "In early 2024, an employee in engineering firm Arup's Hong Kong office joined a video call with deepfakes of the company's CFO and other staff. After initially setting aside his suspicions, he made 15 transfers totaling HK$200 million, about US$25.6 million. He realized it was a scam after checking with the UK head office. Arup said its internal systems weren't compromised.",
   "lesson": "AI makes social engineering more convincing. Training should teach staff to verify unusual requests through a separate, known channel, however real the caller looks.",
   "source": SRC["arup"]["title"], "url": SRC["arup"]["url"]},
 ],
 "code": [
  code("c27_measure.py", "Completion rate versus behavior",
       "Made-up numbers for one training program, before and after. Completion is high, but the useful signal is in the behavior measures.",
       "Fewer secrets pasted and fewer simulation failures show real change. More reported issues is usually good news, as the second scenario explains."),
 ],
 "terms": [
  {"term": "AI literacy", "definition": "The skills and understanding people need to use and oversee AI appropriately in their role."},
  {"term": "Role-based training", "definition": "Training tailored to what each role builds, runs or decides."},
  {"term": "Skills gap analysis", "definition": "Comparing the skills people have with the skills their role needs."},
  {"term": "Behavioral metric", "definition": "A measure of what people actually do, such as violations or reports, rather than whether they attended."},
 ],
 "check": [
  {"q": "Under the amended Article 4, must an organization guarantee a specific level of AI literacy for each person?", "a": "No. It must take measures to support AI literacy; the article says it does not require guaranteeing a specific level for any individual."},
  {"q": "Which NIST publication covers building a cybersecurity and privacy learning program?", "a": "NIST SP 800-50 Rev. 1 (September 2024)."},
  {"q": "Why is a 98% completion rate weak evidence that training works?", "a": "It measures attendance, not behavior. Look at violations, reports and simulation results."},
 ],
 "sources": [SRC["aiact"], SRC["omnibus"], SRC["sp80050"], SRC["arup"]],
}
