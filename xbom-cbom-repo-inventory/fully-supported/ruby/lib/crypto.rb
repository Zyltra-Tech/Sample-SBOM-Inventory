# lib/crypto.rb
require 'openssl'
require 'digest'

module XbomCrypto
  def self.encrypt_aes256_gcm(plaintext, key, iv)
    cipher = OpenSSL::Cipher.new('AES-256-GCM')
    cipher.encrypt
    cipher.key = key
    cipher.iv = iv
    encrypted = cipher.update(plaintext) + cipher.final
    [encrypted, cipher.auth_tag]
  end

  def self.generate_ec_p256
    OpenSSL::PKey::EC.generate('prime256v1')
  end

  def self.sha256_hex(data)
    Digest::SHA256.hexdigest(data)
  end
end
