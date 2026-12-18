all:
	make run

run:
	make test

unittests:
	python -m unittest discover -s tests/

clean:
	rm -rf .pytest_cache

coverage:
	python -m coverage run --source=main,finance,simulation,tax,reporting -m unittest discover -s tests/
	python -m coverage report
