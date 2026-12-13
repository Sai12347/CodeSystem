import { describe, it, expect } from 'vitest';
import { TOP_MNCS, loadQuestionsForCompany } from '../data/companyCatalog';

describe('companyCatalog', () => {
  it('gives every company strictly more than 200 and fewer than 500 unique questions', async () => {
    for (const company of TOP_MNCS) {
      const questions = await loadQuestionsForCompany(company.name);
      expect(questions.length, `${company.name} should have > 200 questions`).toBeGreaterThan(200);
      expect(questions.length, `${company.name} should have < 500 questions`).toBeLessThan(500);

      const slugs = new Set(questions.map((q) => q.slug));
      expect(slugs.size, `${company.name} should have unique slugs`).toBe(questions.length);

      const ids = new Set(questions.map((q) => q.id));
      expect(ids.size, `${company.name} should have unique IDs`).toBe(questions.length);

      const difficulties = new Set(questions.map((q) => q.difficulty));
      expect(difficulties.has('Easy'), `${company.name} should include Easy questions`).toBe(true);
      expect(difficulties.has('Medium'), `${company.name} should include Medium questions`).toBe(true);
      expect(difficulties.has('Hard'), `${company.name} should include Hard questions`).toBe(true);

      expect(questions[0].number).toBe(1);
      expect(questions[questions.length - 1].number).toBe(questions.length);
    }
  });
});
