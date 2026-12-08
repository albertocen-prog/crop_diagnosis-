import 'package:flutter/material.dart';

class DiagnosisScreen extends StatelessWidget {
  const DiagnosisScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Diagnosis')),
      body: const Padding(
        padding: EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('AI result is decision support, not a definitive diagnosis.'),
            SizedBox(height: 12),
            Text('If confidence is low or unknown, do not apply treatment.'),
            SizedBox(height: 12),
            FilledButton(onPressed: null, child: Text('Find an expert')),
            SizedBox(height: 8),
            FilledButton(onPressed: null, child: Text('Report incorrect result')),
          ],
        ),
      ),
    );
  }
}
