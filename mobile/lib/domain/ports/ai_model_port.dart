// Archivo: lib/domain/ports/ai_model_port.dart

abstract class AiModelPort {
  /// Inicializa el modelo de IA
  Future<void> initModel();

  /// Recibe los BPM y devuelve el nivel de riesgo:
  /// 0 = Normal, 1 = Moderado, 2 = Crítico
  Future<int> predictRiskLevel(List<double> bpmWindow);
}