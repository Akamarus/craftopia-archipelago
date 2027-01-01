using System.Collections.Generic;

namespace CraftopiaArchipelago
{
    // WorldLevel is zero based. One native transition at a time preserves
    // recipe refreshes and statistics even when several receipts arrive at once.
    internal sealed class EraProgress
    {
        internal int Target { get; private set; }
        internal int Received { get; private set; }
        internal bool Bind(Dictionary<string,object> session, long schema)
        {
            Target = Received = 0;
            bool protocol = session.TryGetValue("era_protocol", out var p);
            bool target = session.TryGetValue("era_target", out var t);
            bool level = session.TryGetValue("era_level", out var l);
            if (schema == 1) return !protocol && !target && !level;
            if (schema != 2 || !(p is long version) || version != 1 ||
                !(t is long max) || max < 1 || max > 5 ||
                !(l is long count) || count < 0 || count > max) return false;
            Target = (int)max;
            Received = (int)count;
            return true;
        }

        internal bool Advance(int current) => current >= 0 && current < Received;
        internal bool Complete(int current) => Target > 0 && current == Target && Received == Target;
    }
}
