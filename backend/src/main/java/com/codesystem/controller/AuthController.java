package com.codesystem.controller;

import com.codesystem.model.User;
import com.codesystem.model.UserProfile;
import com.codesystem.repository.UserProfileRepository;
import com.codesystem.repository.UserRepository;
import com.codesystem.service.GoogleTokenVerifierService;
import com.codesystem.service.SessionService;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.dao.DataIntegrityViolationException;
import org.springframework.http.HttpHeaders;
import org.springframework.http.ResponseCookie;
import org.springframework.http.ResponseEntity;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.bind.annotation.*;

import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.Optional;
import java.util.UUID;
import java.util.regex.Pattern;

@RestController
@RequestMapping("/api/auth")
public class AuthController {

    private static final Pattern USERNAME_PATTERN = Pattern.compile("^[a-zA-Z0-9._-]{3,50}$");

    private final UserRepository userRepository;
    private final UserProfileRepository userProfileRepository;
    private final PasswordEncoder passwordEncoder;
    private final GoogleTokenVerifierService googleTokenVerifier;
    private final SessionService sessionService;

    public AuthController(
        UserRepository userRepository,
        UserProfileRepository userProfileRepository,
        PasswordEncoder passwordEncoder,
        GoogleTokenVerifierService googleTokenVerifier,
        SessionService sessionService
    ) {
        this.userRepository = userRepository;
        this.userProfileRepository = userProfileRepository;
        this.passwordEncoder = passwordEncoder;
        this.googleTokenVerifier = googleTokenVerifier;
        this.sessionService = sessionService;
    }

    public record RegisterRequest(String username, String email, String password, String name) {}
    public record LoginRequest(String username, String password) {}
    public record GoogleIdTokenRequest(String credential) {}

    private boolean isValidCsrfHeader(HttpServletRequest request) {
        return "XMLHttpRequest".equalsIgnoreCase(request.getHeader("X-Requested-With"));
    }

    @GetMapping("/me")
    public ResponseEntity<?> me(HttpServletRequest request) {
        Optional<Long> userIdOpt = sessionService.extractAuthenticatedUserId(request);
        if (userIdOpt.isEmpty()) {
            return ResponseEntity.status(401).body(Map.of("authenticated", false));
        }

        Optional<User> userOpt = userRepository.findById(userIdOpt.get());
        if (userOpt.isEmpty()) {
            return ResponseEntity.status(401).body(Map.of("authenticated", false));
        }

        User user = userOpt.get();
        UserProfile profile = getOrCreateProfile(user, user.getUsername(), null);
        return ResponseEntity.ok(Map.of(
            "authenticated", true,
            "user", toUserDto(user, profile)
        ));
    }

    @PostMapping("/logout")
    public ResponseEntity<?> logout(HttpServletRequest request) {
        if (!isValidCsrfHeader(request)) {
            return ResponseEntity.status(403).body(Map.of("error", "Missing CSRF protection header."));
        }
        ResponseCookie cleared = sessionService.buildClearSessionCookie();
        return ResponseEntity.ok()
            .header(HttpHeaders.SET_COOKIE, cleared.toString())
            .body(Map.of("message", "Signed out successfully"));
    }

    @GetMapping("/check-username")
    public ResponseEntity<?> checkUsername(@RequestParam String username) {
        String trimmed = username == null ? "" : username.trim();
        if (!USERNAME_PATTERN.matcher(trimmed).matches()) {
            return ResponseEntity.ok(Map.of(
                "available", false,
                "reason", "Username must be 3-50 characters and use only letters, numbers, '.', '_' or '-'."
            ));
        }
        boolean taken = userRepository.existsByUsernameIgnoreCase(trimmed);
        return ResponseEntity.ok(Map.of(
            "available", !taken,
            "reason", taken ? "Username \"" + trimmed + "\" is already taken." : ""
        ));
    }

    @PostMapping("/register")
    @Transactional
    public ResponseEntity<?> register(@RequestBody RegisterRequest request, HttpServletRequest httpRequest) {
        if (!isValidCsrfHeader(httpRequest)) {
            return ResponseEntity.status(403).body(Map.of("error", "Missing CSRF protection header."));
        }

        String username = request.username() == null ? "" : request.username().trim();
        String email = request.email() == null ? "" : request.email().trim().toLowerCase();
        String password = request.password() == null ? "" : request.password();
        String name = request.name() == null || request.name().isBlank() ? username : request.name().trim();

        if (!USERNAME_PATTERN.matcher(username).matches()) {
            return ResponseEntity.badRequest().body(Map.of(
                "error", "Username must be 3-50 characters (letters, numbers, '.', '_', '-')."
            ));
        }
        if (email.isBlank() || !email.contains("@")) {
            return ResponseEntity.badRequest().body(Map.of("error", "Please enter a valid email address."));
        }
        if (password.length() < 4) {
            return ResponseEntity.badRequest().body(Map.of("error", "Password must be at least 4 characters."));
        }
        if (userRepository.existsByUsernameIgnoreCase(username)) {
            return ResponseEntity.status(409).body(Map.of(
                "error", "Username \"" + username + "\" is already taken. Please choose a unique username."
            ));
        }
        if (userRepository.existsByEmailIgnoreCase(email)) {
            return ResponseEntity.status(409).body(Map.of(
                "error", "Email \"" + email + "\" is already registered."
            ));
        }

        try {
            User user = new User();
            user.setUsername(username);
            user.setEmail(email);
            user.setPasswordHash(passwordEncoder.encode(password));
            user.setAuthProvider("local");
            user = userRepository.save(user);

            UserProfile profile = createFreshProfile(
                user.getId(),
                name,
                "https://api.dicebear.com/7.x/bottts/svg?seed=" + urlEncode(username)
            );

            ResponseCookie cookie = sessionService.buildSessionCookie(user.getId(), user.getUsername());
            return ResponseEntity.ok()
                .header(HttpHeaders.SET_COOKIE, cookie.toString())
                .body(Map.of(
                    "message", "User created successfully",
                    "user", toUserDto(user, profile)
                ));
        } catch (DataIntegrityViolationException ex) {
            return ResponseEntity.status(409).body(Map.of("error", "Username or email is already taken."));
        }
    }

