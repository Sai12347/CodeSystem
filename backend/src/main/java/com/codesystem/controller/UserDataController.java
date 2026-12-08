package com.codesystem.controller;

import com.codesystem.model.Submission;
import com.codesystem.model.User;
import com.codesystem.model.UserCodeDraft;
import com.codesystem.model.UserProfile;
import com.codesystem.model.UserSolvedProblem;
import com.codesystem.repository.SubmissionRepository;
import com.codesystem.repository.UserCodeDraftRepository;
import com.codesystem.repository.UserProfileRepository;
import com.codesystem.repository.UserRepository;
import com.codesystem.repository.UserSolvedProblemRepository;
import org.springframework.http.ResponseEntity;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.bind.annotation.*;

import java.time.LocalDateTime;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;

@RestController
@RequestMapping("/api/users")
public class UserDataController {

    private final UserRepository userRepository;
    private final UserProfileRepository userProfileRepository;
    private final SubmissionRepository submissionRepository;
    private final UserSolvedProblemRepository solvedProblemRepository;
    private final UserCodeDraftRepository codeDraftRepository;

    public UserDataController(
        UserRepository userRepository,
        UserProfileRepository userProfileRepository,
        SubmissionRepository submissionRepository,
        UserSolvedProblemRepository solvedProblemRepository,
        UserCodeDraftRepository codeDraftRepository
    ) {
        this.userRepository = userRepository;
        this.userProfileRepository = userProfileRepository;
        this.submissionRepository = submissionRepository;
        this.solvedProblemRepository = solvedProblemRepository;
        this.codeDraftRepository = codeDraftRepository;
    }

    public record ProfileUpdateRequest(
        Integer level,
        Integer xp,
        Integer streakDays,
        Integer problemsSolved,
        Integer totalLearningMinutes,
        Integer completionPercentage
    ) {}

    public record SubmissionRequest(
        String problemId,
        String problemTitle,
        String language,
        String code,
        String status,
        Integer executionTimeMs,
        Double memoryMb
    ) {}

    public record SolvedProblemRequest(String problemId, Integer xpEarned) {}

    public record CodeDraftRequest(String problemId, String language, String code) {}

    @GetMapping("/{userId}")
    public ResponseEntity<?> getUserData(@PathVariable Long userId) {
        Optional<User> userOpt = userRepository.findById(userId);
        if (userOpt.isEmpty()) {
            return ResponseEntity.notFound().build();
        }
        User user = userOpt.get();
        UserProfile profile = userProfileRepository.findById(userId).orElseGet(() -> {
            UserProfile p = new UserProfile();
            p.setUserId(userId);
            p.setName(user.getUsername());
            return userProfileRepository.save(p);
        });

        List<String> solvedProblemIds = solvedProblemRepository.findByUserId(userId)
            .stream()
            .map(UserSolvedProblem::getProblemId)
            .toList();

        List<Map<String, Object>> submissions = submissionRepository.findByUserIdOrderBySubmittedAtDesc(userId)
            .stream()
            .map(this::toSubmissionDto)
            .toList();

        Map<String, String> drafts = new LinkedHashMap<>();
        for (UserCodeDraft d : codeDraftRepository.findByUserId(userId)) {
            drafts.put(d.getProblemId() + "::" + d.getLanguage(), d.getCode());
        }

        return ResponseEntity.ok(Map.of(
            "user", AuthController.toUserDto(user, profile),
            "solvedProblemIds", solvedProblemIds,
            "submissions", submissions,
            "drafts", drafts
        ));
    }

    @PutMapping("/{userId}/profile")
    @Transactional
    public ResponseEntity<?> updateProfile(@PathVariable Long userId, @RequestBody ProfileUpdateRequest request) {
        Optional<User> userOpt = userRepository.findById(userId);
        if (userOpt.isEmpty()) {
            return ResponseEntity.notFound().build();
        }
        User user = userOpt.get();
        UserProfile profile = userProfileRepository.findById(userId).orElseGet(() -> {
            UserProfile p = new UserProfile();
            p.setUserId(userId);
            p.setName(user.getUsername());
            return p;
        });

        if (request.xp() != null) {
            profile.setXp(request.xp());
            profile.setLevel((request.xp() / 500) + 1);
        } else if (request.level() != null) {
            profile.setLevel(request.level());
        }
        if (request.streakDays() != null) profile.setStreakDays(request.streakDays());
        if (request.problemsSolved() != null) profile.setProblemsSolved(request.problemsSolved());
        if (request.totalLearningMinutes() != null) profile.setTotalLearningMinutes(request.totalLearningMinutes());
        if (request.completionPercentage() != null) profile.setCompletionPercentage(request.completionPercentage());

        profile = userProfileRepository.save(profile);
        return ResponseEntity.ok(Map.of("user", AuthController.toUserDto(user, profile)));
    }

