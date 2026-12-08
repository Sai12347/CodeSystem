package com.codesystem.service;

import io.jsonwebtoken.Claims;
import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.security.Keys;
import jakarta.servlet.http.Cookie;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.ResponseCookie;
import org.springframework.stereotype.Service;

import javax.crypto.SecretKey;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.Date;
import java.util.Optional;

/**
 * Issues and verifies signed application session JWTs stored in HttpOnly, SameSite=Lax, Secure cookies.
 */
@Service
public class SessionService {

    public static final String SESSION_COOKIE_NAME = "codesystem_session";

    private final SecretKey signingKey;
    private final long expirationMs;
    private final boolean secureCookie;

    public SessionService(
        @Value("${jwt.secret}") String jwtSecret,
        @Value("${jwt.expiration:86400000}") long expirationMs,
        @Value("${app.cookie.secure:false}") boolean secureCookie
    ) {
        byte[] keyBytes = jwtSecret.getBytes(StandardCharsets.UTF_8);
        this.signingKey = Keys.hmacShaKeyFor(keyBytes);
        this.expirationMs = expirationMs;
        this.secureCookie = secureCookie;
    }

    public String createSessionToken(Long userId, String username) {
        Date now = new Date();
        Date expiry = new Date(now.getTime() + expirationMs);
        return Jwts.builder()
            .subject(String.valueOf(userId))
            .claim("username", username)
            .issuedAt(now)
            .expiration(expiry)
            .signWith(signingKey)
            .compact();
    }

    public ResponseCookie buildSessionCookie(Long userId, String username) {
        String jwt = createSessionToken(userId, username);
        return ResponseCookie.from(SESSION_COOKIE_NAME, jwt)
            .httpOnly(true)
            .secure(secureCookie)
            .sameSite("Lax")
            .path("/")
            .maxAge(Duration.ofMillis(expirationMs))
            .build();
    }

    public ResponseCookie buildClearSessionCookie() {
        return ResponseCookie.from(SESSION_COOKIE_NAME, "")
            .httpOnly(true)
            .secure(secureCookie)
            .sameSite("Lax")
            .path("/")
            .maxAge(0)
            .build();
    }

    public Optional<Long> extractAuthenticatedUserId(HttpServletRequest request) {
        Cookie[] cookies = request.getCookies();
        if (cookies == null) return Optional.empty();
        for (Cookie cookie : cookies) {
            if (SESSION_COOKIE_NAME.equals(cookie.getName()) && cookie.getValue() != null && !cookie.getValue().isBlank()) {
                return verifySessionToken(cookie.getValue());
            }
        }
        return Optional.empty();
    }

    public Optional<Long> verifySessionToken(String token) {
        try {
            Claims claims = Jwts.parser()
                .verifyWith(signingKey)
                .build()
                .parseSignedClaims(token)
                .getPayload();
            return Optional.of(Long.parseLong(claims.getSubject()));
        } catch (Exception e) {
            return Optional.empty();
        }
    }
}
