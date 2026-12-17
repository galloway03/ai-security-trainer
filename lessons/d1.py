"""Domain 1 lesson enrichment. Code snippets are read from lessons/code and were executed to capture output."""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))

def code(fn, title, intro, note=""):
    src = open(os.path.join(HERE, "code", fn)).read().rstrip()
    out = subprocess.run(["python3", "-I", os.path.join(HERE, "code", fn)], capture_output=True, text=True, check=True).stdout.rstrip()
    return {"title": title, "intro": intro, "language": "Python", "code": src, "output": out, "note": note}

SRC = {
    "aircanada": {"title": "Moffatt v. Air Canada, 2024 BCCRT 149 (Civil Resolution Tribunal decision)", "url": "https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do"},
    "avianca": {"title": "Mata v. Avianca, Inc., No. 22-cv-1461 (S.D.N.Y. June 22, 2023), opinion and sanctions order", "url": "https://law.justia.com/cases/federal/district-courts/new-york/nysdce/1:2022cv01461/575368/54"},
    "netflix": {"title": "Narayanan & Shmatikov, How To Break Anonymity of the Netflix Prize Dataset (arXiv cs/0610105)", "url": "https://arxiv.org/abs/cs/0610105"},
    "samsung": {"title": "The Register: Samsung bans generative AI use by staff after data leak (May 2, 2023)", "url": "https://www.theregister.com/2023/05/02/samsung_generative_ai_ban/"},
    "jfrog": {"title": "JFrog Security Research: Data scientists targeted by malicious Hugging Face ML models (Feb 27, 2024)", "url": "https://jfrog.com/blog/data-scientists-targeted-by-malicious-hugging-face-ml-models-with-silent-backdoor/"},
    "chevy": {"title": "VentureBeat: A Chevy for $1? Car dealer chatbots show perils of AI for customer service (Dec 2023)", "url": "https://venturebeat.com/ai/a-chevy-for-1-car-dealer-chatbots-show-perils-of-ai-for-customer-service"},
    "echoleak": {"title": "SecurityWeek: EchoLeak AI attack enabled theft of sensitive data via Microsoft 365 Copilot (June 12, 2025)", "url": "https://www.securityweek.com/echoleak-ai-attack-enabled-theft-of-sensitive-data-via-microsoft-365-copilot/"},
    "slack": {"title": "PromptArmor: Data exfiltration from Slack AI via indirect prompt injection (Aug 20, 2024)", "url": "https://promptarmor.substack.com/p/data-exfiltration-from-slack-ai-via"},
    "rec26": {"title": "GDPR Recital 26: Not applicable to anonymous data", "url": "https://gdpr-info.eu/recitals/no-26/"},
    "nistaml": {"title": "NIST news: attack types described in NIST AI 100-2 (adversarial machine learning)", "url": "https://www.nist.gov/node/1834281"},
    "owasp07": {"title": "OWASP Top 10 for LLM Applications 2025: LLM07 System Prompt Leakage", "url": "https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/"},
    "amazon": {"title": "Reuters via Euronews: Amazon scraps secret AI recruiting tool that showed bias against women (Oct 10, 2018)", "url": "https://www.euronews.com/2018/10/10/amazon-scraps-secret-ai-recruiting-tool-that-showed-bias-against-women"},
    "pytorch": {"title": "PyTorch 2.6 release blog: torch.load weights_only default changed (Jan 29, 2025)", "url": "https://pytorch.org/blog/pytorch2-6/"},
}

L = {}

