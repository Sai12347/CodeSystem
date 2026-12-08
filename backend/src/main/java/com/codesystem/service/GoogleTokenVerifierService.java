package com.codesystem.service;

import com.google.api.client.googleapis.auth.oauth2.GoogleIdToken;
import com.google.api.client.googleapis.auth.oauth2.GoogleIdTokenVerifier;
import com.google.api.client.http.javanet.NetHttpTransport;
import com.google.api.client.json.gson.GsonFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.util.Collections;
import java.util.List;

/**
 * Cryptographically verifies Google Identity Services (GIS) ID tokens on the server.
 * Checks RS256 signature against Google's rotating JWKS public keys,
 * audience (aud == GOOGLE_CLIENT_ID), issuer (accounts.google.com),
 * and expiry (with 60s clock-skew allowance).
 */
@Service
public class GoogleTokenVerifierService {

    private static final List<String> VALID_ISSUERS = List.of(
        "https://accounts.google.com",
        "accounts.google.com"
    );

    private final String googleClientId;
    private final GoogleIdTokenVerifier verifier;

    public record VerifiedGoogleUser(
        String sub,
        String email,
        boolean emailVerified,
        String name,
        String pictureUrl
    ) {}

    public GoogleTokenVerifierService(@Value("${google.oauth.client-id:}") String googleClientId) {
        this.googleClientId = googleClientId == null ? "" : googleClientId.trim();
        this.verifier = this.googleClientId.isEmpty()
            ? null
            : new GoogleIdTokenVerifier.Builder(new NetHttpTransport(), GsonFactory.getDefaultInstance())
                .setAudience(Collections.singletonList(this.googleClientId))
                .setIssuers(VALID_ISSUERS)
                .setAcceptableTimeSkewSeconds(60L)
                .build();
    }

    public boolean isConfigured() {
        return verifier != null;
    }

    public VerifiedGoogleUser verifyIdToken(String idTokenString) {
        if (verifier == null) {
            throw new IllegalStateException("GOOGLE_CLIENT_ID is not configured on the server.");
        }
        if (idTokenString == null || idTokenString.isBlank()) {
            throw new IllegalArgumentException("Missing Google ID token credential.");
        }

        try {
            GoogleIdToken idToken = verifier.verify(idTokenString.trim());
            if (idToken == null) {
                throw new SecurityException("Invalid, expired, or mismatched Google ID token.");
            }

            GoogleIdToken.Payload payload = idToken.getPayload();
            String sub = payload.getSubject();
            String email = payload.getEmail();
            boolean emailVerified = Boolean.TRUE.equals(payload.getEmailVerified());
            String name = (String) payload.get("name");
            String picture = (String) payload.get("picture");

            if (sub == null || sub.isBlank() || email == null || email.isBlank()) {
                throw new SecurityException("Google ID token is missing required claims (sub/email).");
            }

            return new VerifiedGoogleUser(
                sub,
                email.trim().toLowerCase(),
                emailVerified,
                name != null ? name.trim() : "",
                picture != null ? picture.trim() : ""
            );
        } catch (SecurityException | IllegalArgumentException | IllegalStateException e) {
            throw e;
        } catch (Exception e) {
            throw new SecurityException("Failed to verify Google ID token: " + e.getMessage(), e);
        }
    }
}
