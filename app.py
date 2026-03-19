from __future__ import annotations

from datetime import datetime

import math
import re
from dataclasses import dataclass
from typing import Any

from bs4 import BeautifulSoup
from flask import Flask, render_template, request

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 100_000  # ~100 KB of text input

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "for", "from", "has",
    "have", "he", "in", "is", "it", "its", "of", "on", "or", "that", "the", "to",
    "was", "were", "will", "with", "this", "these", "those", "their", "they", "them",
    "you", "your", "we", "our", "i", "me", "my", "mine", "his", "her", "hers", "she",
    "him", "who", "what", "when", "where", "why", "how", "not", "can", "could", "should",
    "would", "if", "then", "than", "so", "too", "very", "into", "about", "over", "under",
    "after", "before", "between", "more", "most", "some", "such", "no", "nor", "only",
    "own", "same", "just", "also", "up", "down", "out", "off", "again", "further", "once",
}

POSITIVE_WORDS = {
    "accurate", "achieve", "advantage", "amazing", "appealing", "approved", "awesome", "benefit",
    "best", "better", "bright", "clear", "confident", "effective", "efficient", "easy", "excellent",
    "fast", "friendly", "good", "great", "helpful", "improve", "improved", "improves", "love",
    "optimized", "positive", "powerful", "professional", "reliable", "safe", "simple", "strong",
    "success", "successful", "trust", "useful", "valuable", "win",
}

NEGATIVE_WORDS = {
    "bad", "broken", "complex", "confusing", "costly", "damage", "difficult", "error", "fail",
    "failed", "failing", "failure", "frustrating", "hard", "issue", "negative", "poor", "problem",
    "risky", "risk", "slow", "stress", "stressed", "terrible", "unclear", "unstable", "warning",
    "weak", "worse", "worst", "wrong",
}

EASY_WORD_EXCLUSIONS = {
    "business", "every", "family", "general", "interest", "different", "several", "important",
}


@dataclass
class AnalysisResult:
    cleaned_text: str
    summary: str
    sentiment_score: float
    sentiment_label: str
    readability: dict[str, Any]
    counts: dict[str, Any]
    guidance: dict[str, str]


class ReadabilityError(ValueError):
    pass




@app.context_processor
def inject_now():
    return {"current_year": datetime.now().year}


@app.template_filter("score_class")
def score_class(value: float | int | None, metric: str) -> str:
    if value is None:
        return "neutral"

    if metric == "reading_ease":
        if value >= 80:
            return "good"
        if value >= 60:
            return "ok"
        return "bad"

    if metric in {"fk_grade", "gunning_fog", "coleman_liau", "smog", "ari"}:
        if value <= 8:
            return "good"
        if value <= 12:
            return "ok"
        return "bad"

    if metric == "sentiment":
        if value > 0.15:
            return "good"
        if value < -0.15:
            return "bad"
        return "neutral"

    return "neutral"


@app.route("/", methods=["GET", "POST"])
def index():
    context = {
        "text": "",
        "result": None,
        "error": None,
    }

    if request.method == "POST":
        raw_text = request.form.get("text", "")
        context["text"] = raw_text

        try:
            context["result"] = analyze_text(raw_text)
        except ReadabilityError as exc:
            context["error"] = str(exc)
        except Exception:
            context["error"] = "Something went wrong while analyzing the text. Please try again."

    return render_template("index.html", **context)


