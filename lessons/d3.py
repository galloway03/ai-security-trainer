"""Domain 3 lesson enrichment. Code snippets are read from lessons/code and were executed to capture output.

Every factual claim names its source in parentheses, and each source below was opened and checked.
Worked examples are made up for teaching and are titled "Illustrative scenario".
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from d1 import code  # same runner: executes the snippet and stores its real output

SRC = {
    "gdpr4": {"title": "GDPR Article 4: Definitions", "url": "https://gdpr-text.com/read/article-4/"},
    "rec26": {"title": "GDPR Recital 26: Not applicable to anonymous data", "url": "https://gdpr-info.eu/recitals/no-26/"},
    "meta": {"title": "Data Protection Commission (Ireland): conclusion of inquiry into Meta Ireland (May 22, 2023)", "url": "https://dataprotection.ie/en/news-media/press-releases/Data-Protection-Commission-announces-conclusion-of-inquiry-into-Meta-Ireland"},
    "netflix": {"title": "Narayanan & Shmatikov, How To Break Anonymity of the Netflix Prize Dataset (arXiv cs/0610105)", "url": "https://arxiv.org/abs/cs/0610105"},
    "census": {"title": "US Census Bureau: Modernizing Privacy Protections for the 2020 Census (April 2021)", "url": "https://census.gov/newsroom/blogs/random-samplings/2021/04/modernizing_privacy.html"},
    "poison": {"title": "Carlini et al., Poisoning Web-Scale Training Datasets is Practical (arXiv 2302.10149, 2023)", "url": "https://arxiv.org/abs/2302.10149v1"},
    "collapse": {"title": "Shumailov et al., AI models collapse when trained on recursively generated data (Nature, 2024)", "url": "https://ideas.repec.org/a/nat/nature/v631y2024i8022d10.1038_s41586-024-07566-y.html"},
    "extract": {"title": "Carlini et al., Extracting Training Data from Large Language Models (arXiv 2012.07805)", "url": "https://arxiv.org/abs/2012.07805"},
    "wiz": {"title": "Wiz: 38TB of data accidentally exposed by Microsoft AI researchers (Sept 18, 2023)", "url": "https://wiz.io/blog/38-terabytes-of-private-data-accidentally-exposed-by-microsoft-ai-researchers"},
    "sp80088": {"title": "NIST SP 800-88 Rev. 2: Guidelines for Media Sanitization (Sept 2025)", "url": "https://csrc.nist.gov/pubs/sp/800/88/r2/final"},
    "sp80088faq": {"title": "NIST SP 800-88 Rev. 2 FAQ", "url": "https://csrc.nist.gov/files/pubs/sp/800/88/r2/final/docs/sp800-88r2-faq.pdf"},
    "modelcards": {"title": "Mitchell et al., Model Cards for Model Reporting (arXiv 1810.03993)", "url": "https://arxiv.org/abs/1810.03993v2"},
    "knight": {"title": "SEC press release 2013-222: SEC charges Knight Capital with violations of market access rule (Oct 16, 2013)", "url": "https://www.sec.gov/news/press-release/2013-222"},
    "tramer": {"title": "Tramèr et al., Stealing Machine Learning Models via Prediction APIs (arXiv 1609.02943)", "url": "https://arxiv.org/abs/1609.02943v1"},
    "llama": {"title": "The Register: Meta's LLaMA model leaks online (March 8, 2023)", "url": "https://www.theregister.com/2023/03/08/meta_llama_ai_leak"},
    "jfrog": {"title": "JFrog: Data scientists targeted by malicious Hugging Face ML models with silent backdoor (Feb 27, 2024)", "url": "https://jfrog.com/blog/data-scientists-targeted-by-malicious-hugging-face-ml-models-with-silent-backdoor/"},
    "pickle": {"title": "Python documentation: pickle (security warning)", "url": "https://docs.python.org/3/library/pickle.html"},
}

L = {}

L["3.1"] = {
 "sections": [
  {"title": "Who is accountable for the data", "body":
   "Data governance starts with clear roles. The data owner is accountable for a dataset and decides its classification. The steward looks after quality and day-to-day use. The custodian runs the systems and controls that protect it.\n\n"
   "Privacy law adds its own roles. Under GDPR, the controller \"determines the purposes and means\" of processing, and the processor processes personal data \"on behalf of the controller\" (GDPR, Art. 4(7)–(8)). A company using an AI vendor to process customer data is usually the controller, and the vendor is usually the processor."},
  {"title": "Lineage: where did this come from?", "body":
   "AI multiplies copies of data. One source table can become a cleaned dataset, a set of embeddings, a fine-tuned model and an evaluation set. Lineage records link each of these back to its sources.\n\n"
   "Lineage is what lets you answer hard questions quickly: which models were trained on a dataset that turned out to be poisoned, or which artifacts hold a person's data when they ask for erasure. Classification labels should follow the data, so a model trained on confidential data is treated as confidential too."},
  {"title": "Where data may live", "body":
   "Sovereignty and residency rules limit where data can be stored or processed, and transfers out of a region need a legal basis. For AI this includes training jobs, fine-tuning, vector databases and logs, which teams often run in whatever region has spare GPUs."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The erasure request",
   "scenario": "A customer asks a company to erase their data. The CRM record is deleted, but the data was also used to build a cleaned dataset, embeddings and a support model.",
   "takeaway": "Without lineage, nobody knows which artifacts still hold the data. With lineage, the team can list every affected dataset and model and decide what to delete, rebuild or retrain."},
  {"title": "Illustrative scenario: Spare GPUs abroad",
   "scenario": "An EU team's training queue is long, so an engineer copies a customer dataset to a US region with free capacity.",
   "takeaway": "That copy is a cross-border transfer, and it needs a legal basis before it happens. Residency rules should be enforced by policy and technical controls, not left to individual choices."},
 ],
 "cases": [
  {"title": "Meta fined €1.2 billion over EU–US data transfers (2023)",
   "body": "On May 22, 2023, Ireland's Data Protection Commission announced a €1.2 billion fine against Meta Ireland. It found Meta had breached GDPR Article 46(1) by continuing to transfer Facebook users' personal data to the US after the EU Court of Justice's Schrems II ruling, relying on standard contractual clauses that didn't address the risks the court identified. Meta was ordered to suspend future transfers within five months and bring its processing into line within six months. The fine followed a binding decision by the European Data Protection Board.",
   "lesson": "Where data goes is a governance decision with real penalties. AI pipelines that move data between regions need the same transfer checks as any other system.",
   "source": SRC["meta"]["title"], "url": SRC["meta"]["url"]},
 ],
 "code": [
  code("c31_lineage.py", "Lineage for erasure and labels",
       "A small lineage map links datasets, embeddings and models to their sources. The script finds everything built from one source and works out each artifact's label.",
       "Each derived artifact takes the strictest label of its sources. The FAQ model doesn't appear because it was built only from public data."),
 ],
 "terms": [
  {"term": "Data owner", "definition": "The person accountable for a dataset, who decides its classification and who may use it."},
  {"term": "Data steward", "definition": "The person who manages a dataset's quality and day-to-day use."},
  {"term": "Data custodian", "definition": "The person or team that runs the systems and controls that protect data."},
  {"term": "Controller / processor", "definition": "Under GDPR, the controller decides why and how personal data is processed; the processor processes it on the controller's behalf."},
  {"term": "Data lineage", "definition": "A record of where data came from and what was built from it."},
 ],
 "check": [
  {"q": "Who decides a dataset's classification: the owner, steward or custodian?", "a": "The owner. The steward manages quality and use, and the custodian implements the controls."},
  {"q": "Why should a model trained on confidential data be labeled confidential?", "a": "The model can carry or reveal what it learned, so the source label follows the data into derived artifacts."},
  {"q": "What GDPR article did Meta breach in the 2023 transfer decision?", "a": "Article 46(1), on transfers subject to appropriate safeguards."},
 ],
 "sources": [SRC["gdpr4"], SRC["meta"]],
}

L["3.2"] = {
 "sections": [
  {"title": "Collect less, use it for what you said", "body":
   "Privacy by design means building privacy in from the start: a lawful basis and clear purpose for each use, collecting only what's needed and keeping it only as long as needed. For AI, minimization is the strongest control, because data that never enters a training set can't leak from the model."},
  {"title": "Anonymous, pseudonymous or neither", "body":
   "Pseudonymized data can't be linked to a person \"without the use of additional information\" kept separately (GDPR, Art. 4(5)). It's still personal data, because the link can be restored (GDPR, Recital 26). Tokenization works the same way: whoever holds the token vault can reverse it.\n\n"
   "Truly anonymous data falls outside GDPR (GDPR, Recital 26). But the test is whether a person can be identified using \"all the means reasonably likely to be used\" (GDPR, Recital 26), and that's a high bar. Removing names often isn't enough, as the Netflix case below shows."},
  {"title": "Differential privacy", "body":
   "Differential privacy adds carefully measured random noise so results reveal very little about any one person. The privacy-loss budget, often written as epsilon, sets the trade-off. The US Census Bureau describes it as a dial between accuracy and privacy, and adopted differential privacy for the 2020 Census because older protection methods could no longer stand up to modern re-identification (Census Bureau, 2021). A smaller epsilon means more noise and stronger privacy."},
  {"title": "Sector rules", "body":
   "GDPR covers personal data of people in the EU. In the US, HIPAA covers protected health information, and vendors handling it for covered entities need business associate agreements. PCI DSS covers payment card data, which should be kept out of prompts and training data entirely."},
 ],
 "examples": [
  {"title": "Illustrative scenario: \"We hashed the emails\"",
   "scenario": "A team replaces customer emails with hashes before training and calls the dataset anonymous.",
   "takeaway": "Anyone with the list of emails can hash them and match the records, so this is pseudonymization at best. The data is still personal data and needs the same protection."},
  {"title": "Illustrative scenario: Choosing epsilon",
   "scenario": "An analytics team wants exact counts. The privacy team wants a small epsilon.",
   "takeaway": "There's no free setting: more accuracy means less privacy. The choice should be documented, approved and based on how sensitive the data is and who will see the results."},
 ],
 "cases": [
  {"title": "Re-identifying the Netflix Prize data (2006–2008)",
   "body": "Netflix released movie ratings from about 500,000 subscribers with names removed. Researchers Arvind Narayanan and Vitaly Shmatikov showed that an attacker needs only a small amount of background knowledge about a subscriber to pick out that person's record. Using public IMDb ratings, they matched known users to their Netflix records, exposing apparent political preferences and other sensitive information.",
   "lesson": "Removing names doesn't make rich data anonymous. Ratings, purchases and other behavior can act as a fingerprint.",
   "source": SRC["netflix"]["title"], "url": SRC["netflix"]["url"]},
 ],
 "code": [
  code("c32_dp.py", "Differential privacy on a count",
       "The same count is released five times at three privacy settings. Laplace noise is scaled by 1 ÷ epsilon.",
       "At epsilon 0.1 the answers vary by several people, which hides whether any one person is in the data. At epsilon 10 they are nearly exact, which protects very little."),
 ],
 "terms": [
  {"term": "Data minimization", "definition": "Collecting and keeping only the data needed for a stated purpose."},
  {"term": "Pseudonymization", "definition": "Replacing identifiers so data can't be linked to a person without separately held information. Still personal data."},
  {"term": "Anonymization", "definition": "Processing data so a person can no longer be identified by any means reasonably likely to be used. Outside GDPR's scope."},
  {"term": "Differential privacy", "definition": "Adding measured noise so results reveal very little about any individual."},
  {"term": "Epsilon (privacy-loss budget)", "definition": "The setting that trades accuracy for privacy. Smaller means stronger privacy."},
 ],
 "check": [
  {"q": "Is pseudonymized data still personal data under GDPR?", "a": "Yes. Recital 26 says it should be treated as information about an identifiable person."},
  {"q": "In differential privacy, does a smaller epsilon mean more or less privacy?", "a": "More privacy, because more noise is added."},
  {"q": "What did the Netflix Prize research show?", "a": "That a small amount of outside knowledge can re-identify people in a dataset with names removed."},
 ],
 "sources": [SRC["gdpr4"], SRC["rec26"], SRC["census"], SRC["netflix"]],
}

L["3.3"] = {
 "sections": [
  {"title": "Training data is an attack surface", "body":
   "A model learns whatever its data teaches. Poisoning can lower overall accuracy, or plant a backdoor that only triggers on a chosen input, leaving normal test scores unchanged. Clean-label attacks use examples that look correctly labeled, so manual review may not catch them."},
  {"title": "Web-scale data is easier to poison than it looks", "body":
   "Many large datasets are lists of web links rather than copies of the content. Carlini and colleagues showed that content behind those links can change after the dataset is published, so later downloads can differ from what the curators saw. They estimated they could have poisoned 0.01% of the LAION-400M or COYO-700M datasets for about $60. A second attack targets datasets built from periodic snapshots of crowd-sourced sites such as Wikipedia (Carlini et al., 2023). The authors notified dataset maintainers and proposed low-cost defenses."},
  {"title": "Integrity controls", "body":
   "Limit who can change datasets and labels. Record hashes of every file and verify them before each training run. Keep signed, versioned snapshots so you can identify a bad version and roll back to a clean one. Validate data and track its provenance before training, not after deployment."},
  {"title": "Synthetic data and memorization", "body":
   "Training models on the output of other models, generation after generation, can cause model collapse, where \"tails of the original content distribution disappear\" (Shumailov et al., Nature, 2024). Label synthetic data and check its quality before use.\n\n"
   "Models can also memorize and repeat training records. Researchers extracted hundreds of verbatim sequences from GPT-2, including names, phone numbers and email addresses, some of which appeared in only one training document, and found larger models more vulnerable (Carlini et al., 2020)."},
 ],
 "examples": [
  {"title": "Illustrative scenario: A clean test score",
   "scenario": "A vendor's fine-tuned classifier scores 98% on the test set. A red team finds that adding one rare phrase to any input makes it return \"approved\".",
   "takeaway": "That's a backdoor. High accuracy on normal data doesn't rule one out, so provenance checks and targeted testing are needed."},
  {"title": "Illustrative scenario: Who changed the labels?",
   "scenario": "Model accuracy drops after a retrain. Nobody can say which labels changed, because the dataset is overwritten in place.",
   "takeaway": "With versioned, hashed snapshots the team could compare versions, find the changed records and retrain from the last clean version."},
 ],
 "cases": [
  {"title": "Poisoning web-scale datasets for about $60 (2023)",
   "body": "Carlini and colleagues described two practical poisoning attacks. Split-view poisoning exploits the fact that web content can change after a dataset of links is published. Frontrunning poisoning targets datasets that snapshot crowd-sourced content, needing only a short window to inject malicious examples. They estimated that 0.01% of LAION-400M or COYO-700M could have been poisoned for about $60, and said their attacks could poison 10 popular datasets.",
   "lesson": "If you don't control the data, verify it. Check that what you downloaded matches what was reviewed, and track where every source came from.",
   "source": SRC["poison"]["title"], "url": SRC["poison"]["url"]},
 ],
 "code": [
  code("c33_manifest.py", "A hash manifest catches changed training data",
       "Hashes of each training file are recorded, then checked before training. One label is changed in between.",
       "A changed hash doesn't say what changed or why, but it stops training on data nobody approved. Signing the manifest protects the hashes themselves."),
 ],
 "terms": [
  {"term": "Data poisoning", "definition": "Tampering with training data to degrade a model or plant hidden behavior."},
  {"term": "Backdoor", "definition": "Hidden behavior that only appears when a specific trigger is in the input."},
  {"term": "Clean-label attack", "definition": "Poisoning with examples that look correctly labeled."},
  {"term": "Label flipping", "definition": "Changing labels on training examples to mislead the model."},
  {"term": "Model collapse", "definition": "Loss of rare patterns when models are trained repeatedly on model-generated data."},
 ],
 "check": [
  {"q": "Why doesn't a high test score rule out a backdoor?", "a": "A backdoor only activates on its trigger, so normal test data behaves as expected."},
  {"q": "What does split-view poisoning exploit?", "a": "Web content changing after a dataset of links is published, so later downloads differ from what curators reviewed."},
  {"q": "What happens to the \"tails\" of a data distribution in model collapse?", "a": "They disappear: rare patterns are lost over generations of training on generated data."},
 ],
 "sources": [SRC["poison"], SRC["collapse"], SRC["extract"]],
}

L["3.4"] = {
 "sections": [
  {"title": "Find the data first", "body":
   "AI spreads data across new places: training buckets, feature stores, vector databases, notebooks and prompt logs. Data security posture management (DSPM) tools discover and classify data across cloud stores so you know what you're protecting. Data loss prevention (DLP) for AI inspects prompts and outputs, and semantic filters look at meaning, not just patterns like card numbers."},
  {"title": "Encrypt in every state, and guard the keys", "body":
   "Encrypt data at rest, in transit and, where needed, in use with trusted execution environments. Keys deserve as much care as data: keep them in a key management service, use customer-managed keys (BYOK) where required, rotate them and separate the people who manage keys from those who use the data. Keep secrets such as API keys and storage tokens in a vault, never in code or notebooks."},
  {"title": "Sanitize when you're done", "body":
   "Deleting a file doesn't remove the data. NIST SP 800-88 Rev. 2, published September 2025, describes three sanitization methods: clear, purge and destroy (NIST SP 800-88r2 FAQ). Cryptographic erase, which destroys the keys that protect encrypted data, counts as purge only when prerequisites are met. For example, no sensitive data can have been stored in plaintext before the keys were set up, and the keys must be permanently destroyed. NIST notes it's often the only workable purge method in the cloud (NIST SP 800-88r2 FAQ)."},
 ],
 "examples": [
  {"title": "Illustrative scenario: A link for a partner",
   "scenario": "A researcher shares a storage link with a partner so they can download a model. The link grants access to the whole storage account and never expires.",
   "takeaway": "Share only what's needed, read-only, with a short expiry, from a separate account used just for sharing. Scan code repositories for leaked tokens."},
  {"title": "Illustrative scenario: Retiring a vector database",
   "scenario": "A cloud vector database holding customer data is being shut down. The team can't physically destroy the provider's drives.",
   "takeaway": "If the data was encrypted from the start under keys the team controls, destroying those keys (cryptographic erase) is the practical way to purge it. Record the evidence."},
 ],
 "cases": [
  {"title": "Microsoft AI researchers expose 38 TB through a storage token (2023)",
   "body": "Microsoft's AI research team published open-source image recognition models on GitHub with a download link containing an Azure storage token. The token covered the entire storage account, not just the models. It granted full control, and its expiry had been extended to 2051. Wiz found it exposed 38 TB of private data, including backups of two employees' workstations with secrets, private keys, passwords and over 30,000 internal Teams messages. Because the models used Python's pickle format, an attacker with write access could have planted malicious code in them. Wiz reported it on June 22, 2023, and Microsoft revoked the token two days later.",
   "lesson": "AI research moves large amounts of data quickly, and one over-scoped token can expose all of it. Scope access tightly, set short expiries and scan for leaked secrets.",
   "source": SRC["wiz"]["title"], "url": SRC["wiz"]["url"]},
 ],
 "code": [
  code("c34_cryptoerase.py", "Cryptographic erase in a few lines",
       "Data is encrypted with a key. Once the key is gone, the stored data can't be read, even though the encrypted bytes remain.",
       "This shows the idea only. Real cryptographic erase follows NIST's prerequisites, such as FIPS 140 validated cryptography for federal agencies, no earlier plaintext copies and keys permanently destroyed. The encrypted text shown changes every run."),
 ],
 "terms": [
  {"term": "DSPM", "definition": "Data security posture management: tools that find and classify data across cloud stores."},
  {"term": "DLP", "definition": "Data loss prevention: controls that detect and block sensitive data leaving where it should be."},
  {"term": "BYOK", "definition": "Bring your own key: the customer controls the encryption keys a cloud service uses."},
  {"term": "Cryptographic erase", "definition": "Making encrypted data unreadable by destroying its keys."},
  {"term": "Clear, purge, destroy", "definition": "NIST's three sanitization methods, in rising order of strength."},
 ],
 "check": [
  {"q": "Is deleting a file a form of sanitization?", "a": "No. The data can usually still be recovered. Use clear, purge or destroy as NIST describes."},
  {"q": "When does cryptographic erase count as purge under NIST SP 800-88r2?", "a": "Only when its prerequisites are met, such as no sensitive data stored in plaintext before the keys were set up, and the keys being permanently destroyed."},
  {"q": "What made the Microsoft storage token so dangerous?", "a": "It covered the whole storage account, granted full control and didn't expire for decades."},
 ],
 "sources": [SRC["sp80088"], SRC["sp80088faq"], SRC["wiz"]],
}

L["3.5"] = {
 "sections": [
  {"title": "Every model has an owner and a record", "body":
   "Model governance answers what's allowed to run, who's accountable for it and how it changes. Each model needs a named owner, a risk classification and an approval path that fits its tier. The model registry is the source of truth: if a model isn't approved there, it doesn't go to production."},
  {"title": "Model cards", "body":
   "Model cards were proposed in 2018 as short documents that go with a trained model. They report how the model performs, including across different groups, the contexts it's intended for and how it was evaluated (Mitchell et al., 2018). The authors argue that models used in high-impact areas such as employment, education, medicine and law enforcement especially need this documentation. Reviewers use model cards to decide whether a model fits a proposed use."},
  {"title": "Deploy, monitor, roll back", "body":
   "A secure deployment pipeline validates and packages the model, checks it matches the approved version, manages credentials and sanitizes inputs and outputs. After release, monitor for drift, bias and unusual behavior. Keep tested update and rollback procedures so a bad release can be reversed quickly, and keep audit trails of what ran when."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The quick fix",
   "scenario": "An engineer retrains a fraud model on a weekend and swaps it into production directly to fix a false-positive spike.",
   "takeaway": "Even an urgent change should go through the registry: record the version, test it, get approval, then deploy, with the old version ready to restore."},
  {"title": "Illustrative scenario: Wrong use for the model",
   "scenario": "A team wants to use a sentiment model, documented for product reviews in English, to score employee messages in several languages.",
   "takeaway": "The model card's intended-use section shows this is outside what the model was built and tested for. It needs new evaluation, or a different model."},
 ],
 "cases": [
  {"title": "Knight Capital's 45-minute deployment failure (2012)",
   "body": "This wasn't an AI system, but it's a well-documented lesson in deployment control. On August 1, 2012, a defective order router at Knight Capital, the result of an old code change and a late-July deployment, sent more than 4 million orders in 45 minutes while trying to fill 212 customer orders. Knight lost more than $460 million. The SEC found the firm lacked adequate deployment and testing controls and written procedures for responding to technology incidents, and fined it $12 million.",
   "lesson": "Automated systems can do enormous damage very fast. Controlled deployment, verification of what's actually running and a practiced response plan apply to models too.",
   "source": SRC["knight"]["title"], "url": SRC["knight"]["url"]},
 ],
 "code": [
  code("c35_registry.py", "A registry gate before deployment",
       "A deployment step only allows a model that is in the registry, approved, owned, documented and byte-for-byte the version that was approved.",
       "The hash check catches a file that changed after approval. A model nobody registered is blocked by default."),
 ],
 "terms": [
  {"term": "Model registry", "definition": "The authoritative list of models, versions, owners and approval status."},
  {"term": "Model card", "definition": "A short document describing a model's intended use, performance, limitations and evaluation."},
  {"term": "Rollback", "definition": "Restoring the previous known-good version after a bad release."},
  {"term": "Drift", "definition": "A change in data or behavior over time that makes a model less accurate or fair."},
 ],
 "check": [
  {"q": "What should happen to a model that isn't approved in the registry?", "a": "It shouldn't be deployed. The registry is the source of truth for what may run."},
  {"q": "Name three things a model card reports.", "a": "Intended uses, performance (including across groups) and how it was evaluated."},
  {"q": "What did the SEC find Knight Capital lacked?", "a": "Adequate deployment and testing controls, and written procedures for responding to technology incidents."},
 ],
 "sources": [SRC["modelcards"], SRC["knight"]],
}

L["3.6"] = {
 "sections": [
  {"title": "CIA for the model itself", "body":
   "Models are assets. Their weights can be costly to produce, their behavior can be tampered with and their service can be overloaded. Apply confidentiality, integrity and availability to each."},
  {"title": "Confidentiality: weights and extraction", "body":
   "Restrict and log access to model weights, encrypt them and limit who can download them. Insider access matters as much as outside attack.\n\n"
   "A model can also be copied through its API. Tramèr and colleagues showed that an attacker with only query access could extract logistic regression, neural network and decision tree models with near-perfect fidelity, including from BigML and Amazon Machine Learning. Returning confidence values made this easier. Hiding them helped, but the authors found it still allowed potentially harmful extraction (Tramèr et al., 2016). So pair output limits with rate limits, quotas and monitoring for systematic queries."},
  {"title": "Integrity and availability", "body":
   "Protect integrity with signed and hashed model files and version control, so you can prove what's running. Watermarking marks a model or its outputs; fingerprinting helps prove a model is yours.\n\n"
   "Protect availability with rate limits, quotas and graceful degradation, such as falling back to a simpler model or a queue when demand spikes."},
 ],
 "examples": [
  {"title": "Illustrative scenario: Encrypted, yet copied",
   "scenario": "A company encrypts its model weights at rest and assumes the model is safe. A competitor sends a million varied queries through the public API and trains a look-alike model on the answers.",
   "takeaway": "Encryption at rest doesn't stop extraction through the API. Rate limits, quotas, less detailed outputs and query monitoring do."},
  {"title": "Illustrative scenario: Surge day",
   "scenario": "A product launch sends traffic to 20 times normal. The model service starts timing out for everyone.",
   "takeaway": "Per-client quotas and a planned fallback keep the service usable and stop one client from starving the rest."},
 ],
 "cases": [
  {"title": "Meta's LLaMA weights leak (2023)",
   "body": "In February 2023, Meta shared its LLaMA language model with selected researchers under a noncommercial research license, granting access case by case. Soon after, someone posted details on 4chan for downloading the full model by peer-to-peer file sharing, and download instructions later appeared on GitHub. Meta said some people had tried to get around its approval process. The largest version was about 220 GB.",
   "lesson": "Once weights leave your control, you can't take them back. Access approval needs to be backed by technical controls and monitoring, and insiders with legitimate access are part of the threat model.",
   "source": SRC["llama"]["title"], "url": SRC["llama"]["url"]},
 ],
 "code": [
  code("c36_extraction.py", "Spotting extraction-style query patterns",
       "Made-up API logs for three keys. The script counts queries and how many are unique for each key.",
       "Normal apps repeat common requests. Huge volumes of almost entirely unique, systematic inputs are a warning sign worth a closer look. The thresholds here are examples."),
 ],
 "terms": [
  {"term": "Model extraction", "definition": "Copying a model's behavior by querying it and training a substitute on the answers."},
  {"term": "Watermarking", "definition": "Embedding a detectable mark in a model or its outputs."},
  {"term": "Fingerprinting", "definition": "Identifying traits that help prove a model is yours."},
  {"term": "Graceful degradation", "definition": "Keeping a reduced service running instead of failing completely."},
 ],
 "check": [
  {"q": "Does encrypting weights at rest stop model extraction?", "a": "No. Extraction happens through the API. Use rate limits, quotas, output limits and monitoring."},
  {"q": "Did hiding confidence values fully stop extraction in Tramèr et al.?", "a": "No. It made extraction harder but still allowed potentially harmful attacks."},
  {"q": "How was access to LLaMA controlled before the leak?", "a": "Case-by-case approval for researchers under a noncommercial license."},
 ],
 "sources": [SRC["tramer"], SRC["llama"]],
}

L["3.7"] = {
 "sections": [
  {"title": "You inherit what you download", "body":
   "Public datasets and pre-trained models save time, but they arrive with risks you didn't create and can't easily see: poisoned or mislabeled data, personal information, unclear licenses and hidden backdoors."},
  {"title": "Some model files run code when loaded", "body":
   "Many models are saved with Python's pickle format. Python's own documentation warns that pickle \"is not secure\" and that malicious pickle data can \"execute arbitrary code during unpickling\" (Python docs). Loading an untrusted model file can therefore run an attacker's code on your machine. Formats that store only data, such as safetensors, avoid this, and tools can inspect a pickle without running it."},
  {"title": "Verify before you trust", "body":
   "Use trusted registries, check publishers, and verify hashes and signatures before loading. Scan model files for malware and unsafe code. Load third-party models in an isolated environment first. Ask vendors how they source data, train models and secure their pipeline, and keep a record of every external model and dataset you use."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The popular model",
   "scenario": "A developer downloads a model with thousands of downloads from a public hub and loads it on a laptop that has production credentials.",
   "takeaway": "Popularity isn't verification. Check the publisher and hash, prefer safe formats, scan the file and load it in an isolated environment with no access to secrets."},
  {"title": "Illustrative scenario: Whose data is this?",
   "scenario": "A team finds a public dataset that's perfect for fine-tuning. It has no license file, and some rows contain names and phone numbers.",
   "takeaway": "No license means no clear right to use it, and personal data brings privacy duties. Don't use it until legal review and data checks are done."},
 ],
 "cases": [
  {"title": "Malicious models on Hugging Face (2024)",
   "body": "On February 27, 2024, JFrog reported finding about 100 models on Hugging Face with real malicious payloads. In one, an attacker used pickle's __reduce__ method to inject code into a PyTorch model file, so the code ran as soon as the model was loaded. That payload opened a reverse shell, giving the attacker remote access to the victim's machine. JFrog noted that Hugging Face flags unsafe pickle models but doesn't block them, and recommended safetensors, scanning models before use and caution with untrusted sources.",
   "lesson": "A model file can be malware. Scan and verify models before loading, and prefer formats that can't run code.",
   "source": SRC["jfrog"]["title"], "url": SRC["jfrog"]["url"]},
 ],
 "code": [
  code("c37_pickle.py", "Why pickle files are risky, and how to scan one",
       "A harmless stand-in for a malicious model: loading it runs a print command. First, a scan lists risky instructions without loading the file.",
       "The scan uses pickletools, which reads the file without running it. Opcodes like REDUCE and STACK_GLOBAL can call functions on load. Real scanners check which functions are called; never load untrusted pickle files to find out."),
 ],
 "terms": [
  {"term": "Pickle", "definition": "Python's object serialization format. Loading a pickle can run code."},
  {"term": "Safetensors", "definition": "A model file format that stores data only, so loading it doesn't run code."},
  {"term": "Provenance", "definition": "Where a model or dataset came from and how it was made."},
  {"term": "Typosquatting", "definition": "Publishing a look-alike name so people download the wrong package or model."},
 ],
 "check": [
  {"q": "Why can loading a model file be dangerous?", "a": "Formats like pickle can run code when loaded, so a malicious file can run the attacker's code."},
  {"q": "Is a model with many downloads on a public hub safe to load?", "a": "Not necessarily. Verify the publisher, hashes and format, and scan it first."},
  {"q": "What did JFrog recommend after finding malicious models?", "a": "Using safetensors, scanning models before use and being cautious with untrusted sources."},
 ],
 "sources": [SRC["pickle"], SRC["jfrog"]],
}
