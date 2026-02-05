// Chat state
let chatState = {
    step: 0,
    requirements: {
        data_type: [],
        use_case: [],
        latency_requirement: [],
        accuracy_priority: [],
        budget: [],
        industry: [],
        data_sources: [],
        special_features: [],
        team_expertise: "intermediate",
        data_volume: "medium",
        complexity_tolerance: [],
        scalability_requirement: []
    }
};

const chatQuestions = [
    {
        question: "What's your primary use case? For example: question answering, chatbot, analysis, search, etc.",
        field: "use_case",
        options: ["question_answering", "conversational", "analysis", "agentic_tasks", "search", "summarization", "document_understanding"],
        multi: true
    },
    {
        question: "What type of data will you be working with? For example: text documents, images, videos, databases, knowledge graphs, etc.",
        field: "data_type",
        options: ["text", "structured", "multi_modal", "graph", "mixed"],
        multi: true
    },
    {
        question: "What's your data volume? For example: small (<1GB), medium (1-100GB), large (100GB-1TB), or enterprise (>1TB)?",
        field: "data_volume",
        options: ["small", "medium", "large", "enterprise"],
        multi: false
    },
    {
        question: "What are your latency requirements? For example: real-time (<1s), fast (1-5s), or batch (>5s)?",
        field: "latency_requirement",
        options: ["real_time", "near_real_time", "batch", "flexible"],
        multi: true
    },
    {
        question: "How important is accuracy? For example: high (critical), medium (important), or low (basic is fine)?",
        field: "accuracy_priority",
        options: ["low", "medium", "high"],
        multi: true
    },
    {
        question: "What's your budget preference? For example: open source (free), cloud APIs (paid), or self-hosted?",
        field: "budget",
        options: ["open_source", "cloud_apis", "self_hosted", "mixed"],
        multi: true
    },
    {
        question: "What industry/domain are you in? (optional) For example: healthcare, legal, finance, education, etc.",
        field: "industry",
        options: ["general", "healthcare", "legal", "finance", "education", "ecommerce", "research", "customer_support"],
        multi: true,
        optional: true
    }
];

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    setupModeSwitching();
    setupChatInterface();
    setupFormInterface();
});

function setupModeSwitching() {
    const chatModeBtn = document.getElementById('chatModeBtn');
    const formModeBtn = document.getElementById('formModeBtn');
    const chatInterface = document.getElementById('chatInterface');
    const formInterface = document.getElementById('formInterface');

    chatModeBtn.addEventListener('click', () => {
        chatInterface.style.display = 'grid';
        formInterface.style.display = 'none';
        chatModeBtn.classList.add('active');
        formModeBtn.classList.remove('active');
    });

    formModeBtn.addEventListener('click', () => {
        chatInterface.style.display = 'none';
        formInterface.style.display = 'grid';
        formModeBtn.classList.add('active');
        chatModeBtn.classList.remove('active');
    });
}

function setupChatInterface() {
    const chatInput = document.getElementById('chatInput');
    const sendBtn = document.getElementById('sendBtn');

    sendBtn.addEventListener('click', handleChatMessage);
    chatInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            handleChatMessage();
        }
    });
}

function handleChatMessage() {
    const chatInput = document.getElementById('chatInput');
    const message = chatInput.value.trim();
    
    if (!message) return;

    // Add user message
    addMessage(message, 'user');
    chatInput.value = '';

    // Process message and extract requirements
    // processChatMessage will handle asking the next question, so we don't duplicate it here
    processChatMessage(message);
}

