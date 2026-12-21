# 上指数超过三半时，单臂必须在纯接触台阶的后部下降

**研究稿，待复核。** 采用[乘积纪录](product.md)的三维临界自由 XY、W 和 $p_+$。这里要定位另一些尺度，刻意离开可直接使用完整磁链的非接触纪录。记
$$
   R_i=2^i,\quad a_r=X_r/r^3,\quad h_i=R_i^{3/2}g_{R_i},\quad
   u_i=t_{R_i}=P(R_i e_1)/g_{R_i}.
$$
$P$ 是普通无限单臂的一访概率。$\log$ 取底二。

## 结论

若 $p_+>3/2$，则有 $\eta,c>0$ 和一列区间 $[s,t]$，$d=t-s\to\infty$，另有 $\epsilon\downarrow0$，满足
$$
 \begin{gathered}
   d=o(s),\qquad h_i\ge 2^{ci}\quad(s\le i\le t),\\
   g_{R_i}<\epsilon a_{R_i}\quad(s<i<t),\qquad
   g_{R_t}\ge\epsilon a_{R_t},\qquad |\log\epsilon|=o(d),\\
  \boxed{\quad
    \sum_{i=s+\lceil\eta d\rceil}^{t-1}
                [\log(u_i/u_{i+1})]_+\ge 2\eta d .
  \quad}                                                            \tag{1}
 \end{gathered}
$$
在和式中可取一个 $j$ 使 $u_{j+1}/u_j\le2^{-\eta}$。任何这样的选列 $R=R_j$ 都有
$$
       \frac{X_{\lfloor vR\rfloor}}{X_R}\longrightarrow1
                         \quad(0<v<\infty),\qquad
       \frac{R^{3/2} g_R}{R^{c}}\ge1 .
                                                                    \tag{2}
$$
即使命名为纯接触的方差归一列，分离点轴值仍有严格的幂次振幅。由[分离单质量的判据](separated.md)，在这些 $R$ 上若对每个固定 $v>0$ 都有
$$
               g_{\lfloor vR\rfloor}/g_R\to e^{m(1-v)}/v
                                \quad\text{某个 }0\le m<\infty ,
$$
就必须在某个固定 $v_0>0$ 有 $b_{\lfloor v_0 R\rfloor}/P(Re_1)$ 无界。同样地，对任意固定 $\lambda>0$，
$$
           \frac{\max_{r\le R}(r/R)^\lambda b_r}{P(Re_1)}
                                  \longrightarrow\infty .           \tag{3}
$$
若该比有界于一条子列，分离单质量判据即在此子列生效。这里没有声称每个接触列都满足 (3)。

## 在大振幅的长缺口中再分段

