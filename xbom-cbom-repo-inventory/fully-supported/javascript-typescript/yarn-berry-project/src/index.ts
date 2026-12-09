// src/index.ts
import { Command } from 'commander';
import semver from 'semver';
import { z } from 'zod';

const VersionSchema = z.string().refine((val) => semver.valid(val) !== null, {
  message: 'Invalid semver string',
});

const program = new Command();
program
  .name('version-checker')
  .argument('<version>', 'Semantic version to check')
  .action((version) => {
    const parsed = VersionSchema.parse(version);
    console.log(`Valid semver: ${parsed}`);
  });

program.parse();
