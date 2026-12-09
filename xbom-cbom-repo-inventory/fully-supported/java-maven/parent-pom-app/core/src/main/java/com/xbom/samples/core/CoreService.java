package com.xbom.samples.core;

import com.google.common.base.Strings;
import org.apache.commons.lang3.StringUtils;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class CoreService {
    private static final Logger logger = LoggerFactory.getLogger(CoreService.class);

    public String process(String input) {
        logger.info("Processing input: {}", input);
        return StringUtils.capitalize(Strings.nullToEmpty(input));
    }
}
