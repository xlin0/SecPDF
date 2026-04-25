# SecPDF Specification

## Project Overview

**Project Name**: SecPDF (Secure PDF Viewer)  
**Type**: Web Application  
**Core Functionality**: Secure internal document viewer that renders PDFs as canvas images with anti-screenshot watermarking and download prevention.  
**Target Users**: Internal employees viewing confidential documents

## Technical Specification

### Architecture

- **Frontend**: Pure HTML/JS with PDF.js
- **Backend**: Python HTTP server (extensible)
- **PDF Rendering**: Mozilla PDF.js library

### Core Features

#### 1. Canvas-based PDF Rendering
- Use PDF.js to convert PDF pages to HTML5 Canvas elements
- Render at 1.5x scale for clarity
- Support multi-page scrolling

#### 2. Dynamic Watermark System
- Generate watermark using HTML5 Canvas
- Content: Employee name, ID, IP address, timestamp
- Tiled background pattern (repeat)
- 25-degree rotation for visibility
- Opacity: 0.25 (semi-transparent)
- `pointer-events: none` to allow page interaction

#### 3. Anti-tamper Protection (MutationObserver)
- Monitor DOM for watermark layer removal
- Monitor attribute changes (opacity, display)
- Auto-restore watermark if tampered
- Log warning to console

#### 4. Keyboard Blocking
- Block Ctrl+S (Save)
- Block Ctrl+P (Print)
- Block Ctrl+C (Copy)
- Show alert on blocked action

#### 5. Context Menu Blocking
- Prevent default right-click menu
- Block drag operations

#### 6. CSS Protections
- `user-select: none` on body
- `-webkit-user-select: none`

## UI/UX Specification

### Layout
- Full viewport height container
- Centered PDF pages with shadow
- 20px vertical padding between pages
- Max 95% width for responsiveness

### Visual Design
- Background: #f2f2f2 (light gray)
- Page background: white
- Shadow: 0 4px 8px rgba(0,0,0,0.1)
- Watermark color: rgba(150, 150, 150, 0.25)

### Components
- `#pdf-container` - Main scrolling container
- `#watermark-layer` - Fixed overlay for watermark

## Acceptance Criteria

1. ✅ PDF renders as canvas images (not embedded PDF)
2. ✅ Watermark displays user info in tiled pattern
3. ✅ Watermark persists after attempted removal via DevTools
4. ✅ Right-click shows no context menu
5. ✅ Ctrl+S/P/C show alert and are blocked
6. ✅ Text cannot be selected
7. ✅ Server serves files with proper CORS headers

## Security Notes

- This is client-side security only (cannot prevent system-level screenshots)
- True security requires backend authentication
- For production: add JWT/session validation on PDF API endpoint
