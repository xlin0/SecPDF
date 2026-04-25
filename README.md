# SecPDF - Secure PDF Viewer

A secure internal document viewer that prevents downloading while displaying anti-screenshot watermarks.

## Features

- **Canvas-based Rendering**: PDF.js renders PDF as images, hiding the actual file
- **Dynamic Watermarks**: User info (name, employee ID, IP, timestamp) embedded in watermark
- **Anti-tamper Protection**: MutationObserver prevents watermark removal
- **Keyboard Blocking**: Disabled Ctrl+S, Ctrl+P, Ctrl+C
- **Right-click Disabled**: Context menu blocked
- **Text Selection Disabled**: CSS user-select: none

## Quick Start

```bash
# Start the secure server
python server.py

# Open browser at http://localhost:8080
```

## Project Structure

```
SecPDF/
├── index.html      # Main secure PDF viewer
├── server.py       # Secure HTTP server
├── sample.pdf      # Test PDF (download your own)
├── SPEC.md         # This specification
└── README.md       # Documentation
```

## Security Features

| Feature | Implementation |
|---------|----------------|
| No direct download | PDF rendered as canvas, not file |
| Watermark | Canvas-generated, tiled background |
| Anti-tamper | MutationObserver re-creates watermark |
| Key blocking | Ctrl+S/P/C intercepted |
| No context menu | contextmenu event prevented |

## API Endpoints

- `GET /` - Serve the viewer
- `GET /api/pdf` - Secure PDF endpoint (add your auth logic)

## Configuration

Edit `index.html` to customize:
- `userInfo` variable for watermark content
- `testPdfUrl` for your PDF endpoint
- Scale factor for rendering quality