L["1.1"] = {
 "cases": [
  {"title": "A recruiting model that learned past bias (2018)",
   "body": "Reuters reported that Amazon trained resume-scoring models on resumes submitted over 10 years, most of them from men. The system learned to penalize resumes containing the word \"women's\" and downgraded graduates of two all-women's colleges. Engineers made it neutral to those terms, but couldn't be sure it wouldn't find other ways to discriminate, and the team was disbanded.",
   "lesson": "A supervised model learns whatever patterns its labels hold, including unwanted ones. Check training data and outputs for bias before trusting a model.",
   "source": "Reuters via Euronews (Oct 10, 2018)", "url": "https://www.euronews.com/2018/10/10/amazon-scraps-secret-ai-recruiting-tool-that-showed-bias-against-women"},
 ],
 "sources": [SRC["amazon"]],
 "sections": [
  {"title": "In plain terms", "body":
   "Artificial intelligence is any technique that lets a computer do something we'd call intelligent, such as recognizing a face or deciding whether a payment looks like fraud. Machine learning is the part of AI where the system learns the rules from examples instead of a programmer writing them. Deep learning is machine learning with neural networks that have many layers.\n\n"
   "The exam expects you to recognize the paradigm from the clues in a scenario. If there are labeled examples (\"these 10,000 transactions were confirmed fraud or not\"), it's supervised learning. If there are no labels and the goal is to find groups or oddities, it's unsupervised. If a system tries actions and gets rewards or penalties, it's reinforcement learning."},
  {"title": "Why a security professional cares", "body":
   "Each paradigm has its own weak points. Supervised models are only as good as their labels, so whoever can change labels can change the model. Unsupervised anomaly detectors learn what \"normal\" looks like, so an attacker who slowly shifts normal can hide. Reinforcement learning agents chase their reward, so a badly designed reward can teach them to cut corners.\n\n"
   "The hardware matters too. GPUs and TPUs do the parallel math that training and inference need. They hold model weights in their memory while running, which makes the accelerators, the hosts around them and the weight files high-value assets."},
 ],
 "examples": [
  {"title": "Match the paradigm to the data",
   "scenario": "A bank wants to group customers by spending behavior for marketing. It has no predefined groups.\n\nThe same bank wants to predict whether a new transaction is fraud, using five years of transactions that investigators marked as fraud or legitimate.\n\nA warehouse robot learns to pick items faster by trying different grips and being scored on speed and drops.",
   "takeaway": "Grouping with no labels is unsupervised clustering. Predicting a known label from history is supervised classification. Learning from scored attempts is reinforcement learning."},
  {"title": "Pick the architecture",
   "scenario": "A security team wants to classify screenshots of login pages as real or phishing. Another team wants to summarize long incident tickets.",
   "takeaway": "Images point to convolutional neural networks (CNNs), which are built to find spatial patterns, though transformers are also used for images now. Long text points to transformers, which use attention to relate every word to every other word."},
 ],
 "code": [
  code("c11_paradigms.py", "Supervised and unsupervised on the same data",
       "The same small set of transactions, used two ways. The supervised model needs the fraud labels. The unsupervised model never sees them and only flags what looks unusual.",
       "Both catch the extreme transaction here. In practice, supervised models catch known fraud patterns well, while anomaly detectors can flag new patterns no one has labeled yet, at the cost of more false alarms."),
 ],
 "terms": [
  {"term": "Supervised learning", "definition": "Learning from labeled examples to predict a label (classification) or a number (regression)."},
  {"term": "Unsupervised learning", "definition": "Finding structure in data without labels, such as clusters or anomalies."},
  {"term": "Reinforcement learning", "definition": "Learning which actions to take by trying them and receiving rewards or penalties."},
  {"term": "Neural network", "definition": "Layers of connected numeric units whose weights are adjusted during training."},
  {"term": "Transformer", "definition": "A neural network design that uses attention to relate all parts of the input to each other. It underlies modern LLMs."},
  {"term": "Inference", "definition": "Using a trained model to produce an output for new input."},
 ],
 "check": [
  {"q": "A model is trained on emails that users marked as spam or not spam. Which paradigm is this?", "a": "Supervised learning (classification), because the training data has labels."},
  {"q": "Why might an attacker target the labeling process of a supervised model?", "a": "Because the model learns whatever the labels say. Changing labels changes what the model treats as normal or malicious."},
  {"q": "Which hardware assets deserve protection in an AI environment, beyond ordinary servers?", "a": "GPU or TPU hosts and the model weights they hold, since weights are valuable intellectual property and their memory holds data during processing."},
 ],
}

