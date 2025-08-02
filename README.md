# Sentiment Analysis

## Overview

This project is a simple Sentiment Analysis web application built using Python, [Gradio](https://gradio.app/), and [TextBlob](https://textblob.readthedocs.io/en/dev/). The app allows users to input any text and receive an analysis of its sentiment, including polarity, subjectivity, and an overall assessment (positive, negative, or neutral).

## Features

- **Easy-to-use Web Interface:** Powered by Gradio, just enter your text and get instant results.
- **Sentiment Analysis:** Uses TextBlob to determine the polarity and subjectivity of the input text.
- **JSON Output:** The result is returned as a JSON string with clear fields for polarity, subjectivity, and assessment.

## How It Works

- **Polarity:** Ranges from -1 (very negative) to 1 (very positive).
- **Subjectivity:** Ranges from 0 (very objective) to 1 (very subjective).
- **Assessment:** Returns "positive", "negative", or "neutral" based on the polarity.

## Example

**Input:**
I love this product! It works great and exceeded my expectations.

**Output:**
```json
{
  "polarity": 0.8,
  "subjectivity": 0.6,
  "assessment": "positive"
}
```

---

## Project Metadata

- **title**: Sentiment Analysis App
- **sdk**: gradio
- **sdk_version**: 4.0.0
- **emoji**: 😊
- **colorFrom**: blue
- **colorTo**: purple
- **app_file**: app.py
- **pinned**: false
- **license**: mit
- **python_version**: 3.9
- **tags**: 
  - sentiment-analysis
  - nlp
  - text-processing
  - machine-learning
- **author**: Sai Bharadhwaj Matha
- **description**: A simple sentiment analysis web application using TextBlob and Gradio
