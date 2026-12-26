# Flutter App

Flutter mobile application for crop diagnosis.

## Run

Install Flutter, then from this directory:

```bash
flutter pub get
flutter run
```

Android and iOS project scaffolding is included. Building for iOS requires macOS
with Xcode installed.

## Check

```bash
flutter analyze
flutter test
```

## Structure

- `lib/providers/` — Riverpod/Provider state management
- `lib/features/camera_gallery/` — camera and gallery capture
- `lib/features/crop_location/` — crop and location input
- `lib/features/diagnosis/` — diagnosis and treatment screens
- `lib/core/api/` — secure API client