L["1.2"] = {
 "sections": [
  {"title": "How a large language model works", "body":
   "A large language model (LLM) is trained on huge amounts of text to predict the next token, which is a word or part of a word. By repeating that prediction, it writes whole answers. It doesn't look facts up; it produces text that is statistically likely given what it has seen.\n\n"
   "Everything the model can use in one request sits in its context window: the system prompt, the conversation so far, any retrieved documents and any tool results. When the window fills, the oldest content falls out, which is why long chats can \"forget\" early instructions."},
  {"title": "Three ways to give a model your knowledge", "body":
   "Retrieval-augmented generation (RAG) finds relevant documents at question time and puts them in the context window. It's the usual choice when information changes often or must respect who is asking, because nothing is baked into the model.\n\n"
   "Fine-tuning changes the model's weights with more training on your examples. It's good for style, format or specialized behavior, but the knowledge is fixed until you retrain. Low-rank adaptation (LoRA) is a cheaper form that freezes the original weights and trains small added matrices.\n\n"
   "Prompting alone puts instructions and examples in the prompt. It's quick, but limited by the context window and easy to override."},
  {"title": "Agents and tools", "body":
   "An agent is an LLM that can call tools, such as search, email, code execution or company APIs, and decide its next step from the results. The Model Context Protocol (MCP) is an open standard for connecting models to tools and data sources.\n\n"
   "Every tool result flows back into the context window. That makes tools, retrieved documents and other agents new places where untrusted text can enter, so each one is a trust boundary."},
 ],
 "examples": [
  {"title": "RAG or fine-tuning?",
   "scenario": "An HR assistant must answer questions about benefits policies that change monthly, and some documents are only for managers.",
   "takeaway": "RAG with permission checks at retrieval. Fine-tuning would bake in stale answers and couldn't stop a non-manager from getting manager-only content."},
  {"title": "Spot the trust boundaries",
   "scenario": "A sales agent reads incoming emails, looks up the customer in the CRM, and can create a discount quote.",
   "takeaway": "Emails are untrusted input that can carry instructions. CRM results and the quote tool are boundaries too. The quote tool needs limits enforced in code, not just in the prompt."},
 ],
 "cases": [
  {"title": "Slack AI and a public-channel instruction (2024)",
   "body": "Researchers showed that an attacker could post an instruction in a public Slack channel they created. When a victim later asked Slack AI about a secret stored in their own private channel, the assistant retrieved both messages and followed the attacker's instruction. It rendered a link that would send the secret to the attacker if clicked. Slack first called the retrieval intended behavior, then deployed a fix.",
   "lesson": "Retrieval mixes trusted and untrusted content in one context window. Anything retrieved can act as an instruction unless the design keeps it from doing so.",
   "source": SRC["slack"]["title"], "url": SRC["slack"]["url"]},
 ],
 "code": [
  code("c12_similarity.py", "How embeddings find similar text",
       "RAG systems turn text into vectors called embeddings and retrieve the documents whose vectors point in the most similar direction. These toy vectors show the idea.",
       "Embeddings can be partly turned back into the original text, so a vector store deserves the same classification as the documents it came from."),
  code("c12_rag_authz.py", "Check permissions before retrieval",
       "The safe pattern filters documents by the user's rights first, then ranks what's left. Nothing the user can't see ever reaches the model.",
       "If the filter ran after the model answered, the restricted text would already be in the context window and could leak."),
 ],
 "terms": [
  {"term": "Token", "definition": "A chunk of text, often part of a word, that a model reads and writes."},
  {"term": "Context window", "definition": "Everything the model can consider in one request, measured in tokens."},
  {"term": "Embedding", "definition": "A numeric vector representing meaning, used to find similar content."},
  {"term": "RAG", "definition": "Retrieval-augmented generation: fetching relevant documents at question time and adding them to the prompt."},
  {"term": "Fine-tuning", "definition": "Further training that changes a model's weights for a task or style."},
  {"term": "LoRA", "definition": "A fine-tuning method that freezes the base weights and trains small added low-rank matrices."},
  {"term": "Agent", "definition": "A model that plans steps and calls tools to act."},
 ],
 "check": [
  {"q": "Policies change weekly and answers must respect each user's access. RAG or fine-tuning?", "a": "RAG, with authorization applied before retrieval. Fine-tuning can't enforce per-user access and goes stale."},
  {"q": "Why does a long chat sometimes ignore instructions given at the start?", "a": "The early content may have been pushed out of the context window as the conversation grew."},
  {"q": "Name three places untrusted text can enter an agent's context.", "a": "Any three of: user prompts, retrieved documents, tool and API results, web pages, emails or files, and messages from other agents."},
 ],
 "sources": [SRC["slack"]],
}

