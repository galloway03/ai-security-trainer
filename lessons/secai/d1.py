"""SecAI+ Domain 1 lessons: Basic AI Concepts Related to Cybersecurity (17%).

Scope follows objectives 1.1-1.3. Facts are checked against the sources in sources.py.
Examples titled "Illustrative scenario" are made up for teaching.
"""
from runner import code
from sources import src, S

REFS = ["secai-objectives", "sybex-secai"]

def case(title, body, lesson, key, label):
    return {"title": title, "body": body, "lesson": lesson, "source": label, "url": S[key]["url"]}

L = {}

L["1.1"] = {
 "summary": "Know the main kinds of AI, how models are trained and shrunk, and how prompts steer a language model. Most questions ask you to pick the right type or technique for a scenario.",
 "points": [
  "Supervised learning uses labeled examples. Unsupervised learning finds structure without labels. Reinforcement learning learns from rewards while acting.",
  "Deep learning uses many-layered neural networks. Transformers use self-attention and power most large language models.",
  "A GAN pairs a generator with a discriminator. It's the classic way to make realistic synthetic images.",
  "Fine-tuning further trains a pretrained model. An epoch is one full pass over the training set. Pruning removes low-value weights; quantization stores weights at lower precision.",
  "Zero-shot, one-shot and multi-shot prompts contain zero, one or several examples. The system prompt holds the developer's standing instructions; templates keep user input in a marked slot.",
 ],
 "traps": [
  "Confusing quantization (lower precision, same weights) with pruning (fewer weights).",
  "Treating the system prompt as a security control. It's an instruction, and it can leak or be overridden.",
 ],
 "tip": "Look for the clue word: labels means supervised, no labels means unsupervised, rewards means reinforcement, \"generator and discriminator\" means GAN.",
 "references": REFS,
 "sections": [
  {"title": "Shrinking a model",
   "body": "Edge devices and laptops often can't hold a full-size model. Two common fixes:",
   "bullets": ["Quantization: store and compute with 8-bit integers instead of 32-bit floats. PyTorch reports about a 4x smaller model.",
               "Pruning: remove connections whose weights barely matter, then check accuracy again.",
               "Small language models (SLMs) are built small from the start and can run offline."]},
 ],
 "examples": [
  {"title": "Illustrative scenario: the model that aced its own homework",
   "scenario": "A malware classifier scores 99% on its training files and 71% on new samples. Training loss kept falling for 200 epochs while validation loss rose after epoch 20.",
   "takeaway": "That's overfitting. A held-out validation set shows it early, and training should stop where validation loss is lowest."},
 ],
 "cases": [case("Court sanctions over invented case law (2023)",
   "In Mata v. Avianca, lawyers filed a brief citing court decisions that a chatbot had made up. The court sanctioned the lawyers.",
   "Generative models can produce confident, false text. Anything that matters has to be checked against a trusted source.",
   "avianca", "Mata v. Avianca, S.D.N.Y. (2023)")],
 "code": [code("c11_quantize.py", "Quantization and pruning on eight weights",
               "Quantization keeps every weight but stores it in one byte instead of four. Pruning drops the weights closest to zero.")],
 "terms": [
  {"term": "Transformer", "definition": "A neural network architecture built on self-attention; the basis of most LLMs."},
  {"term": "Epoch", "definition": "One full pass over the entire training set."},
  {"term": "Validation set", "definition": "Held-out data used to check a model during development."},
  {"term": "Quantization", "definition": "Using lower-precision numbers, such as int8, to make a model smaller and faster."},
  {"term": "Pruning", "definition": "Removing low-value weights or connections from a trained network."},
  {"term": "Multi-shot prompting", "definition": "A prompt that includes several worked examples. Also called few-shot."},
 ],
 "check": [
  {"q": "A model learns by trial and error from rewards. Which type of learning is this?", "a": "Reinforcement learning."},
  {"q": "What's the difference between quantization and pruning?", "a": "Quantization lowers the precision of every weight. Pruning removes some weights entirely."},
  {"q": "Where do standing developer instructions for a chatbot go?", "a": "In the system prompt, while remembering it isn't a security boundary."},
 ],
 "sources": src("gml", "quant", "prune", "fewshot", "llm07", "avianca", "objectives"),
}

