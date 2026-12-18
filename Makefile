all: test

test:
	@python3 -m unittest discover -p 'test_*.py'
	@echo 'Tests passed'

.PHONY: all test