#include "engine.hpp"
#include <iostream>
#include <openssl/sha.h>
#include <zlib.h>
#include <iomanip>
#include <sstream>

namespace xbom {

ProcessingEngine::ProcessingEngine(const std::string& name) : engineName(name) {}

std::string ProcessingEngine::processPayload(const std::string& data) {
    unsigned char hash[SHA256_DIGEST_LENGTH];
    SHA256(reinterpret_cast<const unsigned char*>(data.data()), data.size(), hash);
    std::stringstream ss;
    for (int i = 0; i < SHA256_DIGEST_LENGTH; ++i) {
        ss << std::hex << std::setw(2) << std::setfill('0') << static_cast<int>(hash[i]);
    }
    return ss.str();
}

std::string ProcessingEngine::getVersion() const {
    return "1.2.0";
}

} // namespace xbom
