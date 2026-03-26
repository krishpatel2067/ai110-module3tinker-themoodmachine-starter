"""
Shared data for the Mood Machine lab.

This file defines:
  - POSITIVE_WORDS: starter list of positive words
  - NEGATIVE_WORDS: starter list of negative words
  - SAMPLE_POSTS: short example posts for evaluation and training
  - TRUE_LABELS: human labels for each post in SAMPLE_POSTS
"""

# ---------------------------------------------------------------------
# Starter word lists
# ---------------------------------------------------------------------

POSITIVE_WORDS = [
    "happy",
    "great",
    "good",
    "love",
    "excited",
    "awesome",
    "fun",
    "chill",
    "relaxed",
    "amazing",
]

NEGATIVE_WORDS = [
    "sad",
    "bad",
    "terrible",
    "awful",
    "angry",
    "upset",
    "tired",
    "stressed",
    "hate",
    "boring",
]

# ---------------------------------------------------------------------
# Starter labeled dataset
# ---------------------------------------------------------------------

# Short example posts written as if they were social media updates or messages.
SAMPLE_POSTS = [
    "I love this class so much",
    "Today was a terrible day",
    "Feeling tired but kind of hopeful",
    "This is fine",
    "So excited for the weekend",
    "I am not happy about this",
]

# Human labels for each post above.
# Allowed labels in the starter:
#   - "positive"
#   - "negative"
#   - "neutral"
#   - "mixed"
TRUE_LABELS = [
    "positive",  # "I love this class so much"
    "negative",  # "Today was a terrible day"
    "mixed",  # "Feeling tired but kind of hopeful"
    "neutral",  # "This is fine"
    "positive",  # "So excited for the weekend"
    "negative",  # "I am not happy about this"
]

SAMPLE_POSTS.append("I absolutely love getting stuck in traffic 🙃")
TRUE_LABELS.append(
    "negative"
)  # sarcasm — "love" is positive word but intent is negative

SAMPLE_POSTS.append("I'm dead 💀 this video got me")
TRUE_LABELS.append("positive")  # edge case: slang "dead" = laughing hard, not literal

SAMPLE_POSTS.append("not bad at all no cap")
TRUE_LABELS.append(
    "positive"
)  # double negative + slang; rule-based model may flag "bad"

SAMPLE_POSTS.append("woke up. it's monday.")
TRUE_LABELS.append(
    "neutral"
)  # edge case: culturally implies dread but no sentiment words

SAMPLE_POSTS.append("lowkey sad it's over but highkey grateful it happened")
TRUE_LABELS.append(
    "mixed"
)  # explicit contrast; both negative and positive signals present

SAMPLE_POSTS.append("okay... sure... great... 🥲")
TRUE_LABELS.append(
    "negative"
)  # sarcastic resignation; "great" is positive word but tone is not