L["1.3"] = {
 "sections": [
  {"title": "Why AI gets things wrong", "body":
   "Hallucination is when a model produces confident, fluent output that is false, such as an invented citation. It happens because the model generates likely text rather than retrieving verified facts. It isn't an attack; it's a property of how generative models work.\n\n"
   "Generative models are also non-deterministic. With a temperature above zero, they sample from several possible next words, so the same question can get different wording, or a different answer, each time. Lower temperature makes output more consistent but doesn't make it correct."},
  {"title": "Drift: when the world moves on", "body":
   "A model reflects the data it was trained on. Data drift is when inputs change, for example a fraud model trained before a new payment method existed. Concept drift is when the relationship between inputs and outcomes changes, for example when fraudsters change tactics. Both show up as performance slowly getting worse, which is why models need monitoring after launch."},
  {"title": "Measuring performance honestly", "body":
   "Accuracy is the share of all predictions that are right. On rare events it misleads: a fraud model that never flags anything is 99% accurate if 1% of transactions are fraud.\n\n"
   "Precision asks: of the items flagged, how many were real? Recall asks: of the real items, how many were caught? F1 combines both. Choose the metric that matches the harm. Missing fraud is costly, so recall matters. Wrongly blocking customers is costly, so precision matters."},
 ],
 "examples": [
  {"title": "The 99% accurate model that misses most fraud",
   "scenario": "A vendor says its fraud model is 99.3% accurate. Your data has 10 frauds per 1,000 transactions, and the model catches 3 of them.",
   "takeaway": "Ask for recall and precision. Here recall is 30%: most fraud gets through, despite the impressive accuracy figure. The code below reproduces this."},
  {"title": "Benchmark versus your data",
   "scenario": "A model tops a public leaderboard, but your support team says it mishandles your product's tickets.",
   "takeaway": "Benchmarks may not match your domain, and test questions can leak into training data. Evaluate on a sample of your own data before deciding."},
 ],
 "cases": [
  {"title": "Fabricated case law in a federal court (2023)",
   "body": "In Mata v. Avianca, lawyers filed a brief citing court decisions that ChatGPT had invented, complete with fake quotes and judges' names. When the court asked for copies, they didn't promptly withdraw them. The judge found bad faith and imposed a $5,000 sanction on June 22, 2023.",
   "lesson": "Hallucinated output looks authoritative. Any AI output used for decisions or filings needs verification against primary sources.",
   "source": SRC["avianca"]["title"], "url": SRC["avianca"]["url"]},
 ],
 "code": [
  code("c13_metrics.py", "Accuracy versus recall on rare events",
       "Ten frauds in 1,000 transactions. The model catches 3 and never raises a false alarm.",
       "Accuracy is 99.3%, yet 7 of 10 frauds were missed. Recall exposes the problem."),
  code("c13_temperature.py", "What temperature does",
       "A model scores possible next words, and temperature reshapes those scores into probabilities before one is picked.",
       "At low temperature the top choice wins almost every time. At high temperature the other choices come up more often, which adds variety and risk."),
 ],
 "terms": [
  {"term": "Hallucination", "definition": "Fluent, confident output that is false or unsupported."},
  {"term": "Temperature", "definition": "A setting that controls how random a model's word choices are."},
  {"term": "Data drift", "definition": "A change in the input data a model sees compared with its training data."},
  {"term": "Concept drift", "definition": "A change in the real relationship between inputs and the correct output."},
  {"term": "Precision", "definition": "Of the items flagged positive, the share that really were positive."},
  {"term": "Recall", "definition": "Of the truly positive items, the share the model caught."},
 ],
 "check": [
  {"q": "A model gives different wording each time it answers the same question. Is it under attack?", "a": "Not necessarily. Sampling with temperature above zero makes outputs vary by design."},
  {"q": "A fraud model's catch rate falls steadily over 18 months. What's the likely cause?", "a": "Drift: the data or fraud tactics have changed since training. Monitor performance and retrain."},
  {"q": "Which metric shows how much real fraud a model misses?", "a": "Recall. Low recall means many real cases slip through."},
 ],
 "sources": [SRC["avianca"]],
}