function processChatMessage(message) {
    const lowerMessage = message.toLowerCase().trim();
    
    // FIRST: Check if user wants to get recommendations (handle this before checking step)
    const recommendationTriggers = ['yes', 'get recommendation', 'recommend', 'go', 'proceed', 'continue', 'y', 'ok', 'okay', 'sure', 'let\'s go'];
    if (recommendationTriggers.some(trigger => lowerMessage.includes(trigger))) {
        getRecommendationsFromChat();
        return;
    }
    
    // If all questions are answered, auto-get recommendations
    if (chatState.step >= chatQuestions.length) {
        getRecommendationsFromChat();
        return;
    }
    
    const currentQuestion = chatQuestions[chatState.step];
    
    // Extract values from message with intelligent understanding
    const extracted = extractValuesFromMessage(lowerMessage, currentQuestion);
    
    // Smart decision-making: if no exact match, try intelligent inference
    let finalExtracted = extracted;
    if (extracted.length === 0 && !currentQuestion.optional) {
        finalExtracted = intelligentInference(lowerMessage, currentQuestion);
    }
    
    // Always advance if we got something OR use intelligent inference
    // This prevents infinite loops
    if (finalExtracted.length > 0 || currentQuestion.optional) {
        if (currentQuestion.multi) {
            chatState.requirements[currentQuestion.field] = finalExtracted.length > 0 ? finalExtracted : [currentQuestion.options[0]];
        } else {
            chatState.requirements[currentQuestion.field] = finalExtracted[0] || currentQuestion.options[0];
        }
        
        // Confirm understanding
        const confirmMsg = getConfirmationMessage(currentQuestion, finalExtracted);
        if (confirmMsg) {
            setTimeout(() => {
                addMessage(confirmMsg, 'bot');
            }, 300);
        }
        
        chatState.step++;
        
        // Ask next question or get recommendations
        setTimeout(() => {
            if (chatState.step < chatQuestions.length) {
                const nextQuestion = chatQuestions[chatState.step];
                const questionText = nextQuestion.question + (nextQuestion.multi ? " (You can mention multiple)" : "");
                const examples = getExamplesForQuestion(nextQuestion);
                addMessage(questionText + examples, 'bot');
            } else {
                // All questions answered - automatically get recommendations
                addMessage("Perfect! I have all the information I need. Getting your personalized RAG recommendations...", 'bot');
                setTimeout(() => {
                    getRecommendationsFromChat();
                }, 1500);
            }
        }, 800);
    } else {
        // If we still don't understand after inference, use default and advance
        // This prevents getting stuck
        if (currentQuestion.multi) {
            chatState.requirements[currentQuestion.field] = [currentQuestion.options[0]];
        } else {
            chatState.requirements[currentQuestion.field] = currentQuestion.options[0];
        }
        
        chatState.step++;
        
        // Show examples and ask next question
        const examples = getExamplesForQuestion(currentQuestion);
        setTimeout(() => {
            addMessage("I'll use a default value for now. " + examples, 'bot');
            if (chatState.step < chatQuestions.length) {
                setTimeout(() => {
                    const nextQuestion = chatQuestions[chatState.step];
                    const questionText = nextQuestion.question + (nextQuestion.multi ? " (You can mention multiple)" : "");
                    const nextExamples = getExamplesForQuestion(nextQuestion);
                    addMessage(questionText + nextExamples, 'bot');
                }, 1000);
            } else {
                setTimeout(() => {
                    addMessage("Perfect! Getting your personalized RAG recommendations...", 'bot');
                    getRecommendationsFromChat();
                }, 1000);
            }
        }, 500);
    }
}

