document.getElementById('hookForm').addEventListener('submit', async function(e) {
            e.preventDefault(); // Stop page reload

            // Get values
            const topic = document.getElementById('topic').value;
            const tone = document.getElementById('tone').value;
            const btn = document.getElementById('generateBtn');
            const loading = document.getElementById('loading');
            const results = document.getElementById('results');

            // UI State: Loading
            btn.disabled = true;
            btn.innerHTML = '<div class="loader ease-linear rounded-full border-2 border-t-2 border-white h-5 w-5 mr-2"></div> Generating...';
            loading.classList.remove('hidden');
            results.classList.add('hidden');
            results.innerHTML = ''; // Clear old results

            try {
                // Call the Backend API
                const response = await fetch('/api/generate', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ topic: topic, tone: tone })
                });

                const data = await response.json();

                // Build HTML for each hook
                data.forEach(item => {
                    const card = `
                        <div class="glass-card rounded-2xl p-6 relative group hover:bg-white/5 transition duration-300 border border-gray-800 hover:border-blue-500/30 animate-fade-in-up">
                            <div class="absolute -top-3 -right-3 bg-blue-600 text-white text-xs font-bold px-3 py-1 rounded-full shadow-lg">
                                ${item.score}/100
                            </div>
                            
                            <h3 class="text-purple-400 text-xs font-bold uppercase tracking-wider mb-4">${item.framework}</h3>
                            
                            <p class="text-lg font-medium text-white mb-6 leading-relaxed">"${item.hook}"</p>
                            
                            <div class="bg-black/30 p-3 rounded-lg border border-gray-700/30 mb-4">
                                <p class="text-xs text-gray-400">
                                    <i class="fas fa-brain mr-1 text-blue-400"></i> ${item.critique}
                                </p>
                            </div>

                            <button onclick="navigator.clipboard.writeText(\`${item.hook}\`)" class="w-full py-2 bg-gray-800 hover:bg-gray-700 rounded-lg text-sm font-semibold transition flex items-center justify-center gap-2">
                                <i class="far fa-copy"></i> Copy
                            </button>
                        </div>
                    `;
                    results.innerHTML += card;
                });

                // UI State: Success
                loading.classList.add('hidden');
                results.classList.remove('hidden');

            } catch (error) {
                alert("Error generating hooks. Check console.");
                console.error(error);
            } finally {
                // Reset Button
                btn.disabled = false;
                btn.innerHTML = 'Generate Viral Hooks 🚀';
            }
        });