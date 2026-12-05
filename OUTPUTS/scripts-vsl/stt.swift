import Foundation
import Speech
import AVFoundation

// Lee rutas de wav por stdin. Por cada una imprime:  RUTA<TAB>palabra;inicio;fin|palabra;inicio;fin...
// Usa el reconocedor de macOS en el dispositivo, que devuelve el tiempo real de cada palabra.

var autorizado = false
var listoAuth = false
SFSpeechRecognizer.requestAuthorization { st in
    autorizado = (st == .authorized)
    listoAuth = true
}
while !listoAuth { RunLoop.current.run(until: Date().addingTimeInterval(0.05)) }
guard autorizado else { print("ERROR AUTORIZACION"); exit(2) }

guard let rec = SFSpeechRecognizer(locale: Locale(identifier: "en-US")) else {
    print("ERROR LOCALE"); exit(3)
}
guard rec.isAvailable else { print("ERROR NO DISPONIBLE"); exit(4) }

while let linea = readLine() {
    let ruta = linea.trimmingCharacters(in: .whitespacesAndNewlines)
    if ruta.isEmpty { continue }
    let url = URL(fileURLWithPath: ruta)
    let req = SFSpeechURLRecognitionRequest(url: url)
    req.shouldReportPartialResults = true
    req.requiresOnDeviceRecognition = true
    if #available(macOS 13.0, *) { req.addsPunctuation = true }
    req.taskHint = .dictation

    var listo = false
    var salida = "ERROR SIN RESULTADO"
    // El motor en el dispositivo va cerrando tramos: hay que juntar TODOS los
    // segmentos que pasan, no solo los del ultimo resultado final.
    var acum: [Int: (String, Double, Double)] = [:]
    rec.recognitionTask(with: req) { res, err in
        if let err = err {
            if acum.isEmpty { salida = "ERROR " + err.localizedDescription }
            listo = true; return
        }
        guard let res = res else { return }
        for sg in res.bestTranscription.segments where sg.timestamp > 0 || sg.substring != "" {
            let k = Int((sg.timestamp * 100).rounded())
            acum[k] = (sg.substring, sg.timestamp, sg.timestamp + sg.duration)
        }
        if res.isFinal { listo = true }
    }
    let limite = Date().addingTimeInterval(240)
    while !listo && Date() < limite { RunLoop.current.run(until: Date().addingTimeInterval(0.05)) }
    if !acum.isEmpty {
        salida = acum.keys.sorted().map { k -> String in
            let (w, a, b) = acum[k]!
            return "\(w);\(String(format: "%.3f", a));\(String(format: "%.3f", b))"
        }.joined(separator: "|")
    }
    print(ruta + "\t" + salida)
    fflush(stdout)
}
