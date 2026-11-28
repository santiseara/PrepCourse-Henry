// Recorta el/los objeto(s) en primer plano de una imagen (Vision, VNGenerateForegroundInstanceMaskRequest)
// y guarda un PNG con transparencia. Uso: swift recorte_objeto.swift entrada.png salida.png
import Foundation
import Vision
import CoreImage
import AppKit
let a = CommandLine.arguments
let img = CIImage(contentsOf: URL(fileURLWithPath: a[1]))!
let req = VNGenerateForegroundInstanceMaskRequest()
let h = VNImageRequestHandler(ciImage: img, options: [:])
try h.perform([req])
guard let r = req.results?.first else { print("sin objetos"); exit(1) }
let buf = try r.generateMaskedImage(ofInstances: r.allInstances, from: h, croppedToInstancesExtent: false)
let out = CIImage(cvPixelBuffer: buf)
let ctx = CIContext()
try ctx.writePNGRepresentation(of: out, to: URL(fileURLWithPath: a[2]), format: .RGBA8, colorSpace: CGColorSpaceCreateDeviceRGB())
print("ok", r.allInstances.count)
