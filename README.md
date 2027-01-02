# LocalAI Agent

Android-first private interface for a local AI agent. Built with Expo React Native and packaged as an APK by GitHub Actions.

## Current app
- Home dashboard and bridge connection test
- Local chat UI with on-device message history
- Editable bridge and llama.cpp server addresses
- Task and file workspace placeholders (clearly marked until the bridge APIs are implemented)
- No account or cloud sign-in

## Build an APK
Every push to `main` runs **Build Android APK**. Open the repository's **Actions** tab, select the latest successful run, and download the `LocalAI-Agent-APK` artifact.

## Local development
1. Install Node.js 20.
2. Run `npm install`.
3. Run `npx expo start` to preview with Expo Go.
4. The GitHub workflow runs Expo prebuild and Gradle to produce the Android APK.

## Connection notes
Default bridge URL: `http://127.0.0.1:8000`. Default llama.cpp URL: `http://127.0.0.1:8080`. The bridge is a separate Termux service and is not included yet. The chat screen calls `POST /chat` on the bridge. Until the bridge is running, the app will show a connection error rather than fake an AI response.

Use loopback only when the app and bridge run on the same phone. For a different device, use the host device's LAN IP and keep the service behind a trusted private network. Do not expose an unauthenticated bridge to the public internet.
