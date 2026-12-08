import 'package:flutter_riverpod/flutter_riverpod.dart';

final diagnosisProvider = StateProvider<String>((ref) => 'Awaiting diagnosis');
final offlineQueueProvider = StateProvider<int>((ref) => 0);
final selectedLocaleProvider = StateProvider<String>((ref) => 'en');
final highContrastProvider = StateProvider<bool>((ref) => false);
