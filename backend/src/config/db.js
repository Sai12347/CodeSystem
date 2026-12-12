import mongoose from 'mongoose';

export async function connectDatabase(mongoUri) {
  const uri = (mongoUri || process.env.MONGODB_URI || '').trim();
  mongoose.set('strictQuery', true);
  mongoose.set('bufferCommands', false);

  if (!uri) {
    console.warn('[CodeSystem] MONGODB_URI not set — running with in-memory fallback store.');
    return null;
  }

  try {
    await mongoose.connect(uri, { serverSelectionTimeoutMS: 5000 });
    console.log(`MongoDB connected: ${mongoose.connection.host}/${mongoose.connection.name}`);
    return mongoose.connection;
  } catch (err) {
    console.warn(`[CodeSystem] MongoDB not connected (${err.message}) — running with in-memory fallback store.`);
    return null;
  }
}