function extractValuesFromMessage(message, question) {
    const extracted = [];
    const optionMap = {
        'question_answering': ['qa', 'question', 'answering', 'q&a', 'answer questions', 'ask questions', 'questions', 'faq'],
        'conversational': ['conversation', 'chat', 'chatbot', 'dialogue', 'converse', 'talk', 'discuss', 'chatting'],
        'analysis': ['analysis', 'analyze', 'analytics', 'analyzing', 'examine', 'study', 'research'],
        'agentic_tasks': ['agent', 'agentic', 'autonomous', 'automated', 'intelligent agent', 'ai agent'],
        'search': ['search', 'retrieval', 'find', 'looking for', 'searching'],
        'summarization': ['summarize', 'summary', 'summaries', 'summarizing', 'brief'],
        'document_understanding': ['document', 'doc', 'documents', 'pdf', 'files', 'reading documents'],
        'text': ['text', 'txt', 'textual', 'text data', 'text files', 'plain text'],
        'structured': ['structured', 'structured data', 'database', 'tables', 'sql', 'json', 'xml'],
        'multi_modal': ['multimodal', 'multi-modal', 'image', 'images', 'video', 'videos', 'audio', 'pictures', 'photos', 'visual'],
        'graph': ['graph', 'knowledge graph', 'relationships', 'entities', 'nodes', 'edges'],
        'mixed': ['mixed', 'multiple', 'various', 'different types', 'combination'],
        'small': ['small', 'little', 'tiny', '< 1gb', 'less than 1gb', 'under 1gb'],
        'medium': ['medium', 'moderate', 'average', '1-100gb', 'between 1 and 100gb'],
        'large': ['large', 'big', 'huge', '100gb-1tb', 'between 100gb and 1tb'],
        'enterprise': ['enterprise', 'very large', '> 1tb', 'more than 1tb', 'over 1tb', 'massive'],
        'real_time': ['real-time', 'realtime', 'instant', 'immediate', '< 1 second', 'under 1 second', 'less than 1s', 'sub-second'],
        'near_real_time': ['near real-time', 'near realtime', 'fast', 'quick', '1-5 seconds', '1 to 5 seconds', 'few seconds', 'couple seconds'],
        'batch': ['batch', 'slow', 'not urgent', '> 5 seconds', 'more than 5 seconds', 'can wait', 'delayed'],
        'flexible': ['flexible', 'any', 'doesn\'t matter', "don't care", 'no preference'],
        'low': ['low', 'not important', 'not critical', 'basic'],
        'high': ['high', 'very important', 'critical', 'essential', 'must be accurate'],
        'open_source': ['open source', 'free', 'opensource', 'no cost', 'free tools', 'open source tools'],
        'cloud_apis': ['cloud', 'api', 'apis', 'cloud services', 'paid api', 'commercial'],
        'self_hosted': ['self-hosted', 'self hosted', 'on-premise', 'on premise', 'own servers', 'self-host'],
        'healthcare': ['health', 'medical', 'healthcare', 'hospital', 'clinical', 'patient', 'diagnosis', 'medicine', 'health care'],
        'legal': ['legal', 'law', 'lawyer', 'attorney', 'legal documents', 'litigation', 'court', 'compliance', 'jurisdiction'],
        'finance': ['finance', 'financial', 'banking', 'bank', 'investment', 'trading', 'stock', 'market', 'financial services'],
        'education': ['education', 'educational', 'school', 'university', 'college', 'learning', 'teaching', 'student', 'academic'],
        'ecommerce': ['ecommerce', 'e-commerce', 'retail', 'shopping', 'online store', 'marketplace', 'store', 'e-commerce'],
        'research': ['research', 'academic', 'scientific', 'study', 'investigation', 'scholar', 'researcher', 'scientific research'],
        'customer_support': ['support', 'customer service', 'helpdesk', 'help desk', 'customer support', 'support team', 'help center']
    };

    // More aggressive matching with word boundaries and partial matches
    for (const option of question.options) {
        const keywords = optionMap[option] || [option];
        for (const keyword of keywords) {
            // Check for exact word match or partial match
            const regex = new RegExp(`\\b${keyword}\\b|${keyword}`, 'i');
            if (regex.test(message)) {
                if (!extracted.includes(option)) {
                    extracted.push(option);
                }
            }
        }
    }

    return extracted;
}

