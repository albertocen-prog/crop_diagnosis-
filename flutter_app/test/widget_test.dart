import 'package:crop_diagnosis_app/main.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  testWidgets('app displays the crop diagnosis title', (tester) async {
    await tester.pumpWidget(const CropDiagnosisApp());

    expect(find.text('Crop Diagnosis'), findsOneWidget);
  });
}
