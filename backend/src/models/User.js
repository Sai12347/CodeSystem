import mongoose from 'mongoose';

const userSchema = new mongoose.Schema(
  {
    username: {
      type: String,
      required: [true, 'Username is required'],
      unique: true,
      trim: true,
      minlength: 3,
      maxlength: 50,
      match: [/^[a-zA-Z0-9._-]{3,50}$/, 'Invalid username format'],
    },
    usernameLower: {
      type: String,
      required: true,
      unique: true,
      lowercase: true,
      trim: true,
    },
    email: {
      type: String,
      required: [true, 'Email is required'],
      unique: true,
      lowercase: true,
      trim: true,
    },
    passwordHash: {
      type: String,
      default: '',
    },
    googleId: {
      type: String,
      sparse: true,
      unique: true,
    },
    authProvider: {
      type: String,
      enum: ['local', 'google'],
      default: 'local',
    },
    name: {
      type: String,
      required: true,
      trim: true,
    },
    avatarUrl: {
      type: String,
      default: '',
    },
    level: { type: Number, default: 1, min: 1 },
    xp: { type: Number, default: 0, min: 0 },
    xpToNextLevel: { type: Number, default: 500, min: 100 },
    streakDays: { type: Number, default: 1, min: 0 },
    problemsSolved: { type: Number, default: 0, min: 0 },
    totalLearningMinutes: { type: Number, default: 0, min: 0 },
    completionPercentage: { type: Number, default: 0, min: 0, max: 100 },
    solvedProblemIds: { type: [String], default: [] },
    bookmarkedProblemIds: { type: [String], default: [] },
    codeDrafts: {
      type: Map,
      of: String,
      default: {},
    },
  },
  { timestamps: true }
);

userSchema.methods.toClientDTO = function toClientDTO() {
  return {
    id: String(this._id),
    username: this.username,
    email: this.email,
    name: this.name,
    avatarUrl: this.avatarUrl || '',
    authProvider: this.authProvider || 'local',
    level: this.level,
    xp: this.xp,
    xpToNextLevel: this.xpToNextLevel,
    streakDays: this.streakDays,
    problemsSolved: this.problemsSolved,
    totalLearningMinutes: this.totalLearningMinutes,
    completionPercentage: this.completionPercentage,
    joinedAt: this.createdAt
      ? this.createdAt.toISOString().split('T')[0]
      : new Date().toISOString().split('T')[0],
  };
};

export const User = mongoose.model('User', userSchema);