function intelligentInference(message, question) {
    // Check for skip/don't know responses
    if (/skip|don't know|dont know|not sure|unsure|any|doesn't matter|don't care|no preference|default/i.test(message)) {
        // Return sensible defaults
        const defaults = {
            'use_case': ['question_answering'],
            'data_type': ['text'],
            'data_volume': 'medium',
            'latency_requirement': ['near_real_time'],
            'accuracy_priority': ['medium'],
            'budget': ['open_source'],
            'industry': []
        };
        return defaults[question.field] || [];
    }
    
    // Intelligent inference when exact match fails
    const inferences = [];
    
    if (question.field === 'latency_requirement') {
        // Infer from time-related words
        if (/\d+\s*(second|sec|s)/i.test(message)) {
            const timeMatch = message.match(/(\d+)\s*(second|sec|s)/i);
            const seconds = parseInt(timeMatch[1]);
            if (seconds < 1) {
                inferences.push('real_time');
            } else if (seconds <= 5) {
                inferences.push('near_real_time');
            } else {
                inferences.push('batch');
            }
        } else if (/instant|immediate|right away|sub.second|under 1/i.test(message)) {
            inferences.push('real_time');
        } else if (/few|couple|several|quick|fast|1.5|2.3|3.4|4.5/i.test(message)) {
            inferences.push('near_real_time');
        } else if (/slow|delayed|later|batch|not urgent|can wait|minutes|hours/i.test(message)) {
            inferences.push('batch');
        } else {
            // Default to near_real_time if unclear
            inferences.push('near_real_time');
        }
    } else if (question.field === 'data_volume') {
        // Infer from size-related words or numbers
        if (/\d+\s*(gb|mb|kb)/i.test(message)) {
            const sizeMatch = message.match(/(\d+)\s*(gb|mb|kb)/i);
            const size = parseInt(sizeMatch[1]);
            const unit = sizeMatch[2].toLowerCase();
            if (unit === 'gb') {
                if (size < 1) inferences.push('small');
                else if (size <= 100) inferences.push('medium');
                else if (size <= 1000) inferences.push('large');
                else inferences.push('enterprise');
            } else if (unit === 'mb') {
                inferences.push('small');
            } else {
                inferences.push('small');
            }
        } else if (/small|little|tiny|few|small amount/i.test(message)) {
            inferences.push('small');
        } else if (/large|big|huge|massive|lots|many/i.test(message)) {
            if (/enterprise|very large|massive|terabyte|tb/i.test(message)) {
                inferences.push('enterprise');
            } else {
                inferences.push('large');
            }
        } else {
            // Default to medium
            inferences.push('medium');
        }
    } else if (question.field === 'accuracy_priority') {
        // Infer from importance words
        if (/high|very|critical|important|essential|must|need|accurate|precision/i.test(message)) {
            inferences.push('high');
        } else if (/low|basic|simple|not important|okay|fine/i.test(message)) {
            inferences.push('low');
        } else {
            inferences.push('medium');
        }
    } else if (question.field === 'use_case') {
        // Try to infer from context
        if (/chat|talk|conversation|dialogue|chatbot|assistant/i.test(message)) {
            inferences.push('conversational');
        } else if (/analyze|analysis|study|research|examine/i.test(message)) {
            inferences.push('analysis');
        } else if (/search|find|look|retrieval/i.test(message)) {
            inferences.push('search');
        } else if (/summar|brief|summary/i.test(message)) {
            inferences.push('summarization');
        } else if (/document|pdf|file|read/i.test(message)) {
            inferences.push('document_understanding');
        } else if (/agent|autonomous|automated/i.test(message)) {
            inferences.push('agentic_tasks');
        } else {
            // Default to question_answering
            inferences.push('question_answering');
        }
    } else if (question.field === 'data_type') {
        if (/image|photo|picture|video|audio|visual|multimodal|multi.modal/i.test(message)) {
            inferences.push('multi_modal');
        } else if (/graph|relationship|entity|node|edge|knowledge graph/i.test(message)) {
            inferences.push('graph');
        } else if (/database|table|structured|json|xml|sql|relational/i.test(message)) {
            inferences.push('structured');
        } else if (/mixed|multiple|various|different|both/i.test(message)) {
            inferences.push('mixed');
        } else {
            inferences.push('text');
        }
    } else if (question.field === 'budget') {
        if (/free|open|no cost|cheap|budget/i.test(message)) {
            inferences.push('open_source');
        } else if (/cloud|api|paid|commercial|subscription/i.test(message)) {
            inferences.push('cloud_apis');
        } else if (/self.host|on.premise|own server|self.hosted/i.test(message)) {
            inferences.push('self_hosted');
        } else {
            inferences.push('open_source');
        }
    }
    
    return inferences;
}

