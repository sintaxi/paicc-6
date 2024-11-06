from .data_types import TranscriptAnalysis, WordCounts
import json
import yaml

def format_as_str(transcript_analysis: TranscriptAnalysis, word_counts: WordCounts) -> str:
    """
    Format the transcript analysis and word counts as a plain string.
    """
    output = []

    # Add Word Counts
    output.append("Word Counts:")
    for word, count in word_counts.word_counts.items():
        output.append(f"{word}: {count}")

    # Add Transcript Analysis
    output.append("\nTranscript Analysis:")
    output.append(f"Quick Summary:\n{transcript_analysis.quick_summary}")

    output.append("\nBullet Point Highlights:")
    for point in transcript_analysis.bullet_point_highlights:
        output.append(f"- {point}")

    output.append(f"\nSentiment Analysis:\n{transcript_analysis.sentiment_analysis}")

    output.append("\nKeywords:")
    for keyword in transcript_analysis.keywords:
        output.append(f"- {keyword}")

    return "\n".join(output)

def format_as_json(transcript_analysis: TranscriptAnalysis, word_counts: WordCounts) -> str:
    """
    Format the transcript analysis and word counts as a JSON string.
    """
    data = {
        "word_counts": word_counts.word_counts,
        "transcript_analysis": transcript_analysis.dict()
    }
    return json.dumps(data, indent=4)

def format_as_md(transcript_analysis: TranscriptAnalysis, word_counts: WordCounts) -> str:
    """
    Format the transcript analysis and word counts as a Markdown string.
    """
    output = []

    # Add Word Counts
    output.append("## Word Counts")
    for word, count in word_counts.word_counts.items():
        output.append(f"- **{word}**: {count}")

    # Add Transcript Analysis
    output.append("\n## Transcript Analysis")
    output.append(f"### Quick Summary\n{transcript_analysis.quick_summary}")

    output.append("\n### Bullet Point Highlights")
    for point in transcript_analysis.bullet_point_highlights:
        output.append(f"- {point}")

    output.append(f"\n### Sentiment Analysis\n{transcript_analysis.sentiment_analysis}")

    output.append("\n### Keywords")
    for keyword in transcript_analysis.keywords:
        output.append(f"- {keyword}")

    return "\n".join(output)

def format_as_yaml(transcript_analysis: TranscriptAnalysis, word_counts: WordCounts) -> str:
    """
    Format the transcript analysis and word counts as a YAML string.
    """
    data = {
        "word_counts": word_counts.word_counts,
        "transcript_analysis": transcript_analysis.dict()
    }
    return yaml.dump(data, sort_keys=False)
