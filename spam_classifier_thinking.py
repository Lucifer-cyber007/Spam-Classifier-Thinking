"""
Spam Classifier Thinking
Assignment Date: 10-03-2026
Description: Design a spam detection system: features, data needed,
possible mistakes.
"""


def main():
    print("=" * 70)
    print("       📧  SPAM CLASSIFIER THINKING - System Design  📧")
    print("=" * 70)

    # Section 1: Problem Statement
    print(f"""
{'─' * 70}
  1️⃣  PROBLEM STATEMENT
{'─' * 70}

  Build an intelligent spam detection system that can automatically
  classify incoming emails as SPAM or HAM (not spam) to protect users
  from unwanted, malicious, or phishing emails.

  Goal: Minimize spam reaching the inbox while ensuring legitimate
  emails are never incorrectly marked as spam.
    """)

    # Section 2: Features for Spam Detection
    print(f"""
{'─' * 70}
  2️⃣  FEATURES FOR SPAM DETECTION
{'─' * 70}

  A. TEXT-BASED FEATURES:
     • Word frequency (e.g., "free", "winner", "click", "urgent")
     • Use of ALL CAPS in subject/body
     • Excessive exclamation marks (!!!) or dollar signs ($$$)
     • Presence of suspicious phrases ("Act now!", "Limited offer!")
     • Length of the email (spam tends to be shorter)
     • Ratio of special characters to normal text
     • Number of links/URLs in the email

  B. SENDER-BASED FEATURES:
     • Sender email domain (legitimate vs suspicious domains)
     • Whether sender is in the user's contact list
     • Sender reputation score (historical spam reports)
     • Email authentication results (SPF, DKIM, DMARC)
     • Age of the sender's email account

  C. STRUCTURAL FEATURES:
     • Has attachments (especially .exe, .zip, .scr files)
     • Number of recipients (mass emails = likely spam)
     • Reply-to address differs from sender address
     • Contains HTML vs plain text
     • Image-to-text ratio (spam often uses images to bypass filters)

  D. BEHAVIORAL FEATURES:
     • Time of sending (spam often sent at unusual hours)
     • Frequency of emails from same sender
     • Whether similar emails reported as spam by other users
    """)

    # Section 3: Data Needed
    print(f"""
{'─' * 70}
  3️⃣  DATA NEEDED
{'─' * 70}

  A. TRAINING DATASET:
     • Large labeled dataset of emails marked as Spam/Ham
     • Recommended: Enron Email Dataset or SpamAssassin Public Corpus
     • Minimum: 5,000-10,000 labeled emails (balanced classes)
     • Should include diverse spam types: phishing, ads, scams, malware

  B. FEATURES TO EXTRACT:
     • TF-IDF vectors of email text
     • Bag-of-Words representation
     • Metadata: sender info, timestamps, # of recipients
     • Binary flags: has_links, has_attachments, is_html

  C. DATA PREPROCESSING:
     • Remove HTML tags and formatting
     • Convert text to lowercase
     • Remove stop words (the, is, at, etc.)
     • Stemming/Lemmatization (running → run)
     • Handle imbalanced data (SMOTE or undersampling)
    """)

    # Section 4: Recommended Algorithms
    print(f"""
{'─' * 70}
  4️⃣  RECOMMENDED ALGORITHMS
{'─' * 70}

  1. NAIVE BAYES (Best starting point)
     • Simple, fast, works well with text data
     • Based on probability of words appearing in spam vs ham
     • Accuracy: ~95-97% on standard datasets
     • Pros: Fast training, handles high-dimensional text data
     • Cons: Assumes feature independence (rarely true)

  2. SUPPORT VECTOR MACHINE (SVM)
     • Great for high-dimensional text classification
     • Finds optimal boundary between spam and ham
     • Accuracy: ~97-98%
     • Pros: Effective in high dimensions, memory efficient
     • Cons: Slower training on large datasets

  3. RANDOM FOREST
     • Ensemble method, robust to overfitting
     • Good for combining text + metadata features
     • Accuracy: ~96-98%
     • Pros: Handles mixed feature types well
     • Cons: Slower prediction time

  4. DEEP LEARNING (LSTM / BERT)
     • Best accuracy but most complex
     • Understands context and semantics
     • Accuracy: ~99%+
     • Pros: Captures complex patterns
     • Cons: Needs lots of data and compute power
    """)

    # Section 5: Possible Mistakes
    print(f"""
{'─' * 70}
  5️⃣  POSSIBLE MISTAKES & PITFALLS
{'─' * 70}

  1. FALSE POSITIVES (Legitimate email marked as spam) ⚠️
     • This is the WORST mistake — important emails go to spam
     • Example: A job offer email containing "congratulations" 
       and "click here to accept" gets flagged as spam
     • Mitigation: Use whitelist, higher threshold for marking spam

  2. FALSE NEGATIVES (Spam email reaches inbox) ⚠️
     • Annoying but less dangerous than false positives
     • Example: A clever phishing email that mimics legitimate brands
     • Mitigation: Regular model updates with new spam patterns

  3. OVERFITTING TO TRAINING DATA
     • Model performs great on training data but fails on new emails
     • Example: Trained on 2020 spam data, can't detect 2025 spam tactics
     • Mitigation: Cross-validation, regular retraining, diverse dataset

  4. CLASS IMBALANCE
     • If 95% of training data is ham and 5% spam, model predicts
       everything as ham and still gets 95% accuracy (misleading!)
     • Mitigation: Use precision, recall, F1-score instead of accuracy
       Apply SMOTE or class weighting

  5. ADVERSARIAL ATTACKS
     • Spammers intentionally modify emails to bypass filters
     • Techniques: misspelling (fr.ee, w1nner), using images instead
       of text, obfuscating links
     • Mitigation: Image OCR, URL analysis, ensemble models

  6. LANGUAGE BIAS
     • Model trained on English spam may not detect spam in other
       languages (Hindi, Spanish, etc.)
     • Mitigation: Multilingual training data, language detection

  7. IGNORING CONTEXT
     • The word "free" is spam in "Free iPhone!" but not in
       "Feel free to contact me"
     • Mitigation: Use n-grams or contextual models (BERT)
    """)

    # Section 6: Evaluation Metrics
    print(f"""
{'─' * 70}
  6️⃣  EVALUATION METRICS
{'─' * 70}

  • Precision: Of all emails marked spam, how many were actually spam?
    (High precision = fewer false positives)

  • Recall: Of all actual spam emails, how many did we catch?
    (High recall = fewer false negatives)

  • F1-Score: Harmonic mean of precision and recall
    (Balanced metric when classes are imbalanced)

  • Confusion Matrix: Visual representation of correct/incorrect
    predictions for both classes

  • ROC-AUC Score: Measures how well the model distinguishes
    between spam and ham across different thresholds
    """)

    print(f"""
{'=' * 70}
  📋 SUMMARY
{'=' * 70}

  A good spam classifier needs:
  ✅ Rich features (text + metadata + behavioral)
  ✅ Balanced, diverse training data
  ✅ The right algorithm (start with Naive Bayes)
  ✅ Awareness of possible mistakes
  ✅ Proper evaluation (F1 > Accuracy)
  ✅ Regular updates to handle evolving spam

{'=' * 70}
    """)


if __name__ == "__main__":
    main()
