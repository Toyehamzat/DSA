def count_marketers(job_titles):
    count = 0
    for job in job_titles:
        if job.strip().casefold() == "marketer":
            count += 1
    return count
