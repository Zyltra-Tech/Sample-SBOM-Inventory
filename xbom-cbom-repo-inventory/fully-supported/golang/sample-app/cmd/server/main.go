// Package main is the entry point for the xbom-samples Go HTTP microservice.
// It demonstrates a typical Go web service setup using Gin, Logrus, Viper, and Zap.
package main

import (
	"fmt"
	"os"

	"github.com/gin-gonic/gin"
	"github.com/sirupsen/logrus"
	"github.com/spf13/viper"
	"go.uber.org/zap"

	"github.com/xbom-samples/go-service/internal/cache"
	"github.com/xbom-samples/go-service/internal/handler"
)

func main() {
	// Initialize structured logger (Zap) for production use
	logger, err := zap.NewProduction()
	if err != nil {
		logrus.Fatalf("failed to initialize zap logger: %v", err)
	}
	defer logger.Sync()

	// Load configuration using Viper
	viper.SetConfigName("config")
	viper.SetConfigType("yaml")
	viper.AddConfigPath(".")
	viper.AddConfigPath("./config")

	// Set defaults
	viper.SetDefault("server.port", 8080)
	viper.SetDefault("redis.addr", "localhost:6379")
	viper.SetDefault("redis.db", 0)

	if err := viper.ReadInConfig(); err != nil {
		logrus.WithError(err).Warn("No config file found, using defaults and environment variables")
	}

	// Allow environment variable overrides
	viper.AutomaticEnv()

	// Initialize Redis cache
	redisAddr := viper.GetString("redis.addr")
	redisDB := viper.GetInt("redis.db")
	cacheClient := cache.NewRedisCache(redisAddr, redisDB)
	defer cacheClient.Close()

	logrus.WithFields(logrus.Fields{
		"redis_addr": redisAddr,
		"redis_db":   redisDB,
	}).Info("Redis cache initialized")

	// Set up Gin router
	if viper.GetString("env") == "production" {
		gin.SetMode(gin.ReleaseMode)
	}

	router := gin.Default()

	// Register routes
	userHandler := handler.NewUserHandler(cacheClient, logrus.StandardLogger())
	api := router.Group("/api/v1")
	{
		api.GET("/users", userHandler.ListUsers)
		api.GET("/users/:id", userHandler.GetUser)
		api.POST("/users", userHandler.CreateUser)
		api.DELETE("/users/:id", userHandler.DeleteUser)
	}

	// Health check endpoint
	router.GET("/health", func(c *gin.Context) {
		c.JSON(200, gin.H{
			"status": "healthy",
		})
	})

	// Start server
	port := viper.GetInt("server.port")
	addr := fmt.Sprintf(":%d", port)

	logger.Info("Starting server", zap.String("addr", addr))
	logrus.WithField("port", port).Info("Server starting")

	if err := router.Run(addr); err != nil {
		logrus.WithError(err).Fatal("Failed to start server")
		os.Exit(1)
	}
}
