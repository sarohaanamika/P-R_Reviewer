import { Github } from 'lucide-react';

export default function Loading() {
  return (
    <div className="min-h-[calc(100vh-200px)] flex flex-col justify-center items-center bg-base-100 text-base-content">
      <div className="relative flex justify-center items-center">
        <span className="loading loading-infinity w-48 h-48 text-primary opacity-30"></span>
        <div className="absolute flex flex-col items-center">
          <Github className="w-16 h-16 text-primary animate-pulse" />
          <p className="mt-4 text-xl font-semibold text-primary/80">
            Fetching GitHub Data...
          </p>
        </div>
      </div>
    </div>
  );
}