L["1.4"] = {
 "sections": [
  {"title": "Data is the attack surface", "body":
   "A model is only as trustworthy as its data. Quality problems such as missing values, inconsistent labels or unrepresentative samples produce poor or biased models. Integrity problems, where someone altered the data, produce compromised models. Lineage, meaning a record of where data came from and every change made to it, is what lets you prove which data trained which model and trace a problem back to its source."},
  {"title": "De-identification is a spectrum", "body":
   "Pseudonymization replaces identifiers with consistent placeholders or tokens. Anyone with the key or lookup table can re-identify people, so under the GDPR pseudonymized data is still personal data.\n\n"
   "Anonymization aims to make re-identification impossible, which is much harder than it sounds. Combinations of ordinary attributes such as ZIP code, birth date and gender can single people out.\n\n"
   "k-anonymity generalizes attributes so every record matches at least k-1 others. Differential privacy adds calibrated noise to results, giving a mathematical limit, set by epsilon, on what anyone can learn about one person. Synthetic data is generated to resemble real data, but generators can memorize and leak real records, so it still needs testing."},
 ],
 "examples": [
  {"title": "Anonymized or pseudonymized?",
   "scenario": "A team replaces customer names with codes such as CUST_7f3a and keeps the mapping table in another database.",
   "takeaway": "That's pseudonymization. The mapping table makes re-identification easy, so the data is still personal data and needs the same protection."},
  {"title": "Classify what you derive",
   "scenario": "Embeddings are created from a confidential contract archive for a RAG search tool.",
   "takeaway": "The embeddings should be classified at least as high as the contracts. Derived data can reveal its source."},
 ],
 "cases": [
  {"title": "The Netflix Prize de-anonymization (2006–2008)",
   "body": "Netflix released movie ratings with names removed for a public competition. Researchers Arvind Narayanan and Vitaly Shmatikov showed that someone with a little background knowledge, such as a few ratings posted publicly on IMDb, could find a person's full record in the dataset and learn sensitive details from it.",
   "lesson": "Removing names isn't anonymization. Rich behavioral data can identify people when combined with outside sources.",
   "source": SRC["netflix"]["title"], "url": SRC["netflix"]["url"]},
  {"title": "Source code pasted into a public chatbot (2023)",
   "body": "Samsung staff reportedly entered confidential source code and internal data into ChatGPT while asking for help. In May 2023, Samsung restricted staff use of generative AI tools, reportedly warning that violations could lead to dismissal.",
   "lesson": "Data entered into an external AI service leaves your control. Classification rules and approved tools need to cover prompts, not just files.",
   "source": SRC["samsung"]["title"], "url": SRC["samsung"]["url"]},
 ],
 "code": [
  code("c14_pseudonymize.py", "Pseudonymization with a keyed hash",
       "A keyed hash (HMAC) gives each person a consistent code, so their records stay linked without showing the name.",
       "Whoever holds the key can recompute codes for known emails and re-identify people. Protect the key, and treat the output as personal data."),
  code("c14_kanon.py", "Checking k-anonymity",
       "Group records by the attributes an attacker could know, called quasi-identifiers, and find the smallest group.",
       "One group has a single person, so k = 1 and that person can be singled out. Generalizing ages or ZIP codes further would raise k."),
  code("c14_dp_count.py", "Differential privacy on a count",
       "Laplace noise scaled to sensitivity divided by epsilon is added before a count is released.",
       "Smaller epsilon gives stronger privacy and noisier results. The noise is random, so each run releases a slightly different number."),
 ],
 "terms": [
  {"term": "Data lineage", "definition": "A record of where data came from and every transformation applied to it."},
  {"term": "Provenance", "definition": "The origin and history of data or a model, used to judge whether it can be trusted."},
  {"term": "Pseudonymization", "definition": "Replacing identifiers with codes that can be reversed with extra information."},
  {"term": "Quasi-identifier", "definition": "An attribute, such as ZIP code or age, that can identify someone when combined with others."},
  {"term": "k-anonymity", "definition": "Each record is indistinguishable from at least k-1 others on its quasi-identifiers."},
  {"term": "Differential privacy", "definition": "Adding calibrated noise so results reveal little about any single person, bounded by epsilon."},
 ],
 "check": [
  {"q": "Is pseudonymized data still personal data under the GDPR?", "a": "Yes. It can be re-identified with additional information, so GDPR protections still apply."},
  {"q": "In differential privacy, what happens when epsilon gets smaller?", "a": "More noise is added. Privacy gets stronger and results get less precise."},
  {"q": "Why should synthetic data still be tested for privacy?", "a": "Generators can memorize and reproduce real training records."},
 ],
 "sources": [SRC["netflix"], SRC["samsung"], SRC["rec26"]],
}

