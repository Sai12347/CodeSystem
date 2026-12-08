package com.codesystem.repository;

import com.codesystem.model.UserSolvedProblem;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface UserSolvedProblemRepository extends JpaRepository<UserSolvedProblem, Long> {
    List<UserSolvedProblem> findByUserId(Long userId);
    boolean existsByUserIdAndProblemId(Long userId, String problemId);
}
