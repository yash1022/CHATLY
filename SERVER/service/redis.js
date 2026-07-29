import { createClient } from "redis"

export const redisClient = createClient({
    url: process.env.REDIS_URL || "redis://localhost:6379"
})


export const connectRedis = async()=>{
    try{
        await redisClient.connect()
        console.log("Redis connected")
    } catch (error) {
        console.error("Error connecting to Redis:", error)
    }
}