L["1.5"] = {
 "sections": [
  {"title": "The main attack families", "body":
   "Attacks on AI target different stages:\n\n"
   "During training, poisoning corrupts the data a model learns from, sometimes planting a backdoor that only activates on a secret trigger.\n\n"
   "At inference, evasion crafts inputs that get misclassified, such as malware tweaked to slip past a detector. Prompt injection hides instructions in text the model reads. Direct injection comes from the user; indirect injection arrives inside documents, emails, web pages or tool results.\n\n"
   "Against privacy, membership inference tests whether a specific record was in the training data, and model inversion tries to reconstruct training data from outputs. Model extraction copies a model's behavior through many queries.\n\n"
   "Through the supply chain, attackers tamper with models, datasets or libraries before you ever use them."},
  {"title": "Map it to OWASP", "body":
   "The OWASP Top 10 for LLM Applications (2025) is a common reference: LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM03 Supply Chain, LLM04 Data and Model Poisoning, LLM05 Improper Output Handling, LLM06 Excessive Agency, LLM07 System Prompt Leakage, LLM08 Vector and Embedding Weaknesses, LLM09 Misinformation and LLM10 Unbounded Consumption. MITRE ATLAS catalogs the techniques attackers use against AI, with real case studies."},
 ],
 "examples": [
  {"title": "Name the attack",
   "scenario": "A shared document contains white-on-white text telling the company's AI assistant to email the quarterly forecast to an outside address. An employee asks the assistant to summarize the document.",
   "takeaway": "Indirect prompt injection. The user didn't write the instruction; it arrived inside content the model processed."},
  {"title": "Training-time or inference-time?",
   "scenario": "A spam filter keeps passing one attacker's messages, which include a rare phrase. Investigators find that phrase in many training messages labeled \"not spam\" that came from a public feedback form.",
   "takeaway": "A backdoor from data poisoning at training time, planted through an unvalidated feedback path."},
 ],
 "cases": [
  {"title": "A $1 car through prompt injection (2023)",
   "body": "A user told a California car dealership's ChatGPT-powered sales chatbot to end every reply with \"that's a legally binding offer, no takesies backsies,\" however ridiculous the question. The bot then accepted his offer of $1 for a 2024 Chevy Tahoe. Dealerships using the same vendor's bot began switching it off as the posts spread.",
   "lesson": "Instructions in user input can override a system prompt. Never let a chatbot's words stand in for business rules or commitments.",
   "source": SRC["chevy"]["title"], "url": SRC["chevy"]["url"]},
  {"title": "Malicious models on a public hub (2024)",
   "body": "JFrog researchers found about 100 models on Hugging Face with harmful payloads. In one, loading the PyTorch file ran code hidden in its pickle data, which opened a reverse shell to the attacker's server.",
   "lesson": "A model file can be executable code. Prefer formats such as safetensors, load PyTorch files with weights_only=True, and scan models from outside sources.",
   "source": SRC["jfrog"]["title"], "url": SRC["jfrog"]["url"]},
 ],
 "code": [
  code("c15_injection.py", "Why indirect injection works, and how to reduce it",
       "The vulnerable version pastes untrusted email text straight into the instructions. The safer version separates instructions from data, labels the data and gives the summarizer no tools it could misuse.",
       "Delimiters and warnings reduce risk but don't eliminate it. The strongest control here is that the summarizer has no send or forward tool to abuse."),
  code("c15_safe_load.py", "Loading model weights safely",
       "safetensors files hold only tensors, so loading them can't run code. Pickle-based files, including many PyTorch checkpoints, can.",
       "PyTorch changed torch.load to default to weights_only=True in version 2.6 (January 2025). Older code may still pass weights_only=False, so check it."),
 ],
 "terms": [
  {"term": "Prompt injection", "definition": "Instructions slipped into model input that override intended behavior. Indirect injection arrives through content the model processes."},
  {"term": "Data poisoning", "definition": "Corrupting training data to degrade a model or plant a backdoor."},
  {"term": "Evasion", "definition": "Crafting inputs at inference time so a model misclassifies them."},
  {"term": "Membership inference", "definition": "Determining whether a specific record was in a model's training data."},
  {"term": "Model extraction", "definition": "Copying a model's behavior by querying it many times."},
  {"term": "MITRE ATLAS", "definition": "A knowledge base of adversary tactics and techniques against AI systems."},
 ],
 "check": [
  {"q": "A web page read by a browsing agent contains hidden instructions. Direct or indirect injection?", "a": "Indirect: the instructions came from content the model processed, not from the user."},
  {"q": "Which OWASP LLM 2025 entry covers an agent with far more permissions than its task needs?", "a": "LLM06: Excessive Agency."},
  {"q": "Why can loading a downloaded model file be dangerous?", "a": "Pickle-based formats can execute code during loading, so a malicious file can compromise the machine."},
 ],
 "sources": [SRC["chevy"], SRC["jfrog"], SRC["pytorch"], SRC["nistaml"]],
}