function getExamplesForQuestion(question) {
    const examples = {
        'use_case': '<br><br><strong>Examples:</strong><br>• "Question answering" or "Q&A"<br>• "Conversational chatbot" or "Chat"<br>• "Data analysis" or "Analysis"<br>• "Search system" or "Search"<br>• You can mention multiple like: "Q&A and conversational"',
        'data_type': '<br><br><strong>Examples:</strong><br>• "Text documents" or "Text"<br>• "Images and videos" or "Multi-modal"<br>• "Knowledge graphs" or "Graph"<br>• "Structured data" or "Databases"<br>• "Mixed types" or "Multiple"',
        'data_volume': '<br><br><strong>Examples:</strong><br>• "Small" or "Less than 1GB"<br>• "Medium" or "1-100GB"<br>• "Large" or "100GB-1TB"<br>• "Enterprise" or "More than 1TB"',
        'latency_requirement': '<br><br><strong>Examples:</strong><br>• "Real-time" or "Instant" or "Less than 1 second"<br>• "Near real-time" or "1-5 seconds" or "Fast"<br>• "Batch" or "Can wait" or "More than 5 seconds"<br>• "Flexible" or "Any"<br>• You can mention multiple like: "Fast or real-time"',
        'accuracy_priority': '<br><br><strong>Examples:</strong><br>• "High" or "Very important" or "Critical"<br>• "Medium" or "Moderate"<br>• "Low" or "Basic"<br>• You can mention multiple preferences',
        'budget': '<br><br><strong>Examples:</strong><br>• "Open source" or "Free"<br>• "Cloud APIs" or "Paid services"<br>• "Self-hosted" or "On-premise"<br>• "Mixed" or "Any"',
        'industry': '<br><br><strong>Examples:</strong><br>• "Healthcare" or "Medical"<br>• "Legal" or "Law"<br>• "Finance" or "Banking"<br>• "Education" or "School"<br>• "General" or "Other"'
    };
    
    return examples[question.field] || '<br><br>Please provide more details about your requirements.';
}

function getConfirmationMessage(question, extracted) {
    if (extracted.length === 0) return null;
    
    const confirmations = {
        'use_case': `Got it! You need: ${extracted.join(', ')}`,
        'data_type': `Understood! Your data type: ${extracted.join(', ')}`,
        'data_volume': `Perfect! Data volume: ${extracted[0]}`,
        'latency_requirement': `Noted! Latency: ${extracted.join(', ')}`,
        'accuracy_priority': `Understood! Accuracy priority: ${extracted.join(', ')}`,
        'budget': `Got it! Budget: ${extracted.join(', ')}`,
        'industry': `Perfect! Industry: ${extracted.join(', ')}`
    };
    
    return confirmations[question.field] || null;
}

