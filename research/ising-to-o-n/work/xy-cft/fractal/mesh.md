# 真二荷单位的次幂下尾与按片筛选

**原格推导，待复核。** 取[普通桥穿壳](transit.md)的三维自由 XY、$\beta_\chi$、非零全格距极限 W 和标准柱曲率界 H。沿用 $\Gamma_s=s^3 b_s$，$\tau=3-D_2$，时间 $T$ 始终在实际单份普通桥上读。准许初始图在指明的壳外任意减弱。

## 一次穿越

取 $A_R=Q_{3R}\setminus Q_{2R}$。端点在两侧，或者两端均在 $Q_{4R}$ 外而只计命中 $Q_R$ 的那些路。后者记作 $E$，前者 $E$ 取全体。有固定 $C_0,c>0$，对
$$
           C_0\sqrt{\log R}\le z\le \log R
$$
成立
$$
 \boxed{\quad
   \int_E \exp(-e^z T_{A_R}/\Gamma_R)d\mu
       +\mu\{E,\ T_{A_R}\le e^{-z}\Gamma_R\}
                 \le C e^{-c z^2}.
       \quad}                                                       \tag{1}
$$
只要求 $A_R$ 完整。其他固定正比例的半径也可用。不同点数不小于时间，故亦有同一下尾。

