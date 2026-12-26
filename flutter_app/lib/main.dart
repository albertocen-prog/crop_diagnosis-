import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

void main() {
  runApp(const ProviderScope(child: CropDiagnosisApp()));
}

class CropDiagnosisApp extends StatelessWidget {
  const CropDiagnosisApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Crop Diagnosis',
      theme: ThemeData(colorSchemeSeed: Colors.green, useMaterial3: true),
      home: const Scaffold(body: Center(child: Text('Crop Diagnosis MVP'))),
    );
  }
}