L["1.2"] = {
 "summary": "Data shapes what a model does, so protecting data protects the model. Know the data processing steps, data types, watermarking and how RAG uses embeddings.",
 "points": [
  "Provenance records where data came from. Lineage tracks how it moved and changed. Integrity means it hasn't been altered without authorization.",
  "Cleansing fixes bad records. Verification checks data and labels are right. Augmentation creates extra examples. Balancing evens out class counts.",
  "Structured data fits tables; semi-structured data, such as JSON or XML, has keys but a flexible shape; unstructured data is free text, images and audio.",
  "Watermarking marks AI-generated content, but marks can be removed. NIST treats it as one tool alongside provenance metadata and detection.",
  "RAG retrieves documents at question time. Text is turned into embeddings and stored in a vector store, which needs the same access control as the source.",
 ],
 "traps": [
  "Choosing encryption when the question asks about integrity. Hashes and signatures detect changes; encryption keeps data secret.",
  "Balancing classes before splitting the data, which leaks copies into the validation set and inflates scores.",
 ],
 "tip": "If the question says \"where did it come from,\" think provenance. If it says \"what happened to it on the way,\" think lineage.",
 "references": REFS,
 "sections": [
  {"title": "RAG in one paragraph",
   "body": "The app splits documents into chunks and turns each chunk into an embedding, a list of numbers that captures meaning. At question time it finds the closest chunks and adds them to the prompt. Updating the index updates what the model can answer, without retraining. Anything indexed can be retrieved, so classify and filter before indexing, and check the user's permissions at retrieval time.",
   "bullets": []},
 ],
 "examples": [
  {"title": "Illustrative scenario: 99.6% accurate and useless",
   "scenario": "Only 0.4% of transactions are fraud. A model that labels everything legitimate scores 99.6% accuracy and catches no fraud.",
   "takeaway": "Balance the training data, or weight the rare class, after splitting off validation data."},
 ],
 "cases": [case("Poisoning web-scale datasets for about $60 (2023)",
   "Researchers showed that many web-scale datasets list URLs rather than content. By buying expired domains on those lists, an attacker could control what later downloaders receive. They estimated 0.01% of LAION-400M could have been poisoned for about $60.",
   "Record a hash of each item when a dataset is built and check it on download. Integrity checks turn silent poisoning into a visible failure.",
   "poison", "Carlini et al., arXiv 2302.10149")],
 "code": [code("c12_manifest.py", "A hash manifest catches a changed training file",
               "Record a hash for each file once, then check before every training run. A flipped label changes the hash.")],
 "terms": [
  {"term": "Provenance", "definition": "The documented origin and authenticity of data."},
  {"term": "Lineage", "definition": "The record of how data moved and changed through a pipeline."},
  {"term": "Embedding", "definition": "A vector of numbers representing the meaning of text or other content."},
  {"term": "Vector store", "definition": "A database that stores embeddings and finds similar ones."},
  {"term": "Watermark", "definition": "A signal embedded in content to show it was AI-generated or where it came from."},
  {"term": "Semi-structured data", "definition": "Data with keys or tags but no fixed table schema, such as JSON."},
 ],
 "check": [
  {"q": "Which control shows a training file wasn't changed after download?", "a": "Comparing its cryptographic hash with the publisher's value."},
  {"q": "Why must a vector store enforce document permissions?", "a": "Because anything retrieved can be repeated to the user, and embeddings can leak source content."},
  {"q": "Is watermarking enough to prove an image is AI-generated?", "a": "No. Marks can be removed, so combine watermarking with provenance metadata and detection."},
 ],
 "sources": src("synth", "poison", "rag", "gml", "llm2025", "collapse", "greshake"),
}

