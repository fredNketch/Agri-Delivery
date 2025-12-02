.PHONY: build deploy test clean

build:
	sam build

deploy:
	sam deploy

deploy-guided:
	sam deploy --guided

test-local:
	sam local start-api

clean:
	sam build --use-container
	rm -rf .aws-sam

invoke-login:
	sam local invoke AuthLoginFunction -e events/login-event.json

invoke-register:
	sam local invoke AuthRegisterFunction -e events/register-event.json

