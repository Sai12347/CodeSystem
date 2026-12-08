package com.codesystem.repository;

import com.codesystem.model.UserCodeDraft;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface UserCodeDraftRepository extends JpaRepository<UserCodeDraft, Long> {
    List<UserCodeDraft> findByUserId(Long userId);
    Optional<UserCodeDraft> findByUserIdAndProblemIdAndLanguage(Long userId, String problemId, String language);
    void deleteByUserIdAndProblemIdAndLanguage(Long userId, String problemId, String language);
}