首先由[高振幅单臂的长步](../thin/density.md#长缺口的成对区间)取一列原始区间 $[a,b]$，$b-a\to\infty$，使
$$
        \log(u_a/u_b)\ge c_0(b-a),\qquad
                 b-a=o(a),\qquad
                      \inf_{a\le i\le b} h_i\ge 2^{c_1 b}.          \tag{4}
$$
说明与所引结论的取法。沿某列 $N$ 有 $2^{-3N/2}X_{R_N}\ge2^{\sigma N}$，取该文舍去短步并保留单臂对数下降至少 $\sigma(b-a)/8$ 的长缺口，随 $N$ 增大缓慢提高短步门槛。两个端点均是 $X_{R_i}/R_i^{5/4}$ 的纪录，其中有一个端点的 $R_i^{3/2}a_{R_i}$ 至少为 $2^{\sigma N/8}$。长步界使 $b-a=o(N)$，因为所引双侧平滑荷二权的正对数为 $o(N)$。由红外上界，$a,b$ 都至少为 $c_\sigma N$。用 $X_{R_b}$ 单调及 $g_{R_b}\asymp a_{R_b}$ 得到下式
$$
  h_i\ge 2^{-3(b-i)/2} h_b
               \gtrsim 2^{\sigma N/8-3(b-a)} .
$$
这给出 (4)，且两端 $g_{R_i}/a_{R_i}$ 有固定正常数下界。

固定充分小的 $\epsilon>0$。把 $[a,b]$ 内所有满足 $g_{R_i}\ge\epsilon a_{R_i}$ 的指标列为节点，包括首尾。只要满足该条件，任意固定倍率的位置比较就成立，常数可依赖 $\epsilon$。故[两种端点的比较 (3)–(4)](arm.md#两种端点)仍可用。对任意两节点 $i<j$，有
$$
            \log(u_i/u_j)\le (j-i)+C_\epsilon ,
$$
若 $j-i\le M$ 且首点充分大，则右边可换为 $C_\epsilon$，与 $M$ 无关。第一式的末端即使不是节点也仍成立。确实在[行列式与二访 (3)](arm.md#两种端点)中，末端取 $\pm R_j e_1$。近壳列和只用早端的 $a_{R_i}$，远端差只用 $g_{R_j-\lfloor R_i/8\rfloor}-g_{R_j}\gtrsim(R_i/R_j)g_{R_j}$，由轴向凸性和单点预测成立。未用 $a_{R_j}$ 代替 $g_{R_j}$。

从首点向前走，每次能在 $M$ 格内走到节点就取其中最远的一个，否则到下一个节点。总步数至多 $2(b-a)/M+2$。取 $M$ 足够大，(4) 的下降量中至少一半还须由长度大于 $M$ 的步承担。于是可选一对相邻节点 $s,t$，跨度 $d>M$，使 $\log(u_s/u_t)\ge c_0 d/2$。按 $\epsilon\downarrow0$ 逐次先取 $M$，要求 $C_\epsilon+|\log\epsilon|=o(M)$，再取足够远的 (4)。对 $j_*=s+\lceil\eta d\rceil$ 用容许非节点末端的第一式，
$$
               \log(u_{j_*}/u_t)
                      \ge c_0 d/2-\eta d-1-C_\epsilon\ge 2\eta d
$$
只要 $\eta>0$ 足够小。证得 (1)。

在 (1) 的后段，每个固定比例的向内尺度都落在原缺口内部。向外即使越过 $t$，由轴值递减及 $X$ 不减，$g_{R_{i+l}}/a_{R_{i+l}}\le 2^{3l} g_{R_i}/a_{R_i}$。所以前后任意固定格数内 $g/a$ 都趋零。因 $X_{2r}-X_r\lesssim r^3 g_r$，得 (2)。未从 (1) 推出下降分散在正比例个单步上。

## 只在同一半径比较

实际上在 $s+\lceil\eta d/2\rceil\le i<t$ 的后段必有以下情形之一。

* 某列 $R=R_i$ 没有任何子列能使全部固定倍率的轴值比按 (1) 后的单质量公式收敛。
* 某列 $R=R_i$ 上 $b_R/P(Re_1)\to\infty$。

证明时同时否定两项。于是后段 $g_{R_i}/g_{R_{i+1}}$ 有一致上界，否则取此比趋于无穷的列即可。所有后段还有 $b_{R_i}\lesssim P(R_i e_1)$。令
$$
             B_i=\log\big(P(R_i e_1)/P(R_{i+1}e_1)\big)\ge0 .
$$
用两个端点的 $u_s/u_t\lesssim_\epsilon 2^d$ 及 $g_{R_s}/g_{R_t}\lesssim\epsilon^{-1}2^{3d}$，有 $\sum_{s\le i<t} B_i\le C d$，其中按前节选择已使对数常数为 $o(d)$。在
$[s+\lceil 3\eta d/4\rceil,s+\lceil\eta d\rceil]$ 中找一个 $k$ 满足
$$
              B_{k-l}\le C_\eta l^2\quad(1\le l\le\eta d/8).
$$
取均匀的 $k$，每个左项的平均至多 $C/\eta$，由 Markov 与 $\sum l^{-2}<\infty$ 即得。

从 $k$ 向后找第一步 $\log(u_j/u_{j+1})\ge\eta$，由 (1) 存在。期间的每个 $B_i$ 至多为 $\eta+\log(g_{R_i}/g_{R_{i+1}})$，故有界。于是每个固定 $l$ 下 $P(R_{j-l}e_1)\lesssim_l P(R_j e_1)$，单调性与同半径比较给出 $b_{\lfloor vR_j\rfloor}\lesssim_v P(R_j e_1)$ 对每个 $v>0$。再取单质量子列，[分离判据](separated.md)与所选下降步矛盾。这里不需要 $B_j$ 本身有界。

## 一个可排除的台阶形状

作为 (1) 的应用，考虑实际格点轴值满足以下附加假设的情形。有正系数及尺度 $c_k,L_k$，$L_k\ge1$，使
$$
             g_r=(1+o(1))\,r^{-1}\sum_k c_k e^{-r/L_k},
       \qquad g_{\lceil L_k\rceil}\gtrsim a_{\lceil L_k\rceil}
                              \quad\text{常数独立于 }k.             \tag{5}
$$
不限制各 $L_k$ 的间距。第二项要求真正出现的每个质量的长度处都没有被过去的接触质量盖住。如果再有 $b_r\lesssim P(re_1)$ 在全部大半径成立，那么 W 蕴含 $p_+\le3/2$。

为证，假设反面，在 (1) 的每个区间取任意 $s+\lceil\eta d/2\rceil\le j<t$，令 $R=R_j$。这些选择同样满足 (2)。只要 $\epsilon$ 足够小，(5) 使每个 $L_k$ 要么至多 $C R_s$，要么至少 $c' R_t$，其中 $c'>0$ 固定。确实从 $\lceil L_k\rceil$ 向下取最近二进时，$g/a$ 至多损失固定倍数，故不能落在内部。并且第二组的 $L_k/R$ 一致趋于无穷，否则违反 (2) 的固定倍率 $g/a\to0$。对所有固定 $v>0$，在 $\lfloor vR\rfloor$ 处的第一组之和（含 $r^{-1}$）至多
$$
            C_v g_{R_s}\exp(-c_v 2^{\eta d/2})=o(g_R).
$$
最后一步用 $g_R\ge g_{R_t}\ge\epsilon a_{R_t}\gtrsim\epsilon 2^{-3d}g_{R_s}$。第二组的指数因子在 $R$ 和 $\lfloor vR\rfloor$ 的比一致趋一，故 $g_{\lfloor vR\rfloor}/g_R\to1/v$。这排除了前节第一项，同半径单臂假设又排除了第二项。故在附加条件下不能有 $p_+>3/2$。这排除了由可见正质量逐级切换、且同半径单臂不弱于二荷的形状。对真实模型还未证明这两项附加条件。

## 用一个二进比检测另一种异常

还能将上面的两种情形改成更直接的检验。若 $p_+>3/2$，则沿满足 (2) 的**某列**，以下至少有一个成立。这里的列不再限于 (1) 中某个特定下降步。

1. $b_R/P(Re_1)\to\infty$。
2. 有常数 $C,\gamma<\infty$ 使
$$
    \liminf_R g_R/g_{2R}>2,\qquad
    \limsup_R g_{\lfloor 2^{-l}R\rfloor}/g_R\le C 2^{\gamma l}
                                      \quad(l=1,2,\ldots).          \tag{6}
$$
   此时 $g_R/g_{2R}$ 也一致有界。沿再抽取列，在 $g_R$ 的格点单位有非零的分离二点极限，不能是无质量的 $1/r$ 核。这里只要求某个有限的向内幂，未给出 $\gamma<2$。

证明采用 $A_i'=\log(g_{R_i}/g_{R_{i+1}})$ 和上一节的 $B_i$，两者非负，在 $[s,t)$ 的和均至多 $C d$。在 $[s+\lceil 3\eta d/4\rceil,s+\lceil\eta d\rceil]$ 中可取 $k$，使
$$
                 \sum_{i=k-l}^{k-1}(A_i'+B_i)\le C_\eta l
                               \quad(1\le l\le k-s).               \tag{7}
$$
这是[单侧最大函数](two.md#两侧最大函数的交叠)的离散情形。把数列变成原函数的相邻增量，超过门槛的终点正是扣去线性项后严格超过历史最小值处。按到下一次最小值的区间计数，例外终点数不超过总和除以门槛。

反设在所有满足 (2) 的列上均不能取到以上任一情形。则在 $[k,t)$ 有
$$
                               A_i'\le 1+o(1)
$$
一致成立。否则固定一个正余量，取超过门槛的首个 $i$。该处满足 (2)，且由 (7) 和 $k$ 至 $i$ 之前各步的上界，所有固定向内跨度的轴值比受同一有限幂控制，即为 (6)。轴向对数凸性还给 $A_i'\le2A_{i-1}'$，故 (6) 的各固定向外倍率均离零，分离紧性由[普通标签的解析图](../../embedding/association/harmonic-array.md#解析图)得到。

为在所选下降步的左侧留有足够长度，在候选区间的左三分之一取满足 (7) 的 $k$，再在右三分之一取满足 (7) 的 $k'$。两个区间均可用同一足够大的 $C_\eta$。于是 $k'-k\to\infty$，且 $k'\le s+\lceil\eta d\rceil$。

从 $k'$ 向后取第一个 $\log(u_j/u_{j+1})\ge\eta$ 的指标。由 (7) 及之前的 $B_i\le\eta+A_i'$，每个固定 $v>0$ 都有 $P(\lfloor v R_j\rfloor e_1)\lesssim_v P(R_j e_1)$。因第一种情形不成立，得到[分离单质量判据的本地腿条件 (2)](separated.md#一个局部判据)。在这批 $j$ 的每个固定向内偏移，$A_i'\le1+o(1)$；在 $j$ 本身也一样。

最后取 $R=R_j$。由上述向内比较及对数凸性取分离二点极限 $G$。向内二进壳的极限至多按 $2^l$ 增长；向外用[逐点尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)，故 $G(x)\lesssim1/|x|_2$。按[分离二点的转角](separated.md#一荷与一枚二荷的分离图)，它是径向的，且有正谱。由[标量质量谱的恢复](../spectrum/charge.md#只用一荷和二荷取得分离核)，$r G(r)$ 为非负测度的 Laplace 变换。这里只用正深度 Fourier 表示及径向性，不在格距极限传递任何可能发散的接触项。因 $G(1)=1$ 且 $G(2)\ge1/2$，这个变换在一与二处取等，测度只支撑在零。故 $G(r)=1/r$，与所选的下降步及[分离单质量判据](separated.md)矛盾。

此检验允许大量台阶。若 $b_r\lesssim P(re_1)$，则仅由最高处的可见正质量切换到更小的无质量尾还不够，必须在方差归一已成纯接触、且分离位置仍有幂次振幅的尺度上，再次出现 (6) 的轴值下降。
