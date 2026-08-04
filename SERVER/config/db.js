import mongoose from "mongoose";
import dotenv from "dotenv";
dotenv.config();
const remoteDbURI = process.env.MONGO_URI;
const localDbURI = "mongodb://127.0.0.1:27017/chatly";

export const connectDB = async () => {
  const dbURI = remoteDbURI || localDbURI;

  if (!dbURI) {
    console.error("Database connection error: URI not provided");
    process.exit(1);
  }

  try {
    await mongoose.connect(dbURI);
    console.log("Database connected successfully");
  } catch (error) {
    const shouldFallbackToLocal = remoteDbURI && dbURI !== localDbURI;

    if (shouldFallbackToLocal) {
      console.log(error);
      console.warn("Remote MongoDB connection failed, retrying local MongoDB...", error?.code || error?.message || error);

      try {
        await mongoose.connect(localDbURI);
        console.log("Database connected successfully (local fallback)");
        return;
      } catch (localError) {
        console.error("Local MongoDB fallback connection failed:", localError);
      }
    }

    console.error("Database connection error:", error);
    process.exit(1);
  }
};


