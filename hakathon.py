def findMissingRanges(frames):
	if not frames:
		return {"gaps": [], "logestGap": None, "missingCount": 0}
    
	maxFrame = 0
	for frame in frames:
		if frame > maxFrame:
			maxFrame = frame


	gaps = []
	i = 1
	while i <= maxFrame:
		if i not in frames:
			start = i
			while i <= maxFrame and i not in frames:
				i += 1
			end = i - 1
			gaps.append([start, end])
		i += 1


	logestGap = None
	maxLength = 0
	for gap in gaps:
		length = gap[1] - gap[0] + 1
		if length > maxLength:
			maxLength = length
			logestGap = gap

	missingCount = maxFrame - len(frames)

	return {
		"gaps": gaps,
		"logestGap": logestGap,
		"missingCount": missingCount,
	}

print(findMissingRanges([1,2,3,5,6,10,11,16]))