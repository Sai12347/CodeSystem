import { describe, it, expect } from 'vitest';
import {
  PROGRAMMING_LANGUAGES,
  isProgrammingLanguage,
  getStarterCodeForLanguage,
} from '../utils/languageSupport';

describe('languageSupport', () => {
  it('exposes all 13 mainstream & booming languages and validates language IDs', () => {
    const ids = PROGRAMMING_LANGUAGES.map((l) => l.id);
    expect(ids).toEqual([
      'java',
      'python',
      'cpp',
      'c',
      'javascript',
      'typescript',
      'go',
      'rust',
      'csharp',
      'kotlin',
      'swift',
      'ruby',
      'php',
    ]);
    for (const id of ids) {
      expect(isProgrammingLanguage(id)).toBe(true);
    }
    expect(isProgrammingLanguage('cobol')).toBe(false);
    expect(isProgrammingLanguage('')).toBe(false);
    expect(isProgrammingLanguage(null)).toBe(false);
  });

  it('generates idiomatic starter code for function problems across all 13 languages', () => {
    const starterCode = {
      java: `class Solution {\n    public int[] twoSum(int[] nums, int target) {\n        return new int[]{};\n    }\n}`,
      python: `class Solution:\n    def twoSum(self, nums: List[int], target: int) -> List[int]:\n        pass`,
    };

    expect(getStarterCodeForLanguage(starterCode, 'java')).toContain('public int[] twoSum');
    expect(getStarterCodeForLanguage(starterCode, 'python')).toContain('def twoSum');
    expect(getStarterCodeForLanguage(starterCode, 'cpp')).toContain('vector<int> twoSum(vector<int>& nums, int target)');
    expect(getStarterCodeForLanguage(starterCode, 'c')).toContain('int* twoSum(int* nums, int numsSize, int target, int* returnSize)');
    expect(getStarterCodeForLanguage(starterCode, 'javascript')).toContain('twoSum(nums, target)');
    expect(getStarterCodeForLanguage(starterCode, 'typescript')).toContain('twoSum(nums: number[], target: number): number[]');
    expect(getStarterCodeForLanguage(starterCode, 'go')).toContain('func twoSum(nums []int, target int) []int');
    expect(getStarterCodeForLanguage(starterCode, 'rust')).toContain('pub fn two_sum(nums: Vec<i32>, target: i32) -> Vec<i32>');
    expect(getStarterCodeForLanguage(starterCode, 'csharp')).toContain('public int[] TwoSum(int[] nums, int target)');
    expect(getStarterCodeForLanguage(starterCode, 'kotlin')).toContain('fun twoSum(nums: IntArray, target: Int): IntArray');
    expect(getStarterCodeForLanguage(starterCode, 'swift')).toContain('func twoSum(_ nums: [Int], _ target: Int) -> [Int]');
    expect(getStarterCodeForLanguage(starterCode, 'ruby')).toContain('def two_sum(nums, target)');
    expect(getStarterCodeForLanguage(starterCode, 'php')).toContain('function twoSum($nums, $target)');
  });

  it('generates starter code for class-design problems', () => {
    const starterCode = {
      java: `class MinStack {\n    public MinStack() {\n    }\n    public void push(int val) {\n    }\n    public int top() {\n        return 0;\n    }\n}`,
      python: `class MinStack:\n    def __init__(self):\n        pass`,
    };

    expect(getStarterCodeForLanguage(starterCode, 'cpp')).toContain('class MinStack');
    expect(getStarterCodeForLanguage(starterCode, 'javascript')).toContain('class MinStack');
    expect(getStarterCodeForLanguage(starterCode, 'typescript')).toContain('push(val: number): void');
  });
});
