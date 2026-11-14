package com.xbom.samples.api;

import com.google.gson.Gson;
import com.xbom.samples.core.CoreService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class ApiApplication {
    private static final Logger logger = LoggerFactory.getLogger(ApiApplication.class);
    private final CoreService coreService = new CoreService();
    private final Gson gson = new Gson();

    public String handleRequest(String body) {
        String processed = coreService.process(body);
        return gson.toJson(processed);
    }
}
