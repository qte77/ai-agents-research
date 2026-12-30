### Changed

- `/loop` analysis: interval parsing now uses the docs' wording (a leading bare token or a trailing `every …` clause); per the bundled skill's instructions, `/loop 10 minutes …` runs self-paced. It adds the delay and reason printed after each self-paced iteration, the skill's `ScheduleWakeup` mechanics (marked as read from the skill), and the scheduler's jitter rules. The keep-alive analysis replaces its unverified `/loop` keep-alive line with a marked inference: a fixed interval under the Codespace idle timeout, not a self-paced loop.
