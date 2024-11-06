import matplotlib.pyplot as plt
import numpy as np
from .data_types import WordCounts

def create_bar_chart(word_counts: WordCounts):
    """
    Create a horizontal bar chart of word counts.
    The chart is sorted descending from top to bottom.
    Top quartile words are colored green, bottom quartile red, and the rest blue.
    The chart is saved as 'bar_chart.png'.
    """
    words = list(word_counts.word_counts.keys())
    counts = list(word_counts.word_counts.values())

    # Determine quartiles
    total_words = len(counts)
    quartile_size = total_words // 4

    # Assign colors based on quartiles
    colors = ['blue'] * total_words
    sorted_indices = np.argsort(counts)

    for idx in sorted_indices[-quartile_size:]:
        colors[idx] = 'green'  # Top quartile
    for idx in sorted_indices[:quartile_size]:
        colors[idx] = 'red'    # Bottom quartile

    # Create horizontal bar chart
    plt.figure(figsize=(10, 8))
    y_pos = np.arange(len(words))
    plt.barh(y_pos, counts, color=colors)
    plt.yticks(y_pos, words)
    plt.xlabel('Counts')
    plt.title('Word Counts Bar Chart')
    plt.gca().invert_yaxis()  # Invert y-axis to have highest counts on top

    # Save the chart
    plt.tight_layout()
    plt.savefig('bar_chart.png')
    plt.close()

def create_pie_chart(word_counts: WordCounts):
    """
    Create a pie chart of word counts.
    The chart is saved as 'pie_chart.png'.
    """
    words = list(word_counts.word_counts.keys())
    counts = list(word_counts.word_counts.values())

    # Create pie chart
    plt.figure(figsize=(8, 8))
    plt.pie(counts, labels=words, autopct='%1.1f%%', startangle=140)
    plt.title('Word Counts Pie Chart')

    # Save the chart
    plt.tight_layout()
    plt.savefig('pie_chart.png')
    plt.close()

def create_line_chart(word_counts: WordCounts):
    """
    Create a line chart of word counts.
    The chart is saved as 'line_chart.png'.
    """
    words = list(word_counts.word_counts.keys())
    counts = list(word_counts.word_counts.values())

    # Create line chart
    plt.figure(figsize=(10, 6))
    plt.plot(words, counts, marker='o')
    plt.xticks(rotation=90)
    plt.xlabel('Words')
    plt.ylabel('Counts')
    plt.title('Word Counts Line Chart')

    # Save the chart
    plt.tight_layout()
    plt.savefig('line_chart.png')
    plt.close()
