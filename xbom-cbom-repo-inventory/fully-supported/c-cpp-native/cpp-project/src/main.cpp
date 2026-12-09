#include "engine.hpp"
#include <iostream>

int main(int argc, char* argv[]) {
    xbom::ProcessingEngine engine("SampleEngine");
    std::cout << "Engine version: " << engine.getVersion() << std::endl;
    std::cout << "SHA256 test: " << engine.processPayload("test payload") << std::endl;
    return 0;
}
