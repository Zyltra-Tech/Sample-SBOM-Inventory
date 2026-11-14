#pragma once
#include <string>
#include <vector>

namespace xbom {

class ProcessingEngine {
public:
    ProcessingEngine(const std::string& name);
    std::string processPayload(const std::string& data);
    std::string getVersion() const;

private:
    std::string engineName;
};

} // namespace xbom
