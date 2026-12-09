import 'package:flutter/material.dart';

class DiagnosisScreen extends StatefulWidget {
  const DiagnosisScreen({super.key, this.diagnosisId, this.apiClient});

  final String? diagnosisId;
  final dynamic apiClient;

  @override
  State<DiagnosisScreen> createState() => _DiagnosisScreenState();
}

class _DiagnosisScreenState extends State<DiagnosisScreen> {
  final _correctCodeController = TextEditingController();
  final _commentsController = TextEditingController();
  String _feedbackType = 'incorrect';
  bool _submitting = false;

  @override
  void dispose() {
    _correctCodeController.dispose();
    _commentsController.dispose();
    super.dispose();
  }

  Future<void> _submitFeedback() async {
    if (widget.apiClient == null || widget.diagnosisId == null) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('A diagnosis ID and API client are required to submit feedback.')),
      );
      return;
    }

    setState(() => _submitting = true);
    try {
      await widget.apiClient.submitFeedback(
        diagnosisId: widget.diagnosisId!,
        feedbackType: _feedbackType,
        correctCode: _correctCodeController.text.trim().isEmpty
            ? null
            : _correctCodeController.text.trim(),
        comments: _commentsController.text.trim(),
      );
      if (!mounted) return;
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Feedback submitted for expert review.')),
      );
      _commentsController.clear();
    } catch (_) {
      if (!mounted) return;
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Could not submit feedback. Please try again.')),
      );
    } finally {
      if (mounted) setState(() => _submitting = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Diagnosis')),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text('AI result is decision support, not a definitive diagnosis.'),
            const SizedBox(height: 12),
            const Text('If confidence is low or unknown, do not apply treatment.'),
            const SizedBox(height: 16),
            DropdownButtonFormField<String>(
              value: _feedbackType,
              decoration: const InputDecoration(labelText: 'Feedback type'),
              items: const [
                DropdownMenuItem(value: 'incorrect', child: Text('Incorrect result')),
                DropdownMenuItem(value: 'correct', child: Text('Correct result')),
                DropdownMenuItem(value: 'uncertain', child: Text('Uncertain / needs expert review')),
              ],
              onChanged: (value) => setState(() => _feedbackType = value ?? 'incorrect'),
            ),
            const SizedBox(height: 12),
            TextField(
              controller: _correctCodeController,
              decoration: const InputDecoration(labelText: 'Correct diagnosis code (optional)'),
            ),
            const SizedBox(height: 12),
            TextField(
              controller: _commentsController,
              maxLines: 4,
              maxLength: 5000,
              decoration: const InputDecoration(labelText: 'Comments'),
            ),
            const SizedBox(height: 12),
            FilledButton(
              onPressed: _submitting ? null : _submitFeedback,
              child: _submitting
                  ? const SizedBox(width: 18, height: 18, child: CircularProgressIndicator(strokeWidth: 2))
                  : const Text('Submit feedback'),
            ),
            const SizedBox(height: 8),
            const FilledButton(onPressed: null, child: Text('Find an expert')),
          ],
        ),
      ),
    );
  }
}
