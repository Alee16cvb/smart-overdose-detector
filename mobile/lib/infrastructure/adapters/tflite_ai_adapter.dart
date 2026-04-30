// Archivo: lib/infrastructure/adapters/tflite_ai_adapter.dart

import 'package:tflite_flutter/tflite_flutter.dart';
import '../../domain/ports/ai_model_port.dart';

class TfLiteAiAdapter implements AiModelPort {
  Interpreter? _interpreter;

  @override
  Future<void> initModel() async {
    try {
      // 1. Cargamos el archivo exacto que registraste en el pubspec.yaml
      _interpreter = await Interpreter.fromAsset('assets/models/modelo_BiLSTM_PMV1_FC.tflite');
      print('✅ Modelo TFLite (BiLSTM) cargado correctamente en memoria.');
    } catch (e) {
      print('❌ Error al cargar el modelo TFLite: $e');
    }
  }

  @override
  Future<int> predictRiskLevel(double bpm) async {
    if (_interpreter == null) {
      print('⚠️ El modelo no está inicializado. Llama a initModel() primero.');
      return -1; // Retorna -1 como indicador de error
    }

    // 2. Preparamos el dato de entrada. 
    // Tu BiLSTM de Python exige la forma [Batch, Timestep, Features] -> [1, 1, 1]
    var input = [ bpmWindow.map((e) => [e]).toList() ];

    // 3. Preparamos el espacio para la salida. 
    // Tenemos 3 clases (Normal, Moderado, Crítico), así que la forma es [1, 3]
    var output = List.filled(1 * 3, 0.0).reshape([1, 3]);

    try {
      // 4. ¡La IA procesa el dato!
      _interpreter!.run(input, output);

      // 5. Obtenemos la lista de probabilidades
      List<double> probabilities = (output[0] as List).cast<double>();
      
      // 6. Buscamos cuál clase tiene el mayor porcentaje de confianza (equivalente a np.argmax)
      double maxProb = probabilities[0];
      int maxIndex = 0;

      for (int i = 1; i < probabilities.length; i++) {
        if (probabilities[i] > maxProb) {
          maxProb = probabilities[i];
          maxIndex = i;
        }
      }

      print('🧠 IA -> BPM: $bpm | Predicción: Clase $maxIndex | Confianza: ${(maxProb * 100).toStringAsFixed(2)}%');
      return maxIndex; 

    } catch (e) {
      print('❌ Error durante la inferencia de la IA: $e');
      return -1;
    }
  }
}