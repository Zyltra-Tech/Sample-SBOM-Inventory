cmake_minimum_required(VERSION 3.20)
project(xbom_sample_engine VERSION 1.2.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(OpenSSL REQUIRED)
find_package(ZLIB REQUIRED)

add_executable(engine
    src/main.cpp
    src/engine.cpp
)

target_link_libraries(engine PRIVATE
    OpenSSL::SSL
    OpenSSL::Crypto
    ZLIB::ZLIB
)
