# Network File Transfer and Communication System

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c?style=flat&logo=python&logoColor=white)](https://matplotlib.org/)

A Python implementation of reliable file transfer over both **UDP** and **TCP**, with retransmission handling, acknowledgment mechanisms, and performance visualization.

## Overview

- **UDP file transfer** — custom stop-and-wait / windowed protocol with packet chunking, sequence IDs, acknowledgments, and **retransmission on timeout**.
- **TCP file transfer** — socket-based reliable file transfer (client/server).
- **Performance metrics visualization** — packet ID vs. time plots, retransmission counts, window sizes, and timeout intervals via matplotlib.

## Structure

```
├── src/
│   ├── Sender.py       # UDP sender with retransmission + plotting
│   ├── Receiver.py     # UDP receiver with ACK handling
│   └── plot.py         # auxiliary plotting helpers
├── samples/
│   ├── small_file.jpeg
│   ├── medium_file.jpeg
│   └── large_file.jpeg
└── README.md
```

## Requirements

- Python 3
- `matplotlib`

---

## Author

**Ahmed Mossad** — Data Science & AI, Zewail City

- GitHub: [@ahmedm0ssad](https://github.com/ahmedm0ssad)
- LinkedIn: [Ahmed Mossad](https://linkedin.com/in/ahmed-mossad-4528202b2)