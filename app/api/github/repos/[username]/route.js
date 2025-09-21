import { NextResponse } from 'next/server';

/**
 * @swagger
 * /api/github/repos/{username}:
 *   get:
 *     summary: Fetches public repositories for a given GitHub username.
 *     description: This endpoint retrieves a list of public repositories from the GitHub API for the specified user. It requires a GITHUB_API_TOKEN to be set in the environment variables.
 *     tags: [GitHub]
 *     parameters:
 *       - in: path
 *         name: username
 *         required: true
 *         schema:
 *           type: string
 *         description: The GitHub username to fetch repositories for.
 *     responses:
 *       200:
 *         description: A successful response with the user's repository data.
 *         content:
 *           application/json:
 *             schema:
 *               type: object
 *               properties:
 *                 success:
 *                   type: boolean
 *                   example: true
 *                 data:
 *                   type: array
 *                   items:
 *                     type: object
 *       400:
 *         description: Bad Request - The username parameter is missing or invalid.
 *         content:
 *           application/json:
 *             schema:
 *               $ref: '#/components/schemas/ErrorResponse'
 *       404:
 *         description: Not Found - The specified GitHub user was not found.
 *         content:
 *           application/json:
 *             schema:
 *               $ref: '#/components/schemas/ErrorResponse'
 *       500:
 *         description: Internal Server Error - Could be due to a missing API token or an unexpected issue.
 *         content:
 *           application/json:
 *             schema:
 *               $ref: '#/components/schemas/ErrorResponse'
 * components:
 *   schemas:
 *     ErrorResponse:
 *       type: object
 *       properties:
 *         success:
 *           type: boolean
 *           example: false
 *         error:
 *           type: string
 */
export async function GET(request, { params }) {
  const { username } = params;
  const token = process.env.GITHUB_API_TOKEN;

  // 1. Input Validation
  if (!username || typeof username !== 'string') {
    console.warn(`[API - GitHub] Bad Request: Username is missing or invalid.`);
    return NextResponse.json(
      { success: false, error: 'Username is required and must be a string.' },
      { status: 400 }
    );
  }

  // 2. Security: Check for environment variable
  if (!token) {
    console.error("[API - GitHub] CRITICAL: GITHUB_API_TOKEN is not configured in .env.local.");
    return NextResponse.json(
      { success: false, error: 'Server configuration error: API token is missing.' },
      { status: 500 }
    );
  }

  console.log(`[API - GitHub] Fetching repositories for user: ${username}`);

  const githubApiUrl = `https://api.github.com/users/${username}/repos?sort=updated&direction=desc&per_page=100`;
  const headers = {
    // Use 'Bearer' as it is the standard for token authentication
    'Authorization': `Bearer ${token}`,
    'Accept': 'application/vnd.github.v3+json',
    // Best practice to specify the API version
    'X-GitHub-Api-Version': '2022-11-28'
  };

  try {
    // 3. API Call with Performance Optimization (Caching)
    const response = await fetch(githubApiUrl, {
      headers,
      // Revalidate the data every hour to avoid hitting rate limits and improve performance
      next: { revalidate: 3600 }
    });

    // 4. Error Handling for API response
    if (!response.ok) {
      const errorBody = await response.json().catch(() => ({ message: response.statusText }));
      console.error(`[API - GitHub] GitHub API error for user '${username}': ${response.status}`, errorBody);

      if (response.status === 404) {
        return NextResponse.json(
          { success: false, error: `GitHub user '${username}' not found.` },
          { status: 404 }
        );
      }
      
      return NextResponse.json(
        { success: false, error: `Failed to fetch data from GitHub: ${errorBody.message}` },
        { status: response.status }
      );
    }

    const repos = await response.json();
    console.log(`[API - GitHub] Successfully fetched ${repos.length} repositories for ${username}.`);

    // 5. Data Sanitization: Select and format data to expose only what's needed by the frontend
    const sanitizedData = repos.map(repo => ({
      id: repo.id,
      name: repo.name,
      full_name: repo.full_name,
      html_url: repo.html_url,
      description: repo.description,
      stargazers_count: repo.stargazers_count,
      watchers_count: repo.watchers_count,
      forks_count: repo.forks_count,
      open_issues_count: repo.open_issues_count,
      language: repo.language,
      license: repo.license ? repo.license.name : null,
      created_at: repo.created_at,
      updated_at: repo.updated_at,
      pushed_at: repo.pushed_at,
      homepage: repo.homepage,
      topics: repo.topics || [],
    }));

    // 6. Success Response
    return NextResponse.json({ success: true, data: sanitizedData });

  } catch (error) {
    // 7. Catch-all for network or unexpected errors
    console.error(`[API - GitHub] An unexpected error occurred for user '${username}':`, error);
    return NextResponse.json(
      { success: false, error: 'An unexpected server error occurred.' },
      { status: 500 }
    );
  }
}