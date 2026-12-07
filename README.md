 
# Arabic Learning

### Making Arabic Education Accessible to Everyone

An adaptive Arabic learning platform designed to make language education a natural part of everyday life through personalized learning experiences, interactive activities, and intelligent tutoring.

[![Live Demo](https://img.shields.io/badge/Live_Demo-Explore_Now-333333?style=for-the-badge&logo=vercel&logoColor=white)](https://arabic-learning-self.vercel.app)
[![Status](https://img.shields.io/badge/Status-Prototype-777777?style=for-the-badge)](https://arabic-learning-self.vercel.app)

---

## Live Demo

Explore the interactive web prototype directly from your browser.

**[Launch Arabic Learning](https://arabic-learning-self.vercel.app)**

The prototype is accessible on both mobile and desktop devices without requiring installation.

---

## About the Project

We believe that learning a new language should be accessible to everyone.

Arabic Learning is designed to make Arabic education more flexible, personalized, and connected to everyday life. Rather than following a fixed curriculum, the platform adapts the learning experience to each learner's proficiency, goals, environment, available time, and previous performance.

Our vision is to empower anyone to learn Arabic with confidence, wherever they are and at their own pace.

---

## The Problem

Traditional language learning platforms often rely on standardized learning paths that do not adequately consider individual needs.

Learners may experience:

- Limited personalization.
- Inflexible learning schedules.
- Insufficient practical language activities.
- Difficulty connecting lessons to real-world situations.
- Limited feedback on individual learning progress.

Arabic Learning aims to address these challenges through a context-aware and adaptive educational experience.

---

## Our Solution

A personalized learning environment that adapts to the learner instead of requiring the learner to adapt to a fixed educational system.

The platform considers:

- Starting proficiency level.
- Individual learning goals.
- Available learning time.
- Current learning environment.
- Ability to listen and speak.
- Previous performance and learning history.

These inputs help generate relevant learning sessions and support continuous educational progression.

---

## Key Features

### Adaptive Learning

Personalized learning sessions based on individual preferences, proficiency, learning objectives, and previous assessment results.

### Flexible Learning Sessions

Educational content organized around different available learning durations:

- 5 minutes
- 10 minutes
- 15 minutes
- 20 minutes
- 30 minutes

### Interactive Learning Content

A structured learning experience combining original educational videos, vocabulary practice, Arabic pronunciation playback, interactive handwriting, and comprehension assessments.

### Listen & Speak

Learners can listen to Arabic words and expressions while practicing vocabulary.

AI-powered speaking feedback is planned for future integration, enabling learners to receive personalized guidance on their spoken Arabic.

### Interactive Handwriting

Practice Arabic letters and words using an interactive digital canvas that supports mouse and touch input.

### Linguistic Fingerprint

An internal learner profile designed to evolve through learning activities, assessment results, and previous mistakes.

The profile supports personalized recommendations and helps determine suitable future learning objectives.

### Learning Progress

An integrated learner dashboard that presents actual learning activity, assessment results, vocabulary practice, and personalized recommendations.

### Discover Your World

A visual learning concept designed to transform everyday surroundings into Arabic vocabulary.

Future AI-powered image understanding will identify objects within photographs and present their Arabic names, translations, and pronunciation.

### Responsive Interface

A minimal, monochromatic, Liquid Glass-inspired interface designed for mobile and desktop experiences.

---

## Learning Journey

The platform follows a structured learning cycle that prioritizes understanding and practice before assessment.

```mermaid
flowchart TD
    A[Learning Preferences] --> B[Personalized Session]
    B --> C[Watch]
    C --> D[Listen and Speak]
    D --> E[Write]
    E --> F[Assessment]
    F --> G[Learning Results]
    G --> H[Update Learner Profile]
    H --> I[Next Personalized Lesson]
    I --> B
```

---

## Learning Goals

The platform supports different educational objectives:

- Conversation
- Travel
- Work
- Study
- Reading and Writing
- Pronunciation
- Vocabulary Development

Learning content is organized across three provisional starting levels:

- Beginner
- Elementary
- Intermediate

---

## Technology Stack

| Technology | Purpose |
|---|---|
| React | Web application development |
| TypeScript | Application logic and type safety |
| Vite | Frontend development and build system |
| CSS & SVG | Responsive design and visual interactions |
| SwiftUI | Native Apple application development |
| Python | Backend development |
| FastAPI | Backend services and API architecture |
| Canvas API | Interactive Arabic handwriting |
| Web Speech API | Browser-based pronunciation playback |
| LocalStorage | Learning preferences and progress persistence |
| Tesseract.js | Supporting text recognition capability |
| ElevenLabs | Planned conversational AI integration |
| Vercel | Web application deployment |

---

## System Architecture

```mermaid
flowchart TD
    A[Web Application - React] --> C[Adaptive Learning Engine]
    B[Native Apple App - SwiftUI] -. Planned Integration .-> C

    C --> D[Learning Preferences]
    C --> E[Educational Content]
    C --> F[Assessment Engine]
    C --> G[Linguistic Fingerprint]

    G --> H[Personalized Recommendations]
    F --> G

    A --> I[Learning Progress Dashboard]

    J[AI Voice Tutor] -. Future Integration .-> K[Backend Services]
    L[AI Visual Learning] -. Future Integration .-> K
    M[AI Speaking Evaluation] -. Future Integration .-> K

    K -. Planned Integration .-> C
```

---

## Project Structure

```text
ArabicLearning/
├── WebApp/
│   ├── src/
│   ├── public/
│   ├── tests/
│   └── package.json
│
├── WebBackend/
│
├── ArabicLearning/
│
├── References/
│
├── Documentation/
│
├── .gitignore
└── README.md
```

---

## Getting Started

### Prerequisites

- Node.js
- npm
- Git

### Run the Web Application Locally

Clone the repository or download the source code.

Navigate to the web application directory:

```bash
cd WebApp
```

Install the dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open the local URL displayed in the terminal.

### Build for Production

```bash
npm run build
```

### Run Automated Tests

```bash
npm run typecheck
npm test
```

---

## Development Status

| Feature | Status |
|---|---|
| Web Prototype | Available |
| Adaptive Learning Engine | Implemented |
| Original Educational Videos | Implemented |
| Interactive Vocabulary Practice | Implemented |
| Arabic Pronunciation Playback | Implemented |
| Interactive Handwriting | Implemented |
| Learning Assessments | Implemented |
| Learning Progress Dashboard | Implemented |
| Linguistic Fingerprint | Initial Implementation |
| Native Apple Application | In Development |
| Conversational AI Tutor | Planned Integration |
| AI Speaking Evaluation | Planned Integration |
| AI Visual Learning | Planned Integration |
| Multilingual Translation | Future Development |

The current web application represents an early interactive prototype developed for demonstration and evaluation purposes.

Live AI conversations, automated pronunciation evaluation, and AI-powered object recognition are not enabled in the public prototype.

---

## Future Roadmap

- Complete the native Apple application.
- Integrate an intelligent conversational Arabic tutor.
- Introduce AI-powered speaking evaluation and personalized feedback.
- Enable real-world visual learning through image understanding.
- Expand multilingual learning support.
- Extend the adaptive learning curriculum.
- Improve learner proficiency estimation.
- Expand accessibility and cross-platform compatibility.
- Evaluate educational effectiveness through real learner testing.

---

## Privacy and Responsible AI

The project aims to provide a responsible and transparent learning experience.

Learner progress is based on actual recorded activities and assessment results. Unavailable or unassessed AI capabilities are not presented as completed evaluations.

Sensitive API credentials are not exposed in the public application. Advanced AI services will require appropriate authorization, privacy safeguards, and controlled usage before activation.

---

## Project Vision

Our vision extends beyond teaching Arabic through traditional lessons.

We aim to build an intelligent learning companion that understands individual needs, adapts to everyday circumstances, and creates meaningful educational opportunities wherever life takes the learner.

Technology should make education more accessible, flexible, and inclusive.

---

**Learn at your own pace, where life takes you.**