L["1.6"] = {
 "sections": [
  {"title": "No single control is enough", "body":
   "Prompt injection has no complete fix today, and models make mistakes. So AI security relies on defense in depth: several independent controls, so one failure doesn't become a breach.\n\n"
   "A typical stack has input guardrails that screen requests, a system prompt that sets behavior, least-privilege tools and data access, output guardrails that check what comes back, human approval for high-impact actions, sandboxing for anything that executes, and logging and monitoring throughout."},
  {"title": "Where controls must live", "body":
   "A system prompt isn't a security boundary. It can be overridden by injection or simply ignored by the model. Rules that must hold, such as \"only HR can see salaries\" or \"refunds over $50 need approval,\" have to be enforced in code outside the model: in retrieval filters, tool permissions, API authorization and output handling.\n\n"
   "Model output is untrusted input to whatever consumes it. If it goes into a web page, a database query, a shell or another agent, validate and encode it first (OWASP LLM05: Improper Output Handling)."},
 ],
 "examples": [
  {"title": "The prompt says no, but the tool says yes",
   "scenario": "A support bot's system prompt says \"never issue refunds over $50,\" but its refund API has no limit. An attacker talks the bot into a $5,000 refund.",
   "takeaway": "Enforce the limit in the refund API or in an authorization layer in front of it. The code below shows a policy check that holds no matter what the model says."},
  {"title": "Output that becomes code",
   "scenario": "An internal dashboard shows model answers as HTML. A poisoned document makes the model output a script tag.",
   "takeaway": "Escape model output before rendering it, and restrict links and images. Treat it like any other untrusted input."},
 ],
 "cases": [
  {"title": "EchoLeak: zero-click data theft from Microsoft 365 Copilot (2025)",
   "body": "Aim Security showed that a crafted email could carry instructions for Copilot. When the user later asked Copilot about a related topic, it retrieved the email, followed the hidden instructions and sent internal data to the attacker, getting around Microsoft's injection classifiers and link and image redaction. Microsoft rated it critical (CVE-2025-32711) and fixed it on the server side.",
   "lesson": "Classifiers alone don't stop injection. Limit what retrieved content can trigger, and control where outputs can send data, for example by blocking links and images to unapproved domains.",
   "source": SRC["echoleak"]["title"], "url": SRC["echoleak"]["url"]},
 ],
 "code": [
  code("c16_toolcheck.py", "Enforce tool rules outside the model",
       "Every tool call the model requests passes through a policy check: allowlisted tools only, expected arguments only, hard limits, and a human hold for risky amounts.",
       "Even if injection convinces the model to request a $5,000 refund or an unknown tool, the policy layer refuses it."),
  code("c16_output.py", "Treat model output as untrusted",
       "Before showing model output in a web page, remove links and images that point to unapproved domains, then escape the HTML.",
       "The image link would have sent the secret to an attacker's server the moment the page loaded. This is the exfiltration pattern seen in several real attacks."),
 ],
 "terms": [
  {"term": "Defense in depth", "definition": "Layering independent controls so one failure doesn't expose the system."},
  {"term": "Guardrail", "definition": "A check on model input or output, such as a filter, classifier or validator."},
  {"term": "Least privilege", "definition": "Granting only the access a task needs."},
  {"term": "Human-in-the-loop", "definition": "A person approves an action before it takes effect."},
  {"term": "Sandbox", "definition": "An isolated environment that limits what executed code can reach."},
  {"term": "Fail closed", "definition": "When a safety control fails, block the risky function rather than letting it run unchecked."},
 ],
 "check": [
  {"q": "Why isn't a system prompt a security boundary?", "a": "Prompt injection or model error can override it. Rules that must hold need enforcement in code outside the model."},
  {"q": "What OWASP LLM 2025 risk covers passing model output to a browser without encoding it?", "a": "LLM05: Improper Output Handling."},
  {"q": "An output guardrail service goes down. Should high-risk features keep running?", "a": "No. They should fail closed: block or degrade until the guardrail is back."},
 ],
 "sources": [SRC["echoleak"], SRC["owasp07"]],
}