def analyze_text(raw_text: str) -> AnalysisResult:
    cleaned_text = normalize_text(raw_text)

    if not cleaned_text:
        raise ReadabilityError("Please paste some text before running the analyzer.")

    sentences = split_sentences(cleaned_text)
    words = tokenize(cleaned_text)
    word_count = len(words)
    sentence_count = max(len(sentences), 1)

    if word_count < 25:
        raise ReadabilityError("Please enter at least 25 words for a more reliable readability analysis.")

    syllable_count = sum(count_syllables(word) for word in words)
    polysyllable_count = sum(1 for word in words if is_complex_word(word))
    letter_count = sum(len(re.sub(r"[^A-Za-z]", "", word)) for word in words)
    char_count = len(re.sub(r"\s+", "", cleaned_text))
    avg_words_per_sentence = round(word_count / sentence_count, 2)
    avg_syllables_per_word = round(syllable_count / max(word_count, 1), 2)

    readability = {
        "fk_grade": round(flesch_kincaid_grade(word_count, sentence_count, syllable_count), 2),
        "reading_ease": round(flesch_reading_ease(word_count, sentence_count, syllable_count), 2),
        "gunning_fog": round(gunning_fog(word_count, sentence_count, polysyllable_count), 2),
        "coleman_liau": round(coleman_liau_index(word_count, sentence_count, letter_count), 2),
        "smog": round(smog_index(sentence_count, polysyllable_count), 2),
        "ari": round(automated_readability_index(word_count, sentence_count, char_count), 2),
    }

    sentiment_score = round(simple_sentiment(words), 3)

    counts = {
        "words": word_count,
        "sentences": sentence_count,
        "syllables": syllable_count,
        "characters": char_count,
        "avg_words_per_sentence": avg_words_per_sentence,
        "avg_syllables_per_word": avg_syllables_per_word,
        "estimated_read_time_minutes": max(1, math.ceil(word_count / 200)),
    }

    guidance = {
        "reading_ease_label": describe_reading_ease(readability["reading_ease"]),
        "grade_label": describe_grade_level(readability["fk_grade"]),
        "sentiment_label": describe_sentiment(sentiment_score),
        "quick_tip": build_quick_tip(readability["reading_ease"], avg_words_per_sentence, avg_syllables_per_word),
    }

    return AnalysisResult(
        cleaned_text=cleaned_text,
        summary=extract_summary(cleaned_text),
        sentiment_score=sentiment_score,
        sentiment_label=guidance["sentiment_label"],
        readability=readability,
        counts=counts,
        guidance=guidance,
    )


def normalize_text(raw_text: str) -> str:
    text = BeautifulSoup(raw_text or "", "html.parser").get_text(" ")
    text = text.replace("\xa0", " ")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def split_sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    sentences = [part.strip() for part in parts if part.strip()]
    return sentences or [text.strip()] if text.strip() else []


def tokenize(text: str) -> list[str]:
    return re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", text.lower())


def count_syllables(word: str) -> int:
    word = re.sub(r"[^a-z]", "", word.lower())
    if not word:
        return 0
    if len(word) <= 3:
        return 1

    vowels = "aeiouy"
    syllables = 0
    prev_is_vowel = False
    for char in word:
        is_vowel = char in vowels
        if is_vowel and not prev_is_vowel:
            syllables += 1
        prev_is_vowel = is_vowel

    if word.endswith("e") and not word.endswith(("le", "ye")) and syllables > 1:
        syllables -= 1
    if word.endswith("es") and len(word) > 4 and not word.endswith(("aes", "ees", "oes")) and syllables > 1:
        syllables -= 1
    if word.endswith("ed") and len(word) > 4 and not word.endswith(("ted", "ded")) and syllables > 1:
        syllables -= 1

    return max(1, syllables)


def is_complex_word(word: str) -> bool:
    lower = word.lower()
    if lower in EASY_WORD_EXCLUSIONS:
        return False
    if lower.endswith(("es", "ed")) and count_syllables(lower) == 3:
        return False
    return count_syllables(lower) >= 3


def flesch_reading_ease(words: int, sentences: int, syllables: int) -> float:
    return 206.835 - 1.015 * (words / max(sentences, 1)) - 84.6 * (syllables / max(words, 1))


def flesch_kincaid_grade(words: int, sentences: int, syllables: int) -> float:
    return 0.39 * (words / max(sentences, 1)) + 11.8 * (syllables / max(words, 1)) - 15.59


