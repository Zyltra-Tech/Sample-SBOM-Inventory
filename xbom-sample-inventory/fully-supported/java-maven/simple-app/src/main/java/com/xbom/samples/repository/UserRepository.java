package com.xbom.samples.repository;

import com.xbom.samples.model.User;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

/**
 * JPA repository interface for {@link User} entity operations.
 *
 * <p>Spring Data JPA automatically provides the implementation at runtime.
 * Custom query methods follow Spring Data naming conventions.</p>
 */
@Repository
public interface UserRepository extends JpaRepository<User, Long> {

    /**
     * Find a user by their email address.
     *
     * @param email the email to search for
     * @return the user if found
     */
    Optional<User> findByEmail(String email);

    /**
     * Find all active users.
     *
     * @return list of active users
     */
    List<User> findByActiveTrue();

    /**
     * Check if a user with the given email already exists.
     *
     * @param email the email to check
     * @return true if a user with this email exists
     */
    boolean existsByEmail(String email);
}