    @PostMapping("/login")
    public ResponseEntity<?> login(@RequestBody LoginRequest request, HttpServletRequest httpRequest) {
        if (!isValidCsrfHeader(httpRequest)) {
            return ResponseEntity.status(403).body(Map.of("error", "Missing CSRF protection header."));
        }

        String identifier = request.username() == null ? "" : request.username().trim();
        String password = request.password() == null ? "" : request.password();

        Optional<User> userOpt = userRepository.findByUsernameIgnoreCase(identifier);
        if (userOpt.isEmpty()) {
            userOpt = userRepository.findByEmailIgnoreCase(identifier);
        }

        if (userOpt.isEmpty() || !passwordEncoder.matches(password, userOpt.get().getPasswordHash())) {
            return ResponseEntity.status(401).body(Map.of("error", "Invalid username/email or password."));
        }

        User user = userOpt.get();
        UserProfile profile = getOrCreateProfile(user, user.getUsername(), null);
        ResponseCookie cookie = sessionService.buildSessionCookie(user.getId(), user.getUsername());

        return ResponseEntity.ok()
            .header(HttpHeaders.SET_COOKIE, cookie.toString())
            .body(Map.of(
                "message", "Login successful",
                "user", toUserDto(user, profile)
            ));
    }

    /**
     * Production Google Identity Services (GIS) ID Token verification endpoint.
     * 1. Verifies the raw Google ID token JWT cryptographically on the server (signature, aud, iss, exp).
     * 2. Looks up user by immutable Google `sub` ID first.
     * 3. If not found, safely links to an existing account with matching email ONLY if `email_verified == true`.
     * 4. Otherwise creates a new user with guaranteed-unique username.
     * 5. Issues an HttpOnly, SameSite=Lax, Secure session cookie.
     */
    @PostMapping("/google")
    @Transactional
    public ResponseEntity<?> googleAuth(@RequestBody GoogleIdTokenRequest request, HttpServletRequest httpRequest) {
        if (!isValidCsrfHeader(httpRequest)) {
            return ResponseEntity.status(403).body(Map.of("error", "Missing CSRF protection header."));
        }

        GoogleTokenVerifierService.VerifiedGoogleUser verified;
        try {
            verified = googleTokenVerifier.verifyIdToken(request.credential());
        } catch (IllegalStateException e) {
            return ResponseEntity.status(503).body(Map.of("error", e.getMessage()));
        } catch (IllegalArgumentException e) {
            return ResponseEntity.badRequest().body(Map.of("error", e.getMessage()));
        } catch (SecurityException e) {
            return ResponseEntity.status(401).body(Map.of("error", e.getMessage()));
        }

        // 1. Returning Google user: look up by immutable Google `sub` ID
        Optional<User> bySub = userRepository.findByGoogleSub(verified.sub());
        if (bySub.isPresent()) {
            User existing = bySub.get();
            UserProfile profile = syncGoogleProfile(existing, verified);
            ResponseCookie cookie = sessionService.buildSessionCookie(existing.getId(), existing.getUsername());
            return ResponseEntity.ok()
                .header(HttpHeaders.SET_COOKIE, cookie.toString())
                .body(Map.of(
                    "message", "Google login successful",
                    "linked", false,
                    "user", toUserDto(existing, profile)
                ));
        }

        // 2. Account linking: email already exists — ONLY link when Google confirms email_verified == true
        Optional<User> byEmail = userRepository.findByEmailIgnoreCase(verified.email());
        if (byEmail.isPresent()) {
            if (!verified.emailVerified()) {
                return ResponseEntity.status(403).body(Map.of(
                    "error", "Cannot link account because your Google email is not verified."
                ));
            }
            User existing = byEmail.get();
            existing.setGoogleSub(verified.sub());
            existing.setAuthProvider("google");
            existing = userRepository.save(existing);

            UserProfile profile = syncGoogleProfile(existing, verified);
            ResponseCookie cookie = sessionService.buildSessionCookie(existing.getId(), existing.getUsername());
            return ResponseEntity.ok()
                .header(HttpHeaders.SET_COOKIE, cookie.toString())
                .body(Map.of(
                    "message", "Google account linked to existing profile",
                    "linked", true,
                    "user", toUserDto(existing, profile)
                ));
        }

        // 3. New user: generate guaranteed-unique username and persist
        String uniqueUsername = generateUniqueUsername(verified.email());
        String displayName = !verified.name().isBlank() ? verified.name() : uniqueUsername;
        String avatarUrl = !verified.pictureUrl().isBlank()
            ? verified.pictureUrl()
            : "https://ui-avatars.com/api/?name=" + urlEncode(displayName) + "&background=4285F4&color=ffffff&bold=true";

        try {
            User user = new User();
            user.setUsername(uniqueUsername);
            user.setEmail(verified.email());
            user.setGoogleSub(verified.sub());
            user.setPasswordHash(passwordEncoder.encode("GOOGLE_OAUTH_" + UUID.randomUUID()));
            user.setAuthProvider("google");
            user = userRepository.save(user);

            UserProfile profile = createFreshProfile(user.getId(), displayName, avatarUrl);
            ResponseCookie cookie = sessionService.buildSessionCookie(user.getId(), user.getUsername());

            return ResponseEntity.ok()
                .header(HttpHeaders.SET_COOKIE, cookie.toString())
                .body(Map.of(
                    "message", "Google account created",
                    "linked", false,
                    "user", toUserDto(user, profile)
                ));
        } catch (DataIntegrityViolationException ex) {
            return ResponseEntity.status(409).body(Map.of("error", "Account conflict. Please try signing in again."));
        }
    }

