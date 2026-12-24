SETUP (Windows)

1. Python 3.12 install cheyandi ("Add to PATH" tick cheyandi).
2. PowerShell lo:
     winget install Gyan.FFmpeg
     winget install DenoLand.Deno
   Tarvata PowerShell close chesi malli open cheyandi.
3. https://discord.com/developers/applications
   - New Application > Bot > Reset Token > copy
   - Bot page lo "Message Content Intent" ON cheyandi
   - OAuth2 > URL Generator: scope "bot"; permissions:
     View Channels, Send Messages, Connect, Speak
   - Aa URL open chesi mee server ki add cheyandi
4. Ee folder lo PowerShell:
     pip install -r requirements.txt
     python main.py
   Token adigithe paste chesi Enter.

COMMANDS
!play <paata peru or link>  (short: !p)
!pause  !resume  !skip  !queue  !loop  !volume 70  !stop  !help

SOUND RAAKAPOTHE
- pip show davey  -> version 0.1.x undali
- ffmpeg -version , deno --version -> rendu work avvali
- YouTube error vasthe: pip install -U "yt-dlp[default]"
- Discord lo bot meeda right click chesi volume chudandi
