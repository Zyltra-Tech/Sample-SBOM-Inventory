# ============================================================================
# Makefile — XBOM C Native Sample Project
#
# Demonstrates linking against system libraries:
#   - libssl / libcrypto (OpenSSL)
#   - libcurl
#   - libz (zlib)
#
# These linker flags (-l) are what XBOM detects when inspecting Makefiles.
# ============================================================================

CC       := gcc
CFLAGS   := -Wall -Wextra -Wpedantic -std=c11 -O2
LDFLAGS  :=
LIBS     := -lssl -lcrypto -lcurl -lz -ldl -lpthread

# Directories
SRCDIR   := src
BUILDDIR := build
TARGET   := $(BUILDDIR)/xbom-c-sample

# Source files
SRCS     := $(SRCDIR)/main.c $(SRCDIR)/network.c
OBJS     := $(patsubst $(SRCDIR)/%.c,$(BUILDDIR)/%.o,$(SRCS))

# Include paths (adjust for your system)
INCLUDES := -I$(SRCDIR)

# pkg-config integration (optional, if available)
PKG_CONFIG_LIBS := openssl libcurl zlib
PKG_CFLAGS  := $(shell pkg-config --cflags $(PKG_CONFIG_LIBS) 2>/dev/null)
PKG_LDFLAGS := $(shell pkg-config --libs $(PKG_CONFIG_LIBS) 2>/dev/null)

ifdef PKG_CFLAGS
    CFLAGS  += $(PKG_CFLAGS)
    LIBS     = $(PKG_LDFLAGS) -ldl -lpthread
endif

# ============================================================================
# Build Rules
# ============================================================================

.PHONY: all clean help

all: $(TARGET)

$(TARGET): $(OBJS) | $(BUILDDIR)
	$(CC) $(LDFLAGS) -o $@ $^ $(LIBS)
	@echo "[+] Built: $@"

$(BUILDDIR)/%.o: $(SRCDIR)/%.c | $(BUILDDIR)
	$(CC) $(CFLAGS) $(INCLUDES) -c -o $@ $<

$(BUILDDIR):
	mkdir -p $(BUILDDIR)

clean:
	rm -rf $(BUILDDIR)
	@echo "[+] Cleaned build artifacts"

help:
	@echo "Targets:"
	@echo "  all     - Build the sample binary (default)"
	@echo "  clean   - Remove build artifacts"
	@echo "  help    - Show this message"
	@echo ""
	@echo "Dependencies: libssl, libcrypto, libcurl, libz"
	@echo "Install (Debian/Ubuntu): sudo apt install libssl-dev libcurl4-openssl-dev zlib1g-dev"
	@echo "Install (RHEL/Fedora):   sudo dnf install openssl-devel libcurl-devel zlib-devel"