    private UserProfile syncGoogleProfile(User user, GoogleTokenVerifierService.VerifiedGoogleUser verified) {
        UserProfile profile = getOrCreateProfile(user, verified.name(), verified.pictureUrl());
        if (!verified.name().isBlank()) {
            profile.setName(verified.name());
        }
        if (!verified.pictureUrl().isBlank()) {
            profile.setAvatarUrl(verified.pictureUrl());
        }
        return userProfileRepository.save(profile);
    }

    private UserProfile createFreshProfile(Long userId, String name, String avatarUrl) {
        UserProfile profile = new UserProfile();
        profile.setUserId(userId);
        profile.setName(name);
        profile.setAvatarUrl(avatarUrl);
        profile.setLevel(1);
        profile.setXp(0);
        profile.setStreakDays(1);
        profile.setProblemsSolved(0);
        profile.setTotalLearningMinutes(0);
        profile.setCompletionPercentage(0);
        return userProfileRepository.save(profile);
    }

    private String generateUniqueUsername(String email) {
        String prefix = email.split("@")[0].replaceAll("[^a-zA-Z0-9._-]", "");
        if (prefix.length() < 3) {
            prefix = (prefix + "user").substring(0, Math.max(4, prefix.length() + 4));
        }
        if (prefix.length() > 40) {
            prefix = prefix.substring(0, 40);
        }
        String candidate = prefix;
        int suffix = 1;
        while (userRepository.existsByUsernameIgnoreCase(candidate)) {
            candidate = prefix + suffix;
            suffix++;
        }
        return candidate;
    }

    private UserProfile getOrCreateProfile(User user, String fallbackName, String fallbackAvatar) {
        return userProfileRepository.findById(user.getId()).orElseGet(() ->
            createFreshProfile(
                user.getId(),
                fallbackName != null && !fallbackName.isBlank() ? fallbackName.trim() : user.getUsername(),
                fallbackAvatar != null && !fallbackAvatar.isBlank()
                    ? fallbackAvatar.trim()
                    : "https://api.dicebear.com/7.x/bottts/svg?seed=" + urlEncode(user.getUsername())
            )
        );
    }

    public static Map<String, Object> toUserDto(User user, UserProfile profile) {
        int level = Math.max(1, profile.getLevel());
        Map<String, Object> dto = new LinkedHashMap<>();
        dto.put("id", String.valueOf(user.getId()));
        dto.put("username", user.getUsername());
        dto.put("email", user.getEmail());
        dto.put("name", profile.getName() != null ? profile.getName() : user.getUsername());
        dto.put("avatarUrl", profile.getAvatarUrl() != null ? profile.getAvatarUrl() : "");
        dto.put("authProvider", user.getAuthProvider() != null ? user.getAuthProvider() : "local");
        dto.put("level", level);
        dto.put("xp", profile.getXp());
        dto.put("xpToNextLevel", level * 500);
        dto.put("streakDays", profile.getStreakDays());
        dto.put("problemsSolved", profile.getProblemsSolved());
        dto.put("totalLearningMinutes", profile.getTotalLearningMinutes());
        dto.put("completionPercentage", profile.getCompletionPercentage());
        dto.put("joinedAt", user.getCreatedAt() != null ? user.getCreatedAt().toLocalDate().toString() : "");
        return dto;
    }

    private static String urlEncode(String s) {
        return URLEncoder.encode(s, StandardCharsets.UTF_8);
    }
}
