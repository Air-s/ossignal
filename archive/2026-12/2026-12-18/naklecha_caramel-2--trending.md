# naklecha/caramel-2

来源: https://github.com/naklecha/caramel-2

---

Caramel-2, a voice model that runs on your MacBook

## README 摘录

# Caramel-2, a voice model that runs on your MacBook

![Caramel-2](cover.png)

**Caramel-2 is a 1.1B parameter text-to-speech model that we believe is the current state-of-the-art at producing human-sounding audio.** It's free, open source and runs on consumer-grade hardware.

You type a sentence and it says it like a person would. It can laugh, hesitate and stutter the way humans do. There are two English voices, one female and one male, and everything runs offline on a Mac with Apple Silicon.

It was built entirely on [Cloudy](https://cloudy.so).

- [Listen to it](https://cloudy.so/caramel), the post has 16 clips
- [Download the model](https://huggingface.co/naklecha/caramel-2) from Hugging Face
- It's free to use, including commercially

## set it up

The easy way is to let your coding agent do it. Copy this prompt into Claude Code, Codex or Cursor. It asks what you want to make first, then sets everything up. If you don't have a Mac, it can try to get Caramel-2 running on what you do have, like an NVIDIA GPU. We've only tested it on Macs.

```text
Help me set up Caramel-2 and make something magical with it. Caramel-2 is a free, open source text-to-speech model that sounds like a real person talking. You handle the setup, I'll bring the ideas.

What it can do:
- Two English voices in one model, caramel-2-female and caramel-2-male, so two people can talk to each other.
- Six tones: normal, thinking, happy, excited, serious and shout.
- Pauses. Write <p:200>, <p:500> or <p:900> in the text for a short, medium or long one. They are hints, so the exact length varies.
- Hesitations and stutters. Type them the way people say them, like "um," or "I... I think so".
- Laughs and breaths. They come from the model when the line calls for them. There is no tag for them.
- A different take of the same line with another --seed. By default it makes four takes and keeps the cleanest. --best-of 1 makes one, about twice as fast.
- Streaming from Python, so audio starts playing while the rest is still being made. On an M3 Pro the first sound takes about 0.2 seconds.
- A local web page where I can type text, pick a voice and a tone, and hear it. Start it with .venv/bin/python web.py.
- It saves 48 kHz WAV files, and everything runs offline.

1. Look at my computer before you install anything. Caramel-2 is built for MacBooks and other Macs with Apple Silicon, and needs about 4 GB of free disk space.

2. Then talk to me, in one short message:
   - Tell me in a few friendly sentences what Caramel-2 can do, and that we can build something magical with it.
   - Give me three or four ideas. If you already know what I'm working on, fit them to that. Some starting points: a bedtime story with my kid's name in it, a phone call between two old friends, a tiny podcast about something I love, a voice for my app or game.
   - Ask me what topic I want to hear first, and whether I have something bigger in mind.
   - If this isn't a Mac with Apple Silicon, say so kindly. Explain that Caramel-2 is built for MacBooks and can be ported to other hardware, such as an NVIDIA GPU, and ask if I'd like you to do that.
   Wait for my answer. If I have no topic, pick a fun one yourself.

3. Set it up. On a Mac, check for git, uv and ffmpeg, and install any that are missing with Homebrew. Then run:
   git clone https://github.com/naklecha/caramel-2.git
   cd caramel-2
   uv venv --python 3.12 .venv
   uv pip install --python .venv/bin/python -r requirements.txt
   .venv/bin/hf download naklecha/caramel-2 config.json tokenizer.json model.safetensors vocoder.safetensors voices.safetensors --local-dir weights
   The model is about 2.4 GB. Read README.md while it downloads.

   If I said yes to a port, get the code and the model the same way, but leave mlx out of the install. On Linux with an NVIDIA GPU, first try MLX's own CUDA build, mlx[cuda] at the version in requirements.txt. caramel.py may run on it with few changes. If that doesn't work, or on other hardware, rewrite the MLX parts in PyTorch. The whole model is in caramel.py and the weights are ordinary safetensors files. Nobody has tested Caramel-2 off a Mac yet, so tell me how it goes, and check that the speech is clear and says the right words before you call it done.

4. Make the first recording about my topic. Write a short script the way people really talk, with a hesitation, a pause or a change of tone where it fits, and use both voices if it suits the topic. Make each line its own file, one to three sentences long, since long text causes more mistakes. Write numbers out as words. For example:
   .venv/bin/python caramel.py --tone happy -o 01.wav "Wait, hold on... you actually got the apartment?"
   .venv/bin/python caramel.py --voice caramel-2-male -o 02.wav "I did. <p:500> I, um... I still can't believe it."
   Files are saved in generations/. Join the lines with ffmpeg and play the result for me, with afplay on a Mac. If a line sounds off, try another seed.

5. Ask me what I think and wha
