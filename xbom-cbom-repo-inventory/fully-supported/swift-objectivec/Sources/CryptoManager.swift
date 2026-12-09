// Sources/CryptoManager.swift
import Foundation
#if canImport(CryptoKit)
import CryptoKit

@available(macOS 10.15, iOS 13.0, *)
struct CryptoManager {
    static func sha256Digest(_ data: Data) -> SHA256.Digest {
        SHA256.hash(data: data)
    }

    static func sealAesGcm(_ data: Data, key: SymmetricKey) throws -> AES.GCM.SealedBox {
        try AES.GCM.seal(data, using: key)
    }

    static func sealChaChaPoly(_ data: Data, key: SymmetricKey) throws -> ChaChaPoly.SealedBox {
        try ChaChaPoly.seal(data, using: key)
    }

    static func generateEd25519Key() -> Curve25519.Signing.PrivateKey {
        Curve25519.Signing.PrivateKey()
    }
}
#endif
