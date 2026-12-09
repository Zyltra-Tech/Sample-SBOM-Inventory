// Package handler provides HTTP handler functions for the user management API.
package handler

import (
	"net/http"
	"strconv"

	"github.com/gin-gonic/gin"
	"github.com/sirupsen/logrus"

	"github.com/xbom-samples/go-service/internal/cache"
)

// User represents a user entity in the system.
type User struct {
	ID    int    `json:"id"`
	Name  string `json:"name" binding:"required"`
	Email string `json:"email" binding:"required,email"`
}

// UserHandler handles HTTP requests for user operations.
type UserHandler struct {
	cache  *cache.RedisCache
	logger *logrus.Logger
}

// NewUserHandler creates a new UserHandler with the given cache and logger.
func NewUserHandler(cache *cache.RedisCache, logger *logrus.Logger) *UserHandler {
	return &UserHandler{
		cache:  cache,
		logger: logger,
	}
}

// ListUsers returns all cached users.
// GET /api/v1/users
func (h *UserHandler) ListUsers(c *gin.Context) {
	h.logger.Info("Listing all users")

	users, err := h.cache.GetAll(c.Request.Context(), "users:*")
	if err != nil {
		h.logger.WithError(err).Error("Failed to list users from cache")
		c.JSON(http.StatusInternalServerError, gin.H{
			"error": "Failed to retrieve users",
		})
		return
	}

	c.JSON(http.StatusOK, gin.H{
		"users": users,
		"count": len(users),
	})
}

// GetUser retrieves a single user by ID.
// GET /api/v1/users/:id
func (h *UserHandler) GetUser(c *gin.Context) {
	idStr := c.Param("id")
	id, err := strconv.Atoi(idStr)
	if err != nil {
		c.JSON(http.StatusBadRequest, gin.H{
			"error": "Invalid user ID",
		})
		return
	}

	h.logger.WithField("user_id", id).Info("Getting user")

	value, err := h.cache.Get(c.Request.Context(), "user:"+idStr)
	if err != nil {
		h.logger.WithError(err).WithField("user_id", id).Error("Failed to get user from cache")
		c.JSON(http.StatusNotFound, gin.H{
			"error": "User not found",
		})
		return
	}

	c.JSON(http.StatusOK, gin.H{
		"user": value,
	})
}

// CreateUser creates a new user and stores it in cache.
// POST /api/v1/users
func (h *UserHandler) CreateUser(c *gin.Context) {
	var user User
	if err := c.ShouldBindJSON(&user); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{
			"error": err.Error(),
		})
		return
	}

	h.logger.WithFields(logrus.Fields{
		"name":  user.Name,
		"email": user.Email,
	}).Info("Creating user")

	key := "user:" + strconv.Itoa(user.ID)
	if err := h.cache.Set(c.Request.Context(), key, user); err != nil {
		h.logger.WithError(err).Error("Failed to cache user")
		c.JSON(http.StatusInternalServerError, gin.H{
			"error": "Failed to create user",
		})
		return
	}

	c.JSON(http.StatusCreated, gin.H{
		"user": user,
	})
}

// DeleteUser removes a user from the cache.
// DELETE /api/v1/users/:id
func (h *UserHandler) DeleteUser(c *gin.Context) {
	idStr := c.Param("id")

	h.logger.WithField("user_id", idStr).Info("Deleting user")

	if err := h.cache.Delete(c.Request.Context(), "user:"+idStr); err != nil {
		h.logger.WithError(err).Error("Failed to delete user from cache")
		c.JSON(http.StatusInternalServerError, gin.H{
			"error": "Failed to delete user",
		})
		return
	}

	c.JSON(http.StatusOK, gin.H{
		"message": "User deleted successfully",
	})
}
