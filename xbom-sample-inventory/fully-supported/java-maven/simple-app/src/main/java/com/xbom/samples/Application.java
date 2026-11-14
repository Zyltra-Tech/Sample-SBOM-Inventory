package com.xbom.samples;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

/**
 * Main entry point for the XBOM Sample Spring Boot application.
 *
 * <p>This application demonstrates a simple REST API with JPA persistence,
 * used as a test fixture for SBOM scanner dependency extraction.</p>
 */
@SpringBootApplication
public class Application {

    public static void main(String[] args) {
        SpringApplication.run(Application.class, args);
    }
}