def gunning_fog(words: int, sentences: int, complex_words: int) -> float:
    return 0.4 * ((words / max(sentences, 1)) + 100 * (complex_words / max(words, 1)))


def coleman_liau_index(words: int, sentences: int, letters: int) -> float:
    l_value = (letters / max(words, 1)) * 100
    s_value = (sentences / max(words, 1)) * 100
    return 0.0588 * l_value - 0.296 * s_value - 15.8


def smog_index(sentences: int, complex_words: int) -> float:
    if sentences == 0:
        return 0.0
    return 1.043 * math.sqrt(complex_words * (30 / max(sentences, 1))) + 3.1291


def automated_readability_index(words: int, sentences: int, characters: int) -> float:
    return 4.71 * (characters / max(words, 1)) + 0.5 * (words / max(sentences, 1)) - 21.43


def simple_sentiment(words: list[str]) -> float:
    if not words:
        return 0.0
    pos = sum(1 for word in words if word in POSITIVE_WORDS)
    neg = sum(1 for word in words if word in NEGATIVE_WORDS)
    score = (pos - neg) / max(len(words), 1)
    return max(-1.0, min(1.0, score * 4.0))


def extract_summary(text: str, max_sentences: int = 3) -> str:
    sentences = split_sentences(text)
    if not sentences:
        return ""
    if len(sentences) <= max_sentences:
        return " ".join(sentences)

    words = [word for word in tokenize(text) if word not in STOPWORDS and len(word) > 2]
    if not words:
        return " ".join(sentences[:max_sentences])

    frequencies: dict[str, int] = {}
    for word in words:
        frequencies[word] = frequencies.get(word, 0) + 1

    scored: list[tuple[int, float, str]] = []
    for idx, sentence in enumerate(sentences):
        sentence_words = [word for word in tokenize(sentence) if word not in STOPWORDS]
        if not sentence_words:
            continue
        score = sum(frequencies.get(word, 0) for word in sentence_words) / len(sentence_words)
        if 8 <= len(sentence_words) <= 40:
            score += 0.5
        if idx == 0:
            score += 0.3
        scored.append((idx, score, sentence))

    if not scored:
        return " ".join(sentences[:max_sentences])

    best = sorted(scored, key=lambda item: item[1], reverse=True)[:max_sentences]
    best_ordered = [sentence for _, _, sentence in sorted(best, key=lambda item: item[0])]
    return " ".join(best_ordered)


def describe_reading_ease(score: float) -> str:
    if score >= 90:
        return "Very easy to read"
    if score >= 80:
        return "Easy to read"
    if score >= 70:
        return "Fairly easy to read"
    if score >= 60:
        return "Plain English / standard"
    if score >= 50:
        return "Fairly difficult"
    if score >= 30:
        return "Difficult"
    return "Very difficult / academic"


def describe_grade_level(score: float) -> str:
    if score <= 6:
        return "Accessible for a broad audience"
    if score <= 8:
        return "Strong for web and marketing copy"
    if score <= 12:
        return "Good for high-school to general adult readers"
    if score <= 16:
        return "Better suited for expert or technical readers"
    return "Advanced / highly technical"


def describe_sentiment(score: float) -> str:
    if score > 0.15:
        return "Positive"
    if score < -0.15:
        return "Negative"
    return "Neutral"


def build_quick_tip(reading_ease: float, avg_words_per_sentence: float, avg_syllables_per_word: float) -> str:
    tips: list[str] = []

    if reading_ease < 60:
        tips.append("Try shortening long sentences and swapping complex words for plainer ones")
    if avg_words_per_sentence > 20:
        tips.append("Break longer sentences into two shorter ones")
    if avg_syllables_per_word > 1.7:
        tips.append("Use fewer multi-syllable words where clarity matters most")

    if not tips:
        return "This text is already fairly approachable. Focus on clarity, structure, and strong headings."

    return ". ".join(tips) + "."


if __name__ == "__main__":
    app.run(debug=True, port=5004)
