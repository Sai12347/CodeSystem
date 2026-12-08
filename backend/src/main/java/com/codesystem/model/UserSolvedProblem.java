package com.codesystem.model;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(
    name = "user_solved_problems",
    uniqueConstraints = @UniqueConstraint(name = "uq_user_solved_problem", columnNames = {"user_id", "problem_id"})
)
public class UserSolvedProblem {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "user_id", nullable = false)
    private Long userId;

    @Column(name = "problem_id", nullable = false, length = 64)
    private String problemId;

    @Column(name = "xp_earned", nullable = false)
    private int xpEarned = 0;

    @Column(name = "solved_at", nullable = false)
    private LocalDateTime solvedAt = LocalDateTime.now();

    public UserSolvedProblem() {}

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public Long getUserId() { return userId; }
    public void setUserId(Long userId) { this.userId = userId; }
    public String getProblemId() { return problemId; }
    public void setProblemId(String problemId) { this.problemId = problemId; }
    public int getXpEarned() { return xpEarned; }
    public void setXpEarned(int xpEarned) { this.xpEarned = xpEarned; }
    public LocalDateTime getSolvedAt() { return solvedAt; }
    public void setSolvedAt(LocalDateTime solvedAt) { this.solvedAt = solvedAt; }
}
