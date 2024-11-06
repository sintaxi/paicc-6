import typer
import os
from rich import print
from .word_counter import word_counter
from .llm import analyze_transcript as llm_analyze_transcript
from .data_types import WordCounts, TranscriptAnalysis
from . import chart
from . import output_format

app = typer.Typer()


@app.command()
def temp():
    print("Hello")


@app.command()
def analyze_transcript(
    path_to_script_text_file: str,
    min_count_threshold: int = 10,
    chart_type: str = typer.Option(
        None, help="Type of chart to generate (bar, pie, line)"
    ),
    output_file: str = typer.Option(None, help="Path to the output file"),
):
    """
    Analyze a transcript text file.

    Usage:
        uv run main analyze-transcript <path_to_script_text_file> --min-count-threshold <value> [--chart <type>] [--output-file <path>]

    Examples:
        uv run main analyze-transcript transcript.txt --min-count-threshold 10 --chart bar --output-file analysis.json
        uv run main analyze-transcript transcript.txt --chart pie --output-file output.md

        uv run main analyze-transcript transcript.txt --chart pie --output-file output.md
    """
    # Read file
    with open(path_to_script_text_file, "r") as file:
        script = file.read()

    # Count words
    word_counts = word_counter(script, min_count_threshold)

    # Run analysis
    transcript_analysis = llm_analyze_transcript(script, word_counts.word_counts)

    # Print word counts
    print("[bold]Word Counts:[/bold]")
    for word, count in word_counts.word_counts.items():
        print(f"{word}: {count}")

    # Print transcript analysis
    print("\n[bold]Transcript Analysis:[/bold]")
    print(f"Quick Summary:\n{transcript_analysis.quick_summary}")
    print("\nBullet Point Highlights:")
    for point in transcript_analysis.bullet_point_highlights:
        print(f"- {point}")
    print(f"\nSentiment Analysis:\n{transcript_analysis.sentiment_analysis}")
    print("\nKeywords:")
    for keyword in transcript_analysis.keywords:
        print(f"- {keyword}")

    # Generate chart if requested
    if chart_type:
        chart_type = chart_type.lower()
        if chart_type == "bar":
            chart.create_bar_chart(word_counts)
            print("\nBar chart saved as 'bar_chart.png'")
        elif chart_type == "pie":
            chart.create_pie_chart(word_counts)
            print("\nPie chart saved as 'pie_chart.png'")
        elif chart_type == "line":
            chart.create_line_chart(word_counts)
            print("\nLine chart saved as 'line_chart.png'")
        else:
            print(f"\nUnsupported chart type: {chart}")

    # Write to output file if specified
    if output_file:
        _, ext = os.path.splitext(output_file)
        ext = ext.lower()

        if ext == ".txt":
            formatted_output = output_format.format_as_str(
                transcript_analysis, word_counts
            )
        elif ext == ".json":
            formatted_output = output_format.format_as_json(
                transcript_analysis, word_counts
            )
        elif ext == ".md":
            formatted_output = output_format.format_as_md(
                transcript_analysis, word_counts
            )
        elif ext in [".yaml", ".yml"]:
            formatted_output = output_format.format_as_yaml(
                transcript_analysis, word_counts
            )
        else:
            print(f"\nUnsupported output file format: {ext}")
            return

        with open(output_file, "w") as f:
            f.write(formatted_output)

        print(f"\nOutput written to {output_file}")


def main():
    """Entry point for the application."""
    app()


if __name__ == "__main__":
    main()
