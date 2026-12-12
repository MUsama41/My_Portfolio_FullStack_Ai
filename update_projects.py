# Put this file next to index.html and run: python3 update_projects.py
import re
import shutil

html = open("index.html", encoding="utf-8").read()
marker = '<div class="projects-grid">'

block = """
                <!-- Circle2Learn -->
                <article class="project-card scale-in" data-tilt>
                    <div class="project-visual visual-contained">
                        <img src="https://lh3.googleusercontent.com/d/1YdtwXL1-7J1OhW-pwNW1MQxESNw9x9mu"
                            alt="Circle2Learn project">
                    </div>
                    <div class="project-content">
                        <div class="project-meta">
                            <span class="project-tag">Multi-Agent AI</span>
                            <div class="project-links">
                                <a href="https://www.circle2learn.com/" target="_blank" title="Visit Website"><i
                                        class="fas fa-external-link-alt"></i></a>
                            </div>
                        </div>
                        <h3>Circle2Learn: Multi-Agent Education Platform</h3>
                        <div class="project-description">
                            <p class="line-clamp">Designed the complete system architecture and built a multi-agent AI application powering 6 chatbots with LangGraph, while also handling the cloud infrastructure.</p>
                            <button class="read-more-btn" onclick="toggleReadMore(this)">Read More</button>
                        </div>
                    </div>
                </article>

                <!-- StubHub -->
                <article class="project-card scale-in" data-tilt>
                    <div class="project-visual visual-contained">
                        <img src="https://lh3.googleusercontent.com/d/1PgQLPnwAbNLP1I6mmqnSI7S7qQx_QqdJ"
                            alt="StubHub project">
                    </div>
                    <div class="project-content">
                        <div class="project-meta">
                            <span class="project-tag">Data Engineering</span>
                            <div class="project-links">
                                <a href="https://www.stubhub.com/" target="_blank" title="Visit Website"><i
                                        class="fas fa-external-link-alt"></i></a>
                            </div>
                        </div>
                        <h3>StubHub: Ticketing Data Pipelines</h3>
                        <div class="project-description">
                            <p class="line-clamp">Built data engineering and automation pipelines for parking and event ticketing operations, reducing manual work and improving system reliability.</p>
                            <button class="read-more-btn" onclick="toggleReadMore(this)">Read More</button>
                        </div>
                    </div>
                </article>

                <!-- Turing -->
                <article class="project-card scale-in" data-tilt>
                    <div class="project-visual visual-contained">
                        <img src="https://lh3.googleusercontent.com/d/1GFxHEM9depLTJSAIlLTT5kC5H1W_B3m-"
                            alt="Turing project">
                    </div>
                    <div class="project-content">
                        <div class="project-meta">
                            <span class="project-tag">LLM Fine-Tuning</span>
                        </div>
                        <h3>Turing: RLHF Fine-Tuning of LLMs</h3>
                        <div class="project-description">
                            <p class="line-clamp">Led RLHF-based fine-tuning of Meta LLaMA and Microsoft models, improving response alignment by 20% and reward model quality scores by 15%, and reducing unsafe or low-quality outputs by 18%.</p>
                            <button class="read-more-btn" onclick="toggleReadMore(this)">Read More</button>
                        </div>
                    </div>
                </article>

                <!-- Voice Agent: replace the icon block with your video iframe -->
                <article class="project-card scale-in" data-tilt>
                    <div class="project-visual" style="display:flex;align-items:center;justify-content:center;">
                        <i class="fas fa-microphone" style="font-size:4rem;color:var(--accent-primary);"></i>
                    </div>
                    <div class="project-content">
                        <div class="project-meta">
                            <span class="project-tag">Voice AI</span>
                            <!-- Replace YOUR_VOICE_VIDEO_LINK with your Drive video link -->
                            <div class="project-links">
                                <a href="YOUR_VOICE_VIDEO_LINK" target="_blank" title="Watch Demo"><i
                                        class="fas fa-external-link-alt"></i></a>
                            </div>
                        </div>
                        <h3>In-House Voice Agent</h3>
                        <div class="project-description">
                            <p class="line-clamp">An in-house AI voice agent that holds natural spoken conversations, combining speech-to-text, LLM reasoning and text-to-speech.</p>
                            <button class="read-more-btn" onclick="toggleReadMore(this)">Read More</button>
                        </div>
                    </div>
                </article>
"""

if marker not in html:
    print("Could not find the projects grid. Nothing changed.")
else:
    shutil.copy("index.html", "index.before-update.html")
    # remove earlier versions of the four cards, then add the new ones
    html = re.sub(r"\s*<!-- (?:Circle2Learn|StubHub|Turing|Voice Agent)\b[^>]*-->\s*<article.*?</article>",
                  "", html, flags=re.S)
    open("index.html", "w", encoding="utf-8").write(html.replace(marker, marker + block, 1))
    print("Done. Old file saved as index.before-update.html")