function addMessage(text, type) {
    const messagesDiv = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type}-message`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    if (type === 'bot') {
        contentDiv.innerHTML = `<strong>RAG Assistant:</strong> ${text}`;
    } else {
        contentDiv.textContent = text;
    }
    
    messageDiv.appendChild(contentDiv);
    messagesDiv.appendChild(messageDiv);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

// Prevent duplicate calls
let isGettingRecommendations = false;

function getRecommendationsFromChat() {
    // Prevent duplicate calls
    if (isGettingRecommendations) {
        return;
    }
    isGettingRecommendations = true;
    
    addMessage("Analyzing your requirements and getting personalized recommendations...", 'bot');
    
    // Convert chat requirements to API format with proper defaults
    const requirements = {
        data_type: Array.isArray(chatState.requirements.data_type) && chatState.requirements.data_type.length > 0 
            ? chatState.requirements.data_type : ["text"],
        data_volume: chatState.requirements.data_volume || "medium",
        use_case: Array.isArray(chatState.requirements.use_case) && chatState.requirements.use_case.length > 0 
            ? chatState.requirements.use_case : ["question_answering"],
        latency_requirement: Array.isArray(chatState.requirements.latency_requirement) && chatState.requirements.latency_requirement.length > 0 
            ? chatState.requirements.latency_requirement : ["near_real_time"],
        accuracy_priority: Array.isArray(chatState.requirements.accuracy_priority) && chatState.requirements.accuracy_priority.length > 0 
            ? chatState.requirements.accuracy_priority : ["medium"],
        budget: Array.isArray(chatState.requirements.budget) && chatState.requirements.budget.length > 0 
            ? chatState.requirements.budget : ["open_source"],
        complexity_tolerance: Array.isArray(chatState.requirements.complexity_tolerance) && chatState.requirements.complexity_tolerance.length > 0 
            ? chatState.requirements.complexity_tolerance : ["medium"],
        scalability_requirement: Array.isArray(chatState.requirements.scalability_requirement) && chatState.requirements.scalability_requirement.length > 0 
            ? chatState.requirements.scalability_requirement : ["medium"],
        industry: (Array.isArray(chatState.requirements.industry) && chatState.requirements.industry.length > 0) 
            ? chatState.requirements.industry : null,
        data_sources: (Array.isArray(chatState.requirements.data_sources) && chatState.requirements.data_sources.length > 0) 
            ? chatState.requirements.data_sources : null,
        special_features: (Array.isArray(chatState.requirements.special_features) && chatState.requirements.special_features.length > 0) 
            ? chatState.requirements.special_features : null,
        team_expertise: chatState.requirements.team_expertise || "intermediate",
        existing_infrastructure: {
            vector_db: ["none"],
            llm_provider: ["openrouter"]
        }
    };

    // Switch to form mode to show results
    setTimeout(() => {
        if (document.getElementById('formModeBtn')) {
            document.getElementById('formModeBtn').click();
        }
        setTimeout(() => {
            submitRecommendationRequest(requirements);
            isGettingRecommendations = false;
        }, 500);
    }, 500);
}

function quickStart(useCase) {
    document.getElementById('chatInput').value = useCase;
    handleChatMessage();
}

async function explainRAG(ragId, displayIndex) {
    const explanationDiv = document.getElementById(`explanation-${displayIndex}`);
    const button = document.getElementById(`explain-btn-${displayIndex}`);
    
    if (!explanationDiv) return;
    
    // Toggle visibility
    if (explanationDiv.style.display === 'none' || !explanationDiv.innerHTML.trim()) {
        explanationDiv.style.display = 'block';
        explanationDiv.innerHTML = '<div class="spinner"></div><p style="text-align: center; color: #667eea;">Getting detailed explanation...</p>';
        if (button) button.disabled = true;
        
        try {
            const response = await fetch('/api/v1/explain-rag', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ rag_id: ragId })
            });
            
            if (!response.ok) {
                // Try to get error details from response
                let errorMessage = 'Failed to get explanation';
                try {
                    const errorData = await response.json();
                    errorMessage = errorData.detail || errorData.message || errorMessage;
                } catch (e) {
                    errorMessage = `HTTP ${response.status}: ${response.statusText}`;
                }
                throw new Error(errorMessage);
            }
            
            const data = await response.json();
            explanationDiv.innerHTML = `
                <h4 style="color: #667eea; margin-bottom: 12px; font-size: 1.1em;">📚 Detailed Explanation: ${data.rag_name}</h4>
                <div style="line-height: 1.8; color: #333; white-space: pre-wrap; text-align: left;">${data.explanation}</div>
            `;
        } catch (error) {
            let errorMsg = error.message || 'Unknown error';
            // Provide helpful guidance based on error
            if (errorMsg.includes('OPENROUTER_API_KEY') || errorMsg.includes('API key')) {
                errorMsg = 'API key not configured. Please set OPENROUTER_API_KEY in your .env file.';
            } else if (errorMsg.includes('404') || errorMsg.includes('not found')) {
                errorMsg = 'RAG system not found. Please try again.';
            } else if (errorMsg.includes('500') || errorMsg.includes('Internal Server Error')) {
                errorMsg = 'Server error. Please check your API key configuration and try again.';
            }
            
            explanationDiv.innerHTML = `
                <p style="color: #c33; margin-bottom: 10px;">❌ Error: ${errorMsg}</p>
                <p style="color: #666; font-size: 0.9em;">
                    Make sure:<br>
                    • The server is running<br>
                    • Your OPENROUTER_API_KEY is set in .env file<br>
                    • The API key is valid
                </p>
            `;
        } finally {
            if (button) button.disabled = false;
        }
    } else {
        explanationDiv.style.display = 'none';
    }
}

// Form Interface
function setupFormInterface() {
    const form = document.getElementById('requirementsForm');
    form.addEventListener('submit', handleFormSubmit);
}

function handleFormSubmit(e) {
    e.preventDefault();
    
    const formData = new FormData(e.target);
    const requirements = {
        data_type: Array.from(formData.getAll('data_type')),
        data_volume: formData.get('data_volume'),
        use_case: Array.from(formData.getAll('use_case')),
        latency_requirement: Array.from(formData.getAll('latency_requirement')),
        accuracy_priority: Array.from(formData.getAll('accuracy_priority')),
        budget: Array.from(formData.getAll('budget')),
        industry: formData.getAll('industry').length > 0 ? Array.from(formData.getAll('industry')) : null,
        data_sources: formData.getAll('data_sources').length > 0 ? Array.from(formData.getAll('data_sources')) : null,
        special_features: formData.getAll('special_features').length > 0 ? Array.from(formData.getAll('special_features')) : null,
        team_expertise: formData.get('team_expertise'),
        complexity_tolerance: Array.from(formData.getAll('complexity_tolerance')),
        scalability_requirement: Array.from(formData.getAll('scalability_requirement')),
        special_requirements: formData.get('special_requirements') || null,
        existing_infrastructure: {
            vector_db: ["none"],
            llm_provider: ["openrouter"]
        }
    };

    // Ensure at least one value for required multi-select fields
    if (requirements.data_type.length === 0) requirements.data_type = ["text"];
    if (requirements.use_case.length === 0) requirements.use_case = ["question_answering"];
    if (requirements.latency_requirement.length === 0) requirements.latency_requirement = ["near_real_time"];
    if (requirements.accuracy_priority.length === 0) requirements.accuracy_priority = ["medium"];
    if (requirements.budget.length === 0) requirements.budget = ["open_source"];
    if (requirements.complexity_tolerance.length === 0) requirements.complexity_tolerance = ["medium"];
    if (requirements.scalability_requirement.length === 0) requirements.scalability_requirement = ["medium"];

    submitRecommendationRequest(requirements);
}

function submitRecommendationRequest(requirements) {
    const loadingDiv = document.getElementById('loading');
    const errorDiv = document.getElementById('error');
    const resultsDiv = document.getElementById('results');
    const submitBtn = document.getElementById('submitBtn');

    // Show loading
    resultsDiv.innerHTML = '';
    resultsDiv.classList.remove('show');
    errorDiv.style.display = 'none';
    loadingDiv.style.display = 'block';
    if (submitBtn) submitBtn.disabled = true;

    fetch('/api/v1/recommend', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(requirements)
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        displayResults(data);
        isGettingRecommendations = false; // Reset flag on success
    })
    .catch(error => {
        errorDiv.textContent = `Error: ${error.message}. Make sure the server is running on http://127.0.0.1:8000`;
        errorDiv.style.display = 'block';
        isGettingRecommendations = false; // Reset flag on error
    })
    .finally(() => {
        loadingDiv.style.display = 'none';
        if (submitBtn) submitBtn.disabled = false;
    });
}

