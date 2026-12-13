import mongoose from 'mongoose';

export async function connectDatabase(mongoUri, options = {}) {
  const uri = (mongoUri ?? process.env.MONGODB_URI ?? '').trim();
  const nodeEnv = (options.nodeEnv ?? process.env.NODE_ENV ?? 'development').trim().toLowerCase();
  const isProduction = nodeEnv === 'production';

  mongoose.set('strictQuery', true);
  mongoose.set('bufferCommands', false);

  if (!uri) {
    if (isProduction) {
      throw new Error(
        'MONGODB_URI is required when NODE_ENV=production. Refusing to start with in-memory fallback.'
      );
    }
    console.warn('[CodeSystem] MONGODB_URI not set — running with in-memory fallback store.');
    return null;
  }

  try {
    await mongoose.connect(uri, {
      serverSelectionTimeoutMS: options.serverSelectionTimeoutMS ?? 5000,
    });
    console.log(`MongoDB connected: ${mongoose.connection.host}/${mongoose.connection.name}`);
    return mongoose.connection;
  } catch (err) {
    if (isProduction) {
      throw new Error(
        `Unable to connect to MongoDB in production (${err instanceof Error ? err.message : String(err)}). Refusing to fall back to in-memory store.`
      );
    }
    console.warn(
      `[CodeSystem] MongoDB not connected (${err instanceof Error ? err.message : String(err)}) — running with in-memory fallback store.`
    );
    return null;
  }
}
