import 'package:flutter/material.dart';

class CaptureScreen extends StatelessWidget {
  const CaptureScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Capture Crop Image')),
      body: const Padding(
        padding: EdgeInsets.all(16),
        child: Column(
          children: [
            Text('Capture the whole leaf and affected area in natural light.'),
            SizedBox(height: 12),
            Text('Maximum upload size: 10 MB'),
            SizedBox(height: 12),
            FilledButton(onPressed: null, child: Text('Take or choose photo')),
          ],
        ),
      ),
    );
  }
}
