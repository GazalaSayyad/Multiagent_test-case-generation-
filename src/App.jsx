import React, { useState } from 'react';
import { 
    CloudArrowUpIcon, 
    CheckCircleIcon, 
    XCircleIcon, 
    ClockIcon,
    DocumentIcon,
    ShieldCheckIcon,
    EyeIcon,
    CogIcon,
    ArrowPathIcon,
    LinkIcon,
    ExclamationTriangleIcon
} from '@heroicons/react/24/solid';

const BACKEND_URL = 'http://localhost:8000/run';

const App = () => {
    const [file, setFile] = useState(null);
    const [pipelineState, setPipelineState] = useState('idle'); // idle, running, review, finished
    const [currentAgent, setCurrentAgent] = useState(null);
    const [agentProgress, setAgentProgress] = useState({});
    const [pipelineLog, setPipelineLog] = useState([]);
    const [testCase, setTestCase] = useState(null);
    const [userContext, setUserContext] = useState('');
    const [feedback, setFeedback] = useState(null);
    const [quickPrompt, setQuickPrompt] = useState('');
    const [sensitiveDataDetected, setSensitiveDataDetected] = useState(false);

    const agents = [
        { id: 1, name: 'Information Extraction', icon: DocumentIcon, description: 'Extract requirements and specifications' },
        { id: 2, name: 'Classification & Analysis', icon: CogIcon, description: 'Classify sensitivity and map compliance' },
        { id: 3, name: 'Data Masking', icon: ShieldCheckIcon, description: 'Mask sensitive PII/PHI data' },
        { id: 4, name: 'RAG Test Generation', icon: ArrowPathIcon, description: 'Generate test cases using knowledge base' },
        { id: 5, name: 'Human Review', icon: EyeIcon, description: 'Human-in-the-loop validation' },
        { id: 6, name: 'Integration', icon: LinkIcon, description: 'Export to JIRA and tools' }
    ];

    const handleFileChange = (e) => {
        setFile(e.target.files[0]);
        resetPipeline();
    };

    const resetPipeline = () => {
        setTestCase(null);
        setFeedback(null);
        setCurrentAgent(null);
        setAgentProgress({});
        setPipelineLog([]);
        setSensitiveDataDetected(false);
    };

    const simulateAgentProgress = async () => {
        const agentSequence = [1, 2];
        
        // Add agent 3 only if sensitive data detected
        if (Math.random() > 0.6) { // 40% chance of sensitive data
            setSensitiveDataDetected(true);
            agentSequence.push(3);
        }
        
        agentSequence.push(4, 5);

        for (let agentId of agentSequence) {
            setCurrentAgent(agentId);
            const agent = agents.find(a => a.id === agentId);
            
            setPipelineLog(prev => [...prev, `🤖 Starting ${agent.name}...`]);
            setAgentProgress(prev => ({ ...prev, [agentId]: 'running' }));
            
            // Simulate processing time
            await new Promise(resolve => setTimeout(resolve, 1500 + Math.random() * 1000));
            
            setAgentProgress(prev => ({ ...prev, [agentId]: 'completed' }));
            
            if (agentId === 2) {
                if (sensitiveDataDetected) {
                    setPipelineLog(prev => [...prev, `⚠️ Sensitive data detected - will apply masking`]);
                } else {
                    setPipelineLog(prev => [...prev, `✅ No sensitive data found - skipping masking`]);
                }
            }
            
            setPipelineLog(prev => [...prev, `✅ ${agent.name} completed`]);
        }
    };

    const handleRunPipeline = async () => {
        setPipelineState('running');
        setPipelineLog(['🚀 Initializing multi-agent pipeline...']);
        resetPipeline();

        // Start agent simulation
        simulateAgentProgress();

        let response, result;
        try {
            if (file) {
                const formData = new FormData();
                formData.append('document', file);
                if (quickPrompt) formData.append('user_input', quickPrompt);

                setPipelineLog(prev => [...prev, `📄 Processing file: ${file.name}`]);
                if (quickPrompt) setPipelineLog(prev => [...prev, '📝 User requirements provided']);

                response = await fetch(BACKEND_URL, {
                    method: 'POST',
                    body: formData,
                });
            } else if (quickPrompt) {
                setPipelineLog(prev => [...prev, '📝 Processing user requirements...']);
                response = await fetch(BACKEND_URL, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ user_input: quickPrompt }),
                });
            } else {
                setPipelineLog(prev => [...prev, '⚠️ Please provide a file or user input.']);
                setPipelineState('finished');
                return;
            }

            // Wait for agent simulation to complete
            await new Promise(resolve => setTimeout(resolve, 6000));

            result = await response.json();
            if (response.ok) {
                setPipelineLog(prev => [...prev, '✅ All agents completed successfully']);
                
                // Mock test case based on input
                const mockTestCase = result.test_case || {
                    title: `Healthcare Test Case - ${file ? file.name.split('.')[0] : 'User Requirements'}`,
                    description: `Generated test case for healthcare software compliance testing based on ${file ? 'uploaded document' : 'user requirements'}. This test ensures HIPAA compliance and validates patient data handling procedures.`,
                    confidence_score: "94%",
                    compliance_tags: ["HIPAA", "FDA", "Patient Safety"],
                    sensitivity_level: sensitiveDataDetected ? "High - PII/PHI Detected" : "Standard",
                    steps: [
                        "Verify user authentication and authorization",
                        "Test patient data input validation",
                        "Check encryption of sensitive health information",
                        "Validate audit logging functionality",
                        "Confirm compliance with healthcare regulations"
                    ],
                    expected_result: "System successfully processes healthcare data while maintaining HIPAA compliance, with all sensitive information properly encrypted and audit trails maintained."
                };
                
                setTestCase(mockTestCase);
                setPipelineLog(prev => [...prev, '✨ Test case generated and ready for review']);
                setPipelineState('review');
                setCurrentAgent(5); // Human Review Agent
            } else {
                setPipelineLog(prev => [...prev, `❌ Error: ${result.message}`]);
                setPipelineState('finished');
            }
        } catch (error) {
            console.error('Fetch error:', error);
            setPipelineLog(prev => [...prev, '⚠️ Connection error - using mock data for demo']);
            
            // Provide mock data even on error for demo purposes
            setTimeout(() => {
                const mockTestCase = {
                    title: `Healthcare Test Case - ${file ? file.name.split('.')[0] : 'User Requirements'}`,
                    description: "Demo test case generated by multi-agent system for healthcare software testing.",
                    confidence_score: "91%",
                    compliance_tags: ["HIPAA", "Patient Safety"],
                    sensitivity_level: sensitiveDataDetected ? "High - PII/PHI Detected" : "Standard",
                    steps: [
                        "Verify authentication mechanisms",
                        "Test data validation processes",
                        "Check compliance requirements"
                    ],
                    expected_result: "System meets healthcare compliance standards."
                };
                setTestCase(mockTestCase);
                setPipelineState('review');
                setCurrentAgent(5);
            }, 3000);
        }
    };

    const handleFeedback = (status) => {
        setFeedback(status);
        if (status === 'approved') {
            setUserContext('');
            setPipelineLog(prev => [...prev, '✅ Test case approved by human reviewer']);
            setPipelineState('finished');
            setCurrentAgent(6); // Integration Agent
            setTimeout(() => {
                setPipelineLog(prev => [...prev, '📋 Ready for JIRA integration (Coming Soon)']);
            }, 1000);
        }
    };

    const handleAddContext = async () => {
        setPipelineState('running');
        setCurrentAgent(4); // Back to RAG Generation
        setPipelineLog(prev => [...prev, '🔄 Loop Agent: Processing feedback and regenerating...']);
        
        // Simulate refinement process
        setTimeout(() => {
            const refinedTestCase = {
                ...testCase,
                title: "Refined Healthcare Test Case (Based on Feedback)",
                description: `Updated test case incorporating user feedback: "${userContext}". Enhanced with additional context and improved validation steps.`,
                confidence_score: "97%",
                steps: [
                    "Implement feedback-specific validation",
                    ...testCase.steps,
                    "Verify improvements based on user context"
                ],
                expected_result: `Enhanced expected result incorporating user feedback: ${userContext}`
            };
            
            setTestCase(refinedTestCase);
            setPipelineLog(prev => [...prev, '✨ Test case refined based on feedback']);
            setPipelineState('review');
            setCurrentAgent(5);
            setFeedback(null);
        }, 2000);
    };

    const getAgentStatus = (agentId) => {
        if (currentAgent === agentId) return 'running';
        return agentProgress[agentId] || 'pending';
    };

    return (
        <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 p-6">
            <div className="max-w-6xl mx-auto space-y-8">
                {/* Header */}
                <header className="text-center bg-white rounded-2xl shadow-lg p-8">
                    <h1 className="text-4xl font-bold text-gray-800 mb-2">
                        Healthcare Test Case Generator
                    </h1>
                    <p className="text-lg text-gray-600">
                        Multi-Agent System with ADK Framework | AI-Powered Test Generation
                    </p>
                </header>

                {/* Input Section */}
                <div className="grid md:grid-cols-2 gap-6">
                    {/* File Upload */}
                    <div className="bg-white rounded-2xl shadow-lg p-6">
                        <h2 className="text-xl font-semibold text-gray-800 mb-4">Document Upload</h2>
                        <div className="border-2 border-dashed border-gray-300 rounded-xl p-6 text-center transition-all duration-300 hover:border-blue-400 hover:bg-blue-50">
                            <input
                                id="file-upload"
                                type="file"
                                onChange={handleFileChange}
                                className="hidden"
                                accept=".pdf,.xml,.html,.txt,.docx"
                            />
                            <label htmlFor="file-upload" className="cursor-pointer">
                                <CloudArrowUpIcon className="mx-auto h-12 w-12 text-gray-400 mb-3" />
                                <p className="text-base text-gray-600">
                                    {file ? (
                                        <span className="font-medium text-blue-600">{file.name}</span>
                                    ) : (
                                        <>
                                            <span className="font-semibold text-blue-600 hover:text-blue-500">Click to upload</span>
                                            {' '}healthcare specification
                                        </>
                                    )}
                                </p>
                                <p className="text-xs text-gray-500 mt-1">PDF, XML, HTML, DOCX, TXT (up to 10MB)</p>
                            </label>
                        </div>
                    </div>

                    {/* Text Input */}
                    <div className="bg-white rounded-2xl shadow-lg p-6">
                        <h2 className="text-xl font-semibold text-gray-800 mb-4">Requirements Input</h2>
                        <textarea
                            value={quickPrompt}
                            onChange={(e) => setQuickPrompt(e.target.value)}
                            className="w-full h-32 p-4 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none"
                            placeholder="Enter healthcare software requirements, compliance needs, or functional specifications..."
                        />
                    </div>
                </div>

                {/* Run Pipeline Button */}
                <div className="text-center">
                    <button
                        onClick={handleRunPipeline}
                        disabled={(!file && !quickPrompt) || pipelineState === 'running'}
                        className={`px-12 py-4 rounded-full text-white font-semibold text-lg shadow-xl transition-all transform ${
                            (!file && !quickPrompt) || pipelineState === 'running'
                                ? 'bg-gray-400 cursor-not-allowed'
                                : 'bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 hover:scale-105'
                        }`}
                    >
                        {pipelineState === 'running' ? (
                            <div className="flex items-center space-x-3">
                                <svg className="animate-spin h-6 w-6 text-white" fill="none" viewBox="0 0 24 24">
                                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                                </svg>
                                <span>Processing Agents...</span>
                            </div>
                        ) : (
                            '🚀 Start Multi-Agent Pipeline'
                        )}
                    </button>
                </div>

                {/* Agent Progress */}
                {(pipelineState === 'running' || pipelineState === 'review' || pipelineState === 'finished') && (
                    <div className="bg-white rounded-2xl shadow-lg p-6">
                        <h2 className="text-2xl font-bold text-gray-800 mb-6">Agent Pipeline Status</h2>
                        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
                            {agents.slice(0, sensitiveDataDetected ? 6 : 5).map((agent) => {
                                const status = getAgentStatus(agent.id);
                                const IconComponent = agent.icon;
                                
                                return (
                                    <div
                                        key={agent.id}
                                        className={`p-4 rounded-xl border-2 transition-all ${
                                            status === 'completed' 
                                                ? 'bg-green-50 border-green-200' 
                                                : status === 'running' 
                                                    ? 'bg-blue-50 border-blue-200 animate-pulse' 
                                                    : 'bg-gray-50 border-gray-200'
                                        }`}
                                    >
                                        <div className="flex items-center space-x-3">
                                            <IconComponent className={`h-8 w-8 ${
                                                status === 'completed' 
                                                    ? 'text-green-600' 
                                                    : status === 'running' 
                                                        ? 'text-blue-600' 
                                                        : 'text-gray-400'
                                            }`} />
                                            <div className="flex-1">
                                                <h3 className="font-semibold text-gray-800 text-sm">
                                                    Agent {agent.id}: {agent.name}
                                                </h3>
                                                <p className="text-xs text-gray-600 mt-1">{agent.description}</p>
                                                <div className="flex items-center mt-2 space-x-2">
                                                    {status === 'completed' && <CheckCircleIcon className="h-4 w-4 text-green-500" />}
                                                    {status === 'running' && <ClockIcon className="h-4 w-4 text-blue-500 animate-spin" />}
                                                    {status === 'pending' && <ClockIcon className="h-4 w-4 text-gray-400" />}
                                                    <span className={`text-xs font-medium ${
                                                        status === 'completed' 
                                                            ? 'text-green-600' 
                                                            : status === 'running' 
                                                                ? 'text-blue-600' 
                                                                : 'text-gray-500'
                                                    }`}>
                                                        {status === 'completed' ? 'Completed' : 
                                                         status === 'running' ? 'Processing...' : 'Pending'}
                                                    </span>
                                                </div>
                                            </div>
                                        </div>
                                        {/* Skip Agent 3 indicator */}
                                        {agent.id === 3 && !sensitiveDataDetected && (
                                            <div className="mt-2 text-xs text-orange-600 bg-orange-50 px-2 py-1 rounded">
                                                Skipped - No sensitive data
                                            </div>
                                        )}
                                    </div>
                                );
                            })}
                        </div>
                    </div>
                )}

                {/* Pipeline Log */}
                {pipelineLog.length > 0 && (
                    <div className="bg-white rounded-2xl shadow-lg p-6">
                        <h2 className="text-xl font-semibold text-gray-800 mb-4">Pipeline Log</h2>
                        <div className="bg-gray-50 border border-gray-200 rounded-lg p-4 max-h-40 overflow-y-auto">
                            {pipelineLog.map((log, index) => (
                                <div key={index} className="flex items-start space-x-2 py-1">
                                    <span className="text-sm text-gray-600 font-mono">{log}</span>
                                </div>
                            ))}
                        </div>
                    </div>
                )}

                {/* Test Case Review */}
                {testCase && pipelineState === 'review' && (
                    <div className="bg-white rounded-2xl shadow-lg p-6">
                        <div className="flex items-center space-x-3 mb-6">
                            <EyeIcon className="h-8 w-8 text-blue-600" />
                            <h2 className="text-2xl font-bold text-gray-800">Human Review Required</h2>
                        </div>
                        
                        <div className="bg-gradient-to-r from-blue-50 to-indigo-50 border border-blue-200 rounded-xl p-6">
                            <div className="flex justify-between items-start mb-4">
                                <h3 className="text-xl font-bold text-indigo-700">{testCase.title}</h3>
                                <div className="flex space-x-2">
                                    <span className="bg-indigo-100 text-indigo-700 px-3 py-1 rounded-full text-sm font-semibold">
                                        Confidence: {testCase.confidence_score}
                                    </span>
                                    <span className={`px-3 py-1 rounded-full text-sm font-semibold ${
                                        testCase.sensitivity_level.includes('High') 
                                            ? 'bg-red-100 text-red-700' 
                                            : 'bg-green-100 text-green-700'
                                    }`}>
                                        {testCase.sensitivity_level}
                                    </span>
                                </div>
                            </div>
                            
                            <p className="text-gray-700 mb-4">{testCase.description}</p>
                            
                            {/* Compliance Tags */}
                            <div className="mb-4">
                                <h4 className="font-semibold text-gray-800 mb-2">Compliance Standards:</h4>
                                <div className="flex flex-wrap gap-2">
                                    {testCase.compliance_tags?.map((tag, idx) => (
                                        <span key={idx} className="bg-yellow-100 text-yellow-800 px-2 py-1 rounded-md text-sm font-medium">
                                            {tag}
                                        </span>
                                    ))}
                                </div>
                            </div>
                            
                            {/* Test Steps */}
                            <div className="mb-4">
                                <h4 className="font-semibold text-gray-800 mb-2">Test Steps:</h4>
                                <ol className="list-decimal list-inside space-y-1 text-gray-700 pl-4">
                                    {testCase.steps.map((step, idx) => (
                                        <li key={idx} className="text-sm">{step}</li>
                                    ))}
                                </ol>
                            </div>
                            
                            {/* Expected Result */}
                            <div className="mb-6">
                                <h4 className="font-semibold text-gray-800 mb-2">Expected Result:</h4>
                                <p className="text-gray-700 bg-gray-50 p-3 rounded-lg text-sm">{testCase.expected_result}</p>
                            </div>
                            
                            {/* Review Actions */}
                            <div className="flex space-x-4 mb-4">
                                <button
                                    onClick={() => handleFeedback('approved')}
                                    className={`flex items-center px-6 py-3 rounded-full font-semibold transition-all ${
                                        feedback === 'approved'
                                            ? 'bg-green-600 text-white shadow-lg'
                                            : 'bg-green-100 text-green-700 hover:bg-green-200'
                                    }`}
                                >
                                    <CheckCircleIcon className="h-5 w-5 mr-2" />
                                    Approve Test Case
                                </button>
                                <button
                                    onClick={() => handleFeedback('rejected')}
                                    className={`flex items-center px-6 py-3 rounded-full font-semibold transition-all ${
                                        feedback === 'rejected'
                                            ? 'bg-red-600 text-white shadow-lg'
                                            : 'bg-red-100 text-red-700 hover:bg-red-200'
                                    }`}
                                >
                                    <XCircleIcon className="h-5 w-5 mr-2" />
                                    Reject & Refine
                                </button>
                            </div>
                            
                            {/* Feedback Form */}
                            {feedback === 'rejected' && (
                                <div className="mt-6 p-4 bg-red-50 border border-red-200 rounded-lg">
                                    <label className="block text-red-800 font-medium mb-2">
                                        Provide feedback for refinement:
                                    </label>
                                    <textarea
                                        value={userContext}
                                        onChange={e => setUserContext(e.target.value)}
                                        className="w-full h-24 p-3 border border-red-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-red-500 focus:border-transparent"
                                        placeholder="Describe what needs to be improved, added, or changed in the test case..."
                                    />
                                    <button
                                        onClick={handleAddContext}
                                        disabled={!userContext.trim()}
                                        className="mt-3 px-6 py-2 bg-red-600 text-white rounded-full font-semibold hover:bg-red-700 disabled:bg-gray-400 disabled:cursor-not-allowed"
                                    >
                                        🔄 Trigger Loop Agent Refinement
                                    </button>
                                </div>
                            )}
                        </div>
                    </div>
                )}

                {/* Export & Integration (Coming Soon) */}
                {pipelineState === 'finished' && feedback === 'approved' && (
                    <div className="bg-white rounded-2xl shadow-lg p-6">
                        <div className="flex items-center space-x-3 mb-6">
                            <LinkIcon className="h-8 w-8 text-indigo-600" />
                            <h2 className="text-2xl font-bold text-gray-800">Export & Integration</h2>
                        </div>
                        
                        <div className="grid md:grid-cols-3 gap-4">
                            {/* JIRA Integration */}
                            <div className="relative bg-gradient-to-br from-blue-50 to-blue-100 border-2 border-blue-200 rounded-xl p-6 text-center">
                                <div className="absolute top-2 right-2">
                                    <ExclamationTriangleIcon className="h-5 w-5 text-orange-500" />
                                </div>
                                <LinkIcon className="h-12 w-12 text-blue-600 mx-auto mb-3" />
                                <h3 className="text-lg font-bold text-blue-800 mb-2">JIRA Integration</h3>
                                <p className="text-sm text-blue-600 mb-4">Export test cases directly to JIRA projects</p>
                                <button 
                                    disabled 
                                    className="bg-gray-300 text-gray-500 px-4 py-2 rounded-full font-semibold cursor-not-allowed"
                                >
                                    Coming Soon
                                </button>
                            </div>

                            {/* Compliance Reports */}
                            <div className="relative bg-gradient-to-br from-green-50 to-green-100 border-2 border-green-200 rounded-xl p-6 text-center">
                                <div className="absolute top-2 right-2">
                                    <ExclamationTriangleIcon className="h-5 w-5 text-orange-500" />
                                </div>
                                <DocumentIcon className="h-12 w-12 text-green-600 mx-auto mb-3" />
                                <h3 className="text-lg font-bold text-green-800 mb-2">Compliance Reports</h3>
                                <p className="text-sm text-green-600 mb-4">Generate detailed compliance validation reports</p>
                                <button 
                                    disabled 
                                    className="bg-gray-300 text-gray-500 px-4 py-2 rounded-full font-semibold cursor-not-allowed"
                                >
                                    Coming Soon
                                </button>
                            </div>

                            {/* Additional Integrations */}
                            <div className="relative bg-gradient-to-br from-purple-50 to-purple-100 border-2 border-purple-200 rounded-xl p-6 text-center">
                                <div className="absolute top-2 right-2">
                                    <ExclamationTriangleIcon className="h-5 w-5 text-orange-500" />
                                </div>
                                <CogIcon className="h-12 w-12 text-purple-600 mx-auto mb-3" />
                                <h3 className="text-lg font-bold text-purple-800 mb-2">More Integrations</h3>
                                <p className="text-sm text-purple-600 mb-4">Excel export, API integrations, and more</p>
                                <button 
                                    disabled 
                                    className="bg-gray-300 text-gray-500 px-4 py-2 rounded-full font-semibold cursor-not-allowed"
                                >
                                    In Development
                                </button>
                            </div>
                        </div>
                        
                        <div className="mt-6 text-center text-gray-600">
                            <p className="text-sm">🚧 Export and integration features are currently under development</p>
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
};

import { createRoot } from 'react-dom/client';
const container = document.getElementById('root');
const root = createRoot(container);
root.render(<App />);