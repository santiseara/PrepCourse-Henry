import Foundation
import Vision
import AppKit
// stdin: rutas de imagen. stdout: ruta \t x0 \t y0 \t x1 \t y1 \t conf \t texto  (pixeles, origen arriba-izq), una linea por texto
while let line = readLine() {
    let path = line.trimmingCharacters(in: .whitespacesAndNewlines)
    if path.isEmpty { continue }
    guard let img = NSImage(contentsOfFile: path),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { continue }
    let W = Double(cg.width), H = Double(cg.height)
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = false
    req.recognitionLanguages = ["it-IT", "fr-FR", "en-US"]
    let handler = VNImageRequestHandler(cgImage: cg, options: [:])
    try? handler.perform([req])
    for obs in (req.results ?? []) {
        guard let top = obs.topCandidates(1).first else { continue }
        let b = obs.boundingBox
        let x0 = b.minX * W, x1 = b.maxX * W, y0 = (1 - b.maxY) * H, y1 = (1 - b.minY) * H
        let s = top.string.replacingOccurrences(of: "\t", with: " ")
        print(String(format: "%@\t%.0f\t%.0f\t%.0f\t%.0f\t%.2f\t%@", path, x0, y0, x1, y1, top.confidence, s))
    }
    print("\(path)\t#")
    fflush(stdout)
}