function displayResults(data) {
    const resultsDiv = document.getElementById('results');
    resultsDiv.innerHTML = '';
    
    if (data.top_recommendations && data.top_recommendations.length > 0) {
        data.top_recommendations.forEach((rec, index) => {
            const card = document.createElement('div');
            card.className = 'recommendation-card';
            
            const scorePercent = (rec.confidence_score * 100).toFixed(1);
            
            card.innerHTML = `
                <div class="recommendation-header">
                    <div class="recommendation-title">${index + 1}. ${rec.rag_system_name}</div>
                    <div class="confidence-score">${scorePercent}% Match</div>
                </div>
                <p style="color: #666; margin-bottom: 15px;">${rec.explanation}</p>
                
                <div style="margin-bottom: 15px;">
                    <button class="explain-btn" onclick="explainRAG('${rec.rag_system_id}', ${index})" id="explain-btn-${index}">
                        💡 Tell me more about this RAG
                    </button>
                    <div id="explanation-${index}" class="rag-explanation" style="display: none; margin-top: 15px; padding: 15px; background: #f0f4ff; border-radius: 8px; border-left: 4px solid #667eea;"></div>
                </div>
                
                <div class="tabs">
                    <button class="tab active" onclick="showTab(${index}, 'why')">Why Recommended</button>
                    <button class="tab" onclick="showTab(${index}, 'code')">Code Template</button>
                    <button class="tab" onclick="showTab(${index}, 'roadmap')">Roadmap</button>
                </div>
                
                <div class="tab-content active" id="tab-${index}-why">
                    <div class="detail-section">
                        <h4>✅ Why This System:</h4>
                        <ul>
                            ${rec.why_recommended.map(r => `<li>${r}</li>`).join('')}
                        </ul>
                    </div>
                    ${rec.why_not_recommended && rec.why_not_recommended.length > 0 ? `
                    <div class="detail-section">
                        <h4>⚠️ Considerations:</h4>
                        <ul>
                            ${rec.why_not_recommended.map(r => `<li>${r}</li>`).join('')}
                        </ul>
                    </div>
                    ` : ''}
                    <div class="detail-section">
                        <h4>📊 Performance:</h4>
                        <ul>
                            <li>Latency: ${rec.performance_metrics.expected_latency}</li>
                            <li>Accuracy: ${rec.performance_metrics.accuracy_level}</li>
                            <li>Scalability: ${rec.performance_metrics.scalability}</li>
                        </ul>
                    </div>
                </div>
                
                <div class="tab-content" id="tab-${index}-code">
                    ${rec.code_templates && rec.code_templates.length > 0 ? `
                        <div class="detail-section">
                            <h4>Framework: ${rec.code_templates[0].framework}</h4>
                            <div class="code-preview">${escapeHtml(rec.code_templates[0].code.substring(0, 500))}...</div>
                            <p style="margin-top: 10px; color: #666; font-size: 0.9em;">
                                <strong>Dependencies:</strong> ${rec.code_templates[0].dependencies.join(', ')}
                            </p>
                        </div>
                    ` : '<p>Code template not available</p>'}
                </div>
                
                <div class="tab-content" id="tab-${index}-roadmap">
                    <div class="detail-section">
                        <h4>Implementation Steps:</h4>
                        <ol style="padding-left: 20px;">
                            ${rec.implementation_roadmap.map(step => `
                                <li style="margin-bottom: 10px;">
                                    <strong>${step.title}</strong> (${step.estimated_time})
                                    <br><span style="color: #666; font-size: 0.9em;">${step.description}</span>
                                </li>
                            `).join('')}
                        </ol>
                    </div>
                </div>
            `;
            
            resultsDiv.appendChild(card);
        });
        
        resultsDiv.classList.add('show');
        
        // Scroll to results if in form mode
        if (document.getElementById('formInterface').style.display !== 'none') {
            document.getElementById('resultsPanel').scrollIntoView({ behavior: 'smooth' });
        }
    } else {
        resultsDiv.innerHTML = '<p>No recommendations found. Please try different requirements.</p>';
        resultsDiv.classList.add('show');
    }
}

function showTab(index, tabName) {
    // Hide all tabs for this recommendation
    const tabs = document.querySelectorAll(`#tab-${index}-why, #tab-${index}-code, #tab-${index}-roadmap`);
    tabs.forEach(tab => tab.classList.remove('active'));
    
    // Show selected tab
    document.getElementById(`tab-${index}-${tabName}`).classList.add('active');
    
    // Update tab buttons
    const card = document.querySelectorAll('.recommendation-card')[index];
    const tabButtons = card.querySelectorAll('.tab');
    tabButtons.forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
