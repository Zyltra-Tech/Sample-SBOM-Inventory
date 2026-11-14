# lib/app.rb
require 'jwt'
require 'pg'

payload = { data: 'test', exp: Time.now.to_i + 3600 }
token = JWT.encode(payload, 'secret', 'HS256')
puts "JWT token generated: #{token}"
