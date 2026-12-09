// lib/main.dart
import 'package:http/http.dart' as http;
import 'package:intl/intl.dart';

void main() async {
  final now = DateTime.now();
  final formatted = DateFormat.yMd().format(now);
  print('Running Dart sample on $formatted');
}