L["1.3"] = {
 "summary": "Security belongs in every stage of the AI life cycle, from the business case to monitoring and feedback. Humans stay involved through being in the loop, oversight and validation.",
 "points": [
  "Stages: business use case, data collection, data preparation, model development or selection, evaluation, deployment, validation, monitoring and maintenance, feedback and iteration.",
  "Start with a use case aligned with corporate objectives and an owner. That's where risk and security requirements begin.",
  "Collect data from trusted, authentic sources. Vet third-party models: model card, license, publisher, and a scan of the files.",
  "Evaluate for accuracy, robustness and fairness before release. After deployment, validate in production and monitor for drift and abuse.",
  "Human-in-the-loop means a person approves before action. Oversight means a person watches and can stop the system. Validation means a person checks the output is right.",
 ],
 "traps": [
  "Retraining on whatever feedback arrives. Unchecked feedback can be poisoned or skewed.",
  "Assuming a human reviewer is a control when they approve nearly everything. That's automation bias.",
 ],
 "tip": "When a question asks \"which stage would have caught this,\" match the problem's timing: bad data at collection or preparation, bad behavior at evaluation, drift at monitoring.",
 "references": REFS,
 "sections": [
  {"title": "Three ways to keep people involved",
   "body": "The EU AI Act's human oversight article (Article 14) expects overseers to understand the system's limits, watch for automation bias, interpret outputs, override them, and stop the system.",
   "bullets": ["In the loop: a person decides before each action.", "Oversight: a person supervises and can step in.", "Validation: a person checks that an output is correct before it's used."]},
 ],
 "examples": [
  {"title": "Illustrative scenario: the rubber stamp",
   "scenario": "Analysts approve 99% of AI-recommended alert closures without opening the evidence.",
   "takeaway": "Measure overrides, spot-check approvals and train reviewers. Otherwise human review adds no protection."},
 ],
 "cases": [
  case("A pricing model that drifted (2021)",
   "Zillow shut down its home-buying business in November 2021, citing unpredictability in forecasting home prices, and announced about 2,000 layoffs.",
   "Models that worked at launch can fail as the world changes. Monitoring and maintenance are part of the life cycle, not an afterthought.",
   "zillow", "GeekWire (Nov 2, 2021)"),
  case("A chatbot that learned from the wrong teachers (2016)",
   "Microsoft took its Tay chatbot offline within a day after what it described as a coordinated attack by a subset of people exploiting a vulnerability.",
   "Feedback and iteration need checks. Untrusted input shouldn't train a model unfiltered.",
   "tay", "Microsoft blog (March 25, 2016)"),
 ],
 "code": [code("c13_review.py", "Route AI decisions to people by impact and confidence",
               "High-impact actions need approval first. Low-confidence ones get reviewed. The rest run automatically but are sampled for audit.")],
 "terms": [
  {"term": "Human-in-the-loop", "definition": "A person approves each action before it happens."},
  {"term": "Human oversight", "definition": "A person supervises the system and can intervene or stop it."},
  {"term": "Human validation", "definition": "A person checks that an output is correct before it's used."},
  {"term": "Drift", "definition": "A model's performance changing because real-world data no longer matches its training data."},
  {"term": "Model card", "definition": "Documentation of a model's intended use, evaluation and performance across groups."},
 ],
 "check": [
  {"q": "Which stage should stop a project that has no defined purpose or owner?", "a": "The business use case stage."},
  {"q": "A model's accuracy falls as conditions change. Which stage catches it?", "a": "Monitoring and maintenance."},
  {"q": "What does Article 14 of the EU AI Act expect overseers to be able to do?", "a": "Understand limits, watch for automation bias, interpret, override and stop the system."},
 ],
 "sources": src("objectives", "nistcore", "art14", "modelcards", "zillow", "tay", "gdpr22", "jfrog", "pickle", "ssdfai"),
}
