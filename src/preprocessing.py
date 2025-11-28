"""
Preprocessing Module
--------------------
Cleans and prepares text data for sentiment analysis.
"""

def clean_text(text):
    return text.lower()

if __name__ == "__main__":
    print(clean_text("Sample TEXT"))
