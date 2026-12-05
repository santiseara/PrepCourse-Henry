import Foundation
import Vision
import AppKit
// stdin: rutas. stdout: ruta<TAB>FACES=n<TAB>h;w;midX;midY||...
while let line = readLine() {
    let path = line.trimmingCharacters(in: .whitespacesAndNewlines)
    if path.isEmpty { continue }
    guard let img = NSImage(contentsOfFile: path),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else {
        print("\(path)\tERR\t"); fflush(stdout); continue }
    let tr = VNRecognizeTextRequest()
    tr.recognitionLevel = .accurate
    tr.usesLanguageCorrection = false
    let fr = VNDetectFaceRectanglesRequest()
    let handler = VNImageRequestHandler(cgImage: cg, options: [:])
    var out: [String] = []; var faces = 0
    do {
        try handler.perform([tr, fr])
        for obs in (tr.results ?? []) {
            guard let top = obs.topCandidates(1).first else { continue }
            if top.confidence < 0.18 { continue }
            let s = top.string.trimmingCharacters(in: .whitespacesAndNewlines)
            if s.count < 1 { continue }
            let b = obs.boundingBox
            out.append(String(format: "%.3f;%.3f;%.3f;%.3f;", b.height, b.width, b.midX, b.midY) + s)
        }
        for f in (fr.results ?? []) { if f.boundingBox.width > 0.07 { faces += 1 } }
    } catch { print("\(path)\tERR\t"); fflush(stdout); continue }
    print("\(path)\tFACES=\(faces)\t\(out.joined(separator: "||"))")
    fflush(stdout)
}
