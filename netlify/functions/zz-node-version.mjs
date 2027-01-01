// TEST ONLY, branch claude/firebase-admin-14-test. Never merge.
export default async () => new Response(JSON.stringify({ node: process.version, runtime: process.env.AWS_EXECUTION_ENV || null, requireModule: process.features && process.features.require_module, execArgv: process.execArgv, nodeOptions: process.env.NODE_OPTIONS || null }), { headers: { 'content-type': 'application/json' } });
