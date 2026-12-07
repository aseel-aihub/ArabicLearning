#!/bin/bash
set -e
cd "$(dirname "$0")"
npm install
npm run typecheck
npm test
npm run build
npm run dev -- --open