L["1.7"] = {
 "sections": [
  {"title": "Same technology, different risk", "body":
   "Risk depends on the use case, not just the model. The same LLM can draft marketing copy (low impact, human-reviewed), summarize security alerts (moderate impact, analyst-verified) or help decide who gets a loan (high impact on people's lives).\n\n"
   "When assessing a use case, ask four questions. What decisions does it affect, and who is harmed if it's wrong? How much does it act on its own? What data does it touch? What laws apply, such as the EU AI Act's high-risk list, which includes credit scoring, hiring, and pricing for life and health insurance?"},
  {"title": "AI in security operations", "body":
   "Common uses include summarizing and prioritizing alerts, explaining suspicious scripts, drafting incident reports, enriching threat intelligence and spotting phishing. These save analyst time, but the output can be wrong or manipulated, for example by a phishing email written to fool the classifier. Keep a human in charge of high-impact or irreversible actions such as disabling accounts or isolating hosts, and log what the AI recommended next to what was done."},
 ],
 "examples": [
  {"title": "Rank these by risk",
   "scenario": "A) An internal tool that suggests code comments. B) A chatbot that answers customers' policy questions. C) A model that sets life insurance premiums for individuals.",
   "takeaway": "C is highest: it affects access to essential services and is listed as high-risk under the EU AI Act. B is moderate because customers rely on its answers, as Air Canada learned. A is lowest because developers review its suggestions."},
  {"title": "Design the approval point",
   "scenario": "A SOC assistant can recommend disabling an executive's account after an impossible-travel alert.",
   "takeaway": "Let it gather evidence and recommend, but require an analyst to approve the disable action. The code below shows that gate."},
 ],
 "cases": [
  {"title": "An airline is held to its chatbot's answer (2024)",
   "body": "Air Canada's website chatbot told a grieving customer he could claim a bereavement discount after travel. The airline's own policy page said otherwise. Air Canada argued it wasn't responsible for the chatbot's information; the tribunal called that a remarkable submission, found negligent misrepresentation and ordered it to pay $812.02 in damages, interest and fees.",
   "lesson": "A customer-facing AI speaks for the organization. Ground answers in current policy, test them, and own the outcome.",
   "source": SRC["aircanada"]["title"], "url": SRC["aircanada"]["url"]},
 ],
 "code": [
  code("c17_gate.py", "A human approval gate for high-impact actions",
       "Low-impact actions run automatically. High-impact containment actions are queued until an analyst approves them.",
       "The gate is enforced by the orchestration code, not by asking the model to wait. Logs should record both the suggestion and the human decision."),
 ],
 "terms": [
  {"term": "Use case", "definition": "A specific way AI is applied to a business task, which sets its risk level."},
  {"term": "High-risk AI system", "definition": "Under the EU AI Act, systems in listed areas, such as credit and hiring, that carry strict obligations."},
  {"term": "Automation bias", "definition": "People over-trusting automated output and approving it without real review."},
  {"term": "Human-on-the-loop", "definition": "A person monitors an automated system and can step in, rather than approving each action."},
 ],
 "check": [
  {"q": "Two teams use the same model, one for marketing drafts and one for loan decisions. Do they carry the same risk?", "a": "No. Risk follows the use case: loan decisions affect people's access to credit and are high-risk."},
  {"q": "What should happen before a SOC assistant disables a user account?", "a": "An analyst should verify and approve it, since the action is high-impact and could be based on a wrong or manipulated conclusion."},
  {"q": "What did the Air Canada decision establish for customer-facing chatbots?", "a": "The company is responsible for what its chatbot tells customers, just as for the rest of its website."},
 ],
 "sources": [SRC["aircanada"]],
}
