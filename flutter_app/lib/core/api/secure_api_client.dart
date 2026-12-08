import 'dart:io';

import 'package:dio/dio.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';

class SecureApiClient {
  SecureApiClient(this._baseUrl);

  final String _baseUrl;
  final FlutterSecureStorage _storage = const FlutterSecureStorage();

  Dio get _dio => Dio(BaseOptions(baseUrl: _baseUrl, connectTimeout: const Duration(seconds: 15)));

  Future<Map<String, String>> _headers() async {
    final token = await _storage.read(key: 'access_token');
    return token == null ? {} : {'Authorization': 'Bearer $token'};
  }

  Future<Response> submitDiagnosis(File image, {Map<String, dynamic>? fields}) async {
    final form = FormData.fromMap({
      ...?fields,
      'image': await MultipartFile.fromFile(image.path, filename: 'crop.jpg'),
    });

    return _dio.post('/api/v1/diagnosis', data: form, options: Options(headers: await _headers()));
  }

  Future<void> saveAccessToken(String token) => _storage.write(key: 'access_token', value: token);

  Future<void> clearAccessToken() => _storage.delete(key: 'access_token');
}
