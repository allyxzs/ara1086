.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1086 demo
grafico:
	./bin/ara1086 grafico assets/grafico.svg
serve:
	./bin/ara1086 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1086 grafico /tmp/ara1086-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1086-grafico-check.svg
	./bin/ara1086 demo > /dev/null
	./bin/ara1086 guide exemplo/via.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
