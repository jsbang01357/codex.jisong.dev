function Str(el)
  el.text = el.text:gsub("%[웃는 이모지%]", "[smiling emoji]")
  return el
end
