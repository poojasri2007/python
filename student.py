def total_marks(m1, m2, m3):
  return m1 + m2 + m3


def average(total):
  return total / 3


def grade(avg):
  if avg >= 90:
    return "A"
  elif avg >= 75:
    return "B"
  elif avg >= 60:
    return "C"
  elif avg >= 50:
    return "D"
  else:
    return "Fail"
