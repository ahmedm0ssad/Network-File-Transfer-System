# Network File Transfer and Communication System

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