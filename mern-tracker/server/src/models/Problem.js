const mongoose = require('mongoose');

const problemSchema = new mongoose.Schema(
  {
    title: {
      type: String,
      required: [true, 'Title is required'],
      trim: true,
      minlength: [3, 'Title must be at least 3 characters'],
      maxlength: [120, 'Title cannot exceed 120 characters'],
    },
    url: {
      type: String,
      trim: true,
      default: '',
      validate: {
        validator(value) {
          if (!value) return true;
          try {
            const parsed = new URL(value);
            return parsed.protocol === 'http:' || parsed.protocol === 'https:';
          } catch {
            return false;
          }
        },
        message: 'URL must be a valid HTTP or HTTPS URL',
      },
    },
    difficulty: {
      type: String,
      required: [true, 'Difficulty is required'],
      enum: {
        values: ['Easy', 'Medium', 'Hard'],
        message: 'Difficulty must be Easy, Medium, or Hard',
      },
    },
    tags: {
      type: [String],
      default: [],
      set(tags) {
        return Array.isArray(tags)
          ? tags.map((tag) => String(tag).trim()).filter(Boolean)
          : tags;
      },
    },
    status: {
      type: String,
      enum: {
        values: ['Todo', 'Solved', 'Revisit'],
        message: 'Status must be Todo, Solved, or Revisit',
      },
      default: 'Todo',
    },
    notes: {
      type: String,
      trim: true,
      default: '',
      maxlength: [1000, 'Notes cannot exceed 1000 characters'],
    },
  },
  { timestamps: true }
);

module.exports = mongoose.model('Problem', problemSchema);