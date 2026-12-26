import 'package:flutter/material.dart';

class CropLocationScreen extends StatelessWidget {
  const CropLocationScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Crop and Location')),
      body: const Padding(
        padding: EdgeInsets.all(16),
        child: Column(
          children: [
            TextField(decoration: InputDecoration(labelText: 'Crop type')),
            SizedBox(height: 12),
            TextField(decoration: InputDecoration(labelText: 'Region or coordinates')),
            SizedBox(height: 12),
            Text('Location is optional and helps provide region-aware guidance.'),
          ],
        ),
      ),
    );
  }
}
