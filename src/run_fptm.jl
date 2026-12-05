# FPTM driver: loads packed-bit datasets written by Python, trains the reference
# FuzzyPatternTM (BooBSD/FuzzyPatternTM, unmodified), selects the epoch on the
# validation split, reports test accuracy at that epoch.
include(joinpath(@__DIR__, "..", "third_party", "FuzzyPatternTM", "src", "FuzzyPatternTM.jl"))
using .FuzzyPatternTM: TMInput, TMClassifier, train!, predict, accuracy, diff_count
using .FuzzyPatternTM
using Random, Printf

function readsplit(prefix)
    hdr = split(readline(prefix * ".hdr"))
    n = parse(Int, hdr[1]); d = parse(Int, hdr[2]); nb = cld(d, 8)
    raw = Vector{UInt8}(undef, n * nb); read!(prefix * ".xbin", raw)
    raw = reshape(raw, nb, n)
    X = Vector{TMInput}(undef, n)
    Threads.@threads for i in 1:n
        bv = BitVector(undef, d)
        @inbounds for j in 1:d
            bv[j] = (raw[(j - 1) >> 3 + 1, i] >> ((j - 1) & 7)) & 0x01 == 0x01
        end
        X[i] = TMInput(bv)
    end
    y = Vector{Int16}(undef, n); read!(prefix * ".ybin", y)
    return X, y
end

function main()
    dir, clauses, T, S, L, LF, epochs, seed, out = ARGS[1], parse(Int, ARGS[2]), parse(Int, ARGS[3]),
        parse(Int, ARGS[4]), parse(Int, ARGS[5]), parse(Int, ARGS[6]), parse(Int, ARGS[7]), parse(Int, ARGS[8]), ARGS[9]
    incl = length(ARGS) >= 10 ? parse(Int, ARGS[10]) : 200
    Random.seed!(seed)
    xtr, ytr = readsplit(joinpath(dir, "train")); xva, yva = readsplit(joinpath(dir, "val")); xte, yte = readsplit(joinpath(dir, "test"))
    bva = FuzzyPatternTM.batches(xva); bte = FuzzyPatternTM.batches(xte)
    tm = TMClassifier{Int16}(clauses, T, S, L=L, LF=LF, states_num=256, include_limit=incl)
    FuzzyPatternTM.initialize!(tm, xtr, ytr)
    best = (-1.0, 0, 0.0, 0, 0.0)  # val, epoch, test, literals, train_time_cum
    besttest = 0.0; ttrain = 0.0
    open(out, "w") do io
        println(io, "epoch,val_acc,test_acc,train_s,test_infer_s,literals")
        for e in 1:epochs
            t = @elapsed train!(tm, xtr, ytr, shuffle=true)
            ttrain += t
            av = accuracy(predict(tm, bva), yva)
            ti = @elapsed (pte = predict(tm, bte))
            at = accuracy(pte, yte)
            lits = diff_count(tm)[1]
            @printf(io, "%d,%.5f,%.5f,%.3f,%.3f,%d\n", e, av, at, t, ti, lits); flush(io)
            if av > best[1]; best = (av, e, at, lits, ttrain)
                pf = eltype(pte) <: AbstractVector ? reduce(vcat, pte) : pte
                open(out * ".pred", "w") do pio; for k in 1:length(pf); println(pio, pf[k], ",", yte[k]); end; end
            end
            besttest = max(besttest, at)
        end
        @printf(io, "#SUMMARY best_val=%.5f epoch=%d test_at_best_val=%.5f literals=%d train_s_to_epoch=%.2f best_test_any_epoch=%.5f d=%d\n",
            best[1], best[2], best[3], best[4], best[5], besttest, length(xtr[1]))
    end
end
main()
