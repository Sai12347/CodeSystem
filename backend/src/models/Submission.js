import mongoose from 'mongoose';

const submissionSchema = new mongoose.Schema(
  {
    userId: {
      type: mongoose.Schema.Types.ObjectId,
      ref: 'User',
      required: true,
      index: true,
    },
    problemId: {
      type: String,
      required: true,
      trim: true,
    },
    problemTitle: {
      type: String,
      default: '',
      trim: true,
    },
    language: {
      type: String,
      enum: [
        'java', 'python', 'cpp', 'c', 'javascript', 'typescript', 'go',
        'rust', 'csharp', 'kotlin', 'swift', 'ruby', 'php',
      ],
      required: true,
    },
    code: {
      type: String,
      required: true,
    },
    status: {
      type: String,
      enum: [
        'ACCEPTED',
        'WRONG_ANSWER',
        'TIME_LIMIT_EXCEEDED',
        'RUNTIME_ERROR',
        'COMPILATION_ERROR',
      ],
      required: true,
    },
    executionTimeMs: {
      type: Number,
      default: 0,
    },
    memoryMb: {
      type: Number,
      default: null,
    },
  },
  { timestamps: true }
);

submissionSchema.methods.toClientDTO = function toClientDTO() {
  return {
    id: String(this._id),
    userId: String(this.userId),
    problemId: this.problemId,
    problemTitle: this.problemTitle,
    language: this.language,
    code: this.code,
    status: this.status,
    executionTimeMs: this.executionTimeMs,
    memoryMb: this.memoryMb,
    submittedAt: this.createdAt ? this.createdAt.toISOString() : new Date().toISOString(),
  };
};

export const Submission = mongoose.model('Submission', submissionSchema);