    @PostMapping("/{userId}/submissions")
    @Transactional
    public ResponseEntity<?> saveSubmission(@PathVariable Long userId, @RequestBody SubmissionRequest request) {
        if (!userRepository.existsById(userId)) {
            return ResponseEntity.notFound().build();
        }

        Submission submission = new Submission();
        submission.setUserId(userId);
        submission.setProblemId(request.problemId());
        submission.setProblemTitle(request.problemTitle());
        submission.setLanguage(request.language());
        submission.setCodeSubmitted(request.code() != null ? request.code() : "");
        submission.setStatus(request.status());
        submission.setExecutionTimeMs(request.executionTimeMs());
        submission.setMemoryMb(request.memoryMb());
        submission.setSubmittedAt(LocalDateTime.now());
        submission = submissionRepository.save(submission);

        return ResponseEntity.ok(Map.of("submission", toSubmissionDto(submission)));
    }

    @PostMapping("/{userId}/solved")
    @Transactional
    public ResponseEntity<?> recordSolved(@PathVariable Long userId, @RequestBody SolvedProblemRequest request) {
        Optional<User> userOpt = userRepository.findById(userId);
        if (userOpt.isEmpty()) {
            return ResponseEntity.notFound().build();
        }
        User user = userOpt.get();
        UserProfile profile = userProfileRepository.findById(userId).orElseGet(() -> {
            UserProfile p = new UserProfile();
            p.setUserId(userId);
            p.setName(user.getUsername());
            return p;
        });

        int xpReward = request.xpEarned() != null ? request.xpEarned() : 50;
        boolean newlySolved = false;
        if (request.problemId() != null && !solvedProblemRepository.existsByUserIdAndProblemId(userId, request.problemId())) {
            UserSolvedProblem solved = new UserSolvedProblem();
            solved.setUserId(userId);
            solved.setProblemId(request.problemId());
            solved.setXpEarned(xpReward);
            solved.setSolvedAt(LocalDateTime.now());
            solvedProblemRepository.save(solved);

            profile.setProblemsSolved(profile.getProblemsSolved() + 1);
            profile.setXp(profile.getXp() + xpReward);
            profile.setLevel((profile.getXp() / 500) + 1);
            profile.setTotalLearningMinutes(profile.getTotalLearningMinutes() + 15);
            profile = userProfileRepository.save(profile);
            newlySolved = true;
        }

        List<String> solvedProblemIds = solvedProblemRepository.findByUserId(userId)
            .stream()
            .map(UserSolvedProblem::getProblemId)
            .toList();

        return ResponseEntity.ok(Map.of(
            "newlySolved", newlySolved,
            "user", AuthController.toUserDto(user, profile),
            "solvedProblemIds", solvedProblemIds
        ));
    }

    @PutMapping("/{userId}/drafts")
    @Transactional
    public ResponseEntity<?> saveDraft(@PathVariable Long userId, @RequestBody CodeDraftRequest request) {
        if (!userRepository.existsById(userId)) {
            return ResponseEntity.notFound().build();
        }
        UserCodeDraft draft = codeDraftRepository
            .findByUserIdAndProblemIdAndLanguage(userId, request.problemId(), request.language())
            .orElseGet(UserCodeDraft::new);

        draft.setUserId(userId);
        draft.setProblemId(request.problemId());
        draft.setLanguage(request.language());
        draft.setCode(request.code() != null ? request.code() : "");
        draft.setUpdatedAt(LocalDateTime.now());
        codeDraftRepository.save(draft);

        return ResponseEntity.ok(Map.of("saved", true));
    }

    @DeleteMapping("/{userId}/drafts")
    @Transactional
    public ResponseEntity<?> deleteDraft(
        @PathVariable Long userId,
        @RequestParam String problemId,
        @RequestParam String language
    ) {
        if (!userRepository.existsById(userId)) {
            return ResponseEntity.notFound().build();
        }
        codeDraftRepository.deleteByUserIdAndProblemIdAndLanguage(userId, problemId, language);
        return ResponseEntity.ok(Map.of("deleted", true));
    }

    private Map<String, Object> toSubmissionDto(Submission s) {
        Map<String, Object> dto = new LinkedHashMap<>();
        dto.put("id", String.valueOf(s.getId()));
        dto.put("userId", String.valueOf(s.getUserId()));
        dto.put("problemId", s.getProblemId());
        dto.put("problemTitle", s.getProblemTitle() != null ? s.getProblemTitle() : "");
        dto.put("language", s.getLanguage());
        dto.put("code", s.getCodeSubmitted());
        dto.put("status", s.getStatus());
        dto.put("executionTimeMs", s.getExecutionTimeMs() != null ? s.getExecutionTimeMs() : 0);
        dto.put("memoryMb", s.getMemoryMb());
        dto.put("submittedAt", s.getSubmittedAt() != null ? s.getSubmittedAt().toString() : "");
        return dto;
    }
}
