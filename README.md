# NarrativeSound

Turning classic novels into sound: an NLP and computer vision pipeline that reads a book, finds what matters in it, and turns that into briefs for AI-generated music.

Built for the Industrial AI module of my MSc in Artificial Intelligence at City St George's, University of London.

![VADER and RoBERTa sentiment for each chapter of Jane Eyre](outputs/figures/jane_eyre_arcs.png)

## Three projects

| Book | Question | Method | Output |
|---|---|---|---|
| *The Adventures of Sherlock Holmes* | Who are the main characters? | Named-entity recognition (spaCy) | Character ranking for leitmotifs |
| *Jane Eyre* | How does the mood change? | Sentiment per chapter, VADER against RoBERTa | Emotional arc for a soundscape |
| *Twenty Thousand Leagues Under the Sea* | What do its places feel like? | Entity and keyword extraction, image generation, BLIP-2 captioning | Three location soundscapes |

## What I found

**The two sentiment models agree on the shape of the story but not on its mood.** Across the 38 chapters of *Jane Eyre* the scores correlate strongly (r = 0.84), and both models pick chapter 2 as the lowest point and chapter 38 as the highest. VADER, a word-list method, rates 30 chapters positive; RoBERTa rates only 17. The clearest miss is chapter 27, where Jane leaves Rochester: RoBERTa scores it the second-lowest in the book, while VADER calls it neutral.

**A small captioning model sees objects, not atmosphere.** Unprompted, BLIP-2 (OPT-2.7b) described the Nautilus as "a painting of a room with an aquarium in the background". Asking about lighting and mood helped for that scene, but longer answers fell into repetition loops, and one image was mistaken for a film scene.

## Repository layout

```
data/        Source novels (public domain)
notebooks/   01 Sherlock, 02–03 Jane Eyre, 04–05 Twenty Thousand Leagues
prompts/     Location briefs and image-generation prompts
outputs/     Figures, chapter scores, image captions
scripts/     Comparison plot shown above
```

## Running it

```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
jupyter lab notebooks/
```

Notebooks 01, 02 and 04 run on a laptop in under a minute. Notebooks 03 and 05 download pretrained models and expect a GPU; I ran them on Google Colab.

## Limitations

- RoBERTa sees only the first 512 characters of each paragraph, which covers about 79% of the text. The model was also trained on tweets, not Victorian prose.
- Entity counts are not merged, so "Holmes" and "Sherlock Holmes" are counted separately.
- There is no labelled ground truth, so the sentiment comparison shows agreement between models, not accuracy.

## Tools

spaCy, VADER, Hugging Face Transformers (RoBERTa, BLIP-2), PyTorch, GPT-4o, DALL·E 3, Midjourney, Suno