先证两端在两侧的情形。照[过渡区的推导](transit.md#在一道过渡区先取得任意负幂)，用
$$
    n=\lceil e^{z/4}\rceil,\quad s=\lfloor R/n\rfloor,\quad
    t_*=\frac{n^{-1/2}}{\Gamma_s},\quad
                  F(t)=\int e^{-tT_{A_R}}d\mu .
$$
用 $O(n^3)$ 个半径 $s$ 的格盒覆盖壳的中三分之一带，每路至少命中 $c n$ 盒；任意固定放大倍数的盒均在壳内，重数有界。对 $0<t\le t_*$ 和任意整数 $k\ge2$，有
$$
   F(t)\le
   \frac{C\mathscr L(s)}{n t\Gamma_s} F(t/2)
        + C n^2\mathscr L(s)(Ck)^{Ck} n^{-(k-1)/2},
   \qquad \mathscr L(s)=\exp(C\sqrt{\log(2+s)}).
                                                                    \tag{2}
$$
这里只需在[保护区时间放回](transit.md#将保护区的时间放回)处将固定阶上界换成[带常数的实际步数矩 (3)](../amplitude/relative.md#随阶数的费用)，使用 $G(u,v)+g_s\le 2$。时间至多为步数加一，实色与复单位普通桥只差常数。

增大 $C_0$ 使 $C\mathscr L(s)\le n^{1/8}$。取 $k=\lceil z\rceil$，误差项至多 $C e^{-c z^2}$，因为 $k\log(Ck)=o(z^2)$。在 $t=2^{-j}t_*$、$0\le j\le(\log n)/(8\log 2)$ 时，首项系数至多 $n^{-1/4}$，用 $F(0)\le1$ 迭代得 $F(t_*)\le C e^{-c z^2}$。由 $b_R\le b_s$ 知 $t_*\Gamma_R\le C n^{5/2}\le e^z$。单调性及指数 Markov 给 (1)。

两端均在外时，沿步列切开第一次进入 $Q_{\lfloor3R/2\rfloor}$ 的边，参照[切口恒等式](transit.md#只在首次到达处切开)。任意余图的后续总质量至多一，前段放开首达限制只计该段 $A_R$ 内的时间。每个切口下前段两端已在两侧，使用上段证明，切口数 $O(R^2)$ 由再次增大 $C_0$ 吸收。特别地，(1) 不依赖穿越前在壳外花费了多少时间。

## 同时看相邻两档

以下初始壳完整，取 $s\le R$，$N=R/s$。给定任意 $\delta>0$，只要
$$
                         \log N\ge C_\delta\sqrt{\log R},
                                                                    \tag{3}
$$
在 $E$ 中，除去未归一质量至多 $C_\delta e^{-c_\delta\log^2 N}$ 的部分，有
$$
 \boxed{\qquad
    \text{覆盖路在 }A_R\text{ 中的访问点需要至少 }
                 N^{\tau-\delta}\text{ 座半径 }s\text{ 盒。}
       \qquad}                                                     \tag{4}
$$
取 $\eta=\min(\delta/5,1/8)$，以 $z=\eta\log N$ 用 (1)。对每个中心在 $Q_{5R}$ 的半径 $s$ 盒，取 $k=\lceil\log N\rceil$，由上用的变阶矩，
$$
    \mu\{T_{Q_s}>N^\eta\Gamma_s\}
                   \le (Ck)^{Ck} N^{-k\eta}\le e^{-c_\eta\log^2 N}.
$$
由 (3) 增大其中常数，可按 $O(R^3)$ 个位置取并。由[二荷比例](../pole/exponent.md#结论)有 $\Gamma_R/\Gamma_s\gtrsim_\eta N^{\tau-\eta}$。余路所需的盒数至少为 $N^{-2\eta}\Gamma_R/\Gamma_s$，这就给 (4)。如此得出的好事件在选择覆盖以前即已固定。

## 无放回取片

在[分隔表屏蔽](screen.md#只在入选的小片上加剂量)的两端 $P,Q$ 之间取壳 $A_R$，在两边都留出正比例余地。先用边长 $40s$ 的格网，保留碰到 $A_R$ 的格子，计 $M\asymp N^3$ 格。在每格内部独立均匀取一枚候选点。若两枚候选点最大模距离小于 $10s$，把这两点都移回各自格子中心，所有这样的对同时处理。中心到邻格任意点距离至少 $19s$，故最终点距至少 $10s$。以最终位置为心取半径 $4s$ 的片和同心半径 $s$ 的核心，片距至少 $2s$。在这些片中均匀无放回取 $k$ 片。

只在入选的片中要求 $p_i+u_i/2\ge e^z/\Gamma_s$，其中 $C_0\sqrt{\log s}\le z\le\log s$，其它点可任意加报告。计划在观测前公开。在 (3) 下
$$
 \boxed{\quad
   I(P:Q\mid\mathcal Y)\le C_\delta R^4
        \left(e^{-c_\delta\log^2 N}
                    +e^{-c_\delta k/N^{D_2+\delta}}
                    +k e^{-c z^2}\right).
       \quad}                                                       \tag{5}
$$
在末项也可改用 $s^{-\tau+\epsilon}$ 的剂量和 $k e^{-c s^\theta}$ 的误差。

确实，用 (4) 取 $\delta/2$，余下每条固定路至少经过 $c N^{\tau-\delta/2}$ 个格子，因为每格可用固定数目的半径 $s$ 盒覆盖。在这些格子中取坐标模三相同的一组，至少保留 $1/27$。每格仍以固定正概率使最终核心碰路。先在该格中选定一个访问点，候选点落在其半径 $s$ 内的条件只用本格且概率有固定正下界。再要求所有邻格的候选点离该候选点至少 $10s$，条件概率仍有固定正下界。不同保留格使用的独立随机数互不相交。若最终有 $m$ 个核心命中，漏掉全部命中核心的条件概率至多 $(1-k/M)^m$。对各格取平均，上界为 $e^{-c kN^{\tau-\delta/2}/M}$。已选片中命中核心的费用按 (1) 的两端均在外情形求和得到，强剂量用[首次向内穿越 (3)](screen.md#只在入选的小片上加剂量)。最后按两张分隔表及[真实逐路平均](../../continuity/noisy-path.md#一条带削弱参数的路)求和。

(5) 将单靠拓扑穿过所需的 $N^{2+\delta}$ 片降到真二荷以上。若 $s=R^{\alpha+o(1)}$，$0<\alpha<1$，$k\asymp N^d$，$D_2<d<3$，取小的 $\delta<d-D_2$ 以及 $z=(\log s)^{3/4}$，右边小于任意固定负幂。可以先给每片同一份基础报告，再用[无放回逐片增强](../report/sample.md)研究加强时的终端损失。这里的足够精度仍高于该文已经控制的无量纲增强范围。
