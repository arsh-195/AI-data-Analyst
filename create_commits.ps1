$startDate = [DateTime]::Parse("2026-01-15")
$endDate = [DateTime]::Parse("2026-03-30")
$currentDate = $startDate

# Create initial commit_log.txt
"Project started" | Out-File -FilePath commit_log.txt

# Add all files
git add .

# First commit
$dateStr = $currentDate.ToString("ddd MMM dd HH:mm:ss yyyy +0000")
git commit --date="$dateStr" -m "Initial commit on $($currentDate.ToString('yyyy-MM-dd'))"

# Now loop for subsequent commits
$currentDate = $currentDate.AddDays((Get-Random -Minimum 3 -Maximum 6))

while ($currentDate -le $endDate) {
    # Update commit_log.txt
    "Update on $($currentDate.ToString('yyyy-MM-dd'))" | Out-File -FilePath commit_log.txt -Append

    # Add all
    git add .

    # Commit with date
    $dateStr = $currentDate.ToString("ddd MMM dd HH:mm:ss yyyy +0000")
    git commit --date="$dateStr" -m "Commit on $($currentDate.ToString('yyyy-MM-dd'))"

    # Add random 3-5 days
    $days = Get-Random -Minimum 3 -Maximum 6
    $currentDate = $currentDate.AddDays($days)
}