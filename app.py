# Hugging face needs app.py file to run any app

import gradio as gr
import json
from textblob import TextBlob

def analyse_sentiment(input_text: str) -> str:
    """This code analyses the sentiment of the input text 

    Args:
        input_text (str): The input text to analyse the sentiment of.
    
    Returns:
        str: A json string containing polarity, subjectivity and assesment
    
    Example:
        ```python
        input_text = "User entered text"
        output = analyse_sentiment(input_text)
        print(output)
        ```
        ```json
        {
            "polarity": 0.5,
            "subjectivity": 0.5,
            "assesment": "positive"
        }
    
    """

    text_blob =  TextBlob(input_text)
    analysis = text_blob.sentiment

    op_result = {
        "polarity": round(analysis.polarity, 2), # -1 for negative and 1 for positive
        "subjectivity": round(analysis.subjectivity, 2), # 0 for objective and 1 for subjective
        "assesment": "positive" if analysis.polarity > 0 else "negative" if analysis.polarity < 0 else "neutral"
    }

    return json.dumps(op_result)

gui_demo = gr.Interface(
    fn = analyse_sentiment,
    inputs = gr.Textbox(placeholder="Enter the text to analyse!"),
    outputs = gr.Textbox(),
    title="Sentiment Analysis",
    description="Analyse the sentiment of any text  "
)

if __name__ == "__main__":
    gui_demo.launch(mcp_server=True)
