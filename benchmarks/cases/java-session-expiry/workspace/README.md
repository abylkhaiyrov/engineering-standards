# sessions

Signed session tokens for the web app. A token names a user and stops working 30 minutes after it was issued. The signing key comes from the deployment configuration.

Compile: `javac -d out *.java`, then `java -ea -cp out SessionTest`
