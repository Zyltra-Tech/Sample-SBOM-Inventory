// CryptoHelper.cs
using System;
using System.Security.Cryptography;

namespace XbomSample;

public static class CryptoHelper
{
    public static byte[] EncryptAes256Gcm(byte[] key, byte[] nonce, byte[] plaintext, out byte[] tag)
    {
        tag = new byte[16];
        var ciphertext = new byte[plaintext.Length];
        using var aes = new AesGcm(key, 16);
        aes.Encrypt(nonce, plaintext, ciphertext, tag);
        return ciphertext;
    }

    public static byte[] ComputeSha256(byte[] data) => SHA256.HashData(data);

    public static ECDsa CreateEcdsaP256() => ECDsa.Create(ECCurve.NamedCurves.nistP256);

    public static byte[] DerivePbkdf2Sha256(string password, byte[] salt) =>
        Rfc2898DeriveBytes.Pbkdf2(password, salt, 600_000, HashAlgorithmName.SHA256, 32);
}
