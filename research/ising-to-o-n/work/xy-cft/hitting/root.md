# 单轴终点的根条件比必有长尾

**研究推导，待复核。** 取[第一色固定重块](one.md)的任一共形终点 $q=q_P$。沿用[强规格](../relative/chart.md#固定通道和根条件比)的字母坐标，以 $B_n=[-n,n]^3\cap\mathbb Z^3$，记
$$
       u_n=\log\frac{q(a_0=+\mid a_{B_n\setminus0})}
                        {q(a_0=-\mid a_{B_n\setminus0})},\qquad
       d_n=u_n-u_{n-1}\quad(n\ge1).
$$
记 $u_\infty$ 为给全部其它位的同一对数比，各条件概率都在 $(0,1)$ 的一个固定紧区间内。由[一色整环的下界 (9)](blind.md#只看同一份终点字母)，有常数 $c,C>0$，所有充分大的 $n$ 和 $1\le p\le\infty$ 满足
$$
 \boxed{\quad
 \min\left(\|u_\infty-u_n\|_{L^p(q)},\,
                  \sum_{j=n+1}^{\lceil C n\rceil}\|d_j\|_{L^p(q)}
      \right)
              \ \ge c n^{-3}\exp(-C n^2/p).
        \quad}                                                       \tag{1}
$$
特别地，若根条件比有连续版本，则 $\operatorname{var}_n u_\infty\ge c n^{-3}$。因此[伸缩指数变差空间](../relative/chart.md#固定通道和根条件比)的基点要求已不成立。若取 $p=\infty$，证明只用整环下界和有限字母概率的正下界。有限 $p$ 另用[单轴接线](../risk/wiring.md#外挂自由图)与[全尺度柱曲率](../cofinal/bound.md)。对固定 $p$ 尚未排除指数衰减。

## 切开一个字典序前段

取内立方体 $I$、环 $D$ 和有限外端 $O$，使 $I\cup D\cup O$ 在边长 $C n$ 的格盒内，$I\cup D$ 含 $I$ 的 $n$ 邻域，且
$$
  E\big\|q(a_I,a_O\mid a_D)
               -q(a_I\mid a_D)\otimes q(a_O\mid a_D)\big\|_{\rm TV}
                        \ge c_0 .                                   \tag{2}
$$
这是[有限块上的整环下界](blind.md#只看同一份终点字母)取 $m$ 为 $n$ 的充分大固定倍并舍入。

对 $I$ 的任一字典序前段 $T$ 及任一与之不交的有限位置集 $V$，逐个字母表有
$$
             e^{-C n^2}\le
             \frac{q(a_T,a_V)}{q(a_T)q(a_V)}
                         \le e^{C n^2}.                             \tag{3}
$$
在趋向该终点的原格访问列证明即可。每格胞的核只读该胞真 $X$ 的严格内部，给定自旋后独立抽字母。各真支撑到格胞界有共同的正比例余量。沿 $T$ 的格胞外界切开原图，删去的键端点集记为 $B$。字典序前段是至多三只长方体的并，故涉及的胞面至多 $C n^2$ 片，无论 $V$ 多大。对全部被问的真支撑 $A$，删后图的相对角曲率满足
$$
                   T_{\rm cut}(A,B)\le C n^2 .
$$
确实按[曲率分片 (2)](../../lee/series.md#串联与分片)只分 $B$，每个胞面再分成固定个小片，到 $A$ 的间距至少为片径的五倍。逐片补满局部图，按[标准柱比较](../../os/vector/twist.md#把三维环带压到一个标准柱体)及[柱曲率上界](../cofinal/bound.md)得每片费用有界。$A$ 的任一子集亦然。由[单轴外图改动](../risk/wiring.md#外挂自由图)，联合记录和各边缘由删后图改回原图各付 $e^{\pm C n^2}$。删后两侧独立，这就证明 (3)。原格先取有限自由盒再送全格。最后固定所问格胞数送到终点，只需有限表收敛。

## 在两份条件样本之间改写

略记字母配置为 $x=a_I,y=a_D,z=a_O$。对每份 $y,z$，取
$$
          \mu=q(x\mid y,z),\qquad \nu=q(x\mid y),\qquad
          H(x)=\log\frac{\mu(x)}{\nu(x)} .
$$
给定 $y,z$ 后分别独立取 $x\sim\mu,x'\sim\nu$，则
$$
                   \|\mu-\nu\|_{\rm TV}
                     \le E_{\mu\otimes\nu}|H(x)-H(x')|.
                                                                    \tag{4}
$$
对 $\nu\otimes\nu$ 先用 Jensen 将总变差上盖为 $\tfrac12 E|e^{H(x)}-e^{H(x')}|$，再用 $|e^s-e^t|\le(e^s+e^t)|s-t|$ 及交换对称性。对 (4) 以真实 $y,z$ 平均，左侧就是 (2)。

沿字典序把 $x$ 逐点改成 $x'$。在下一步将改 $i$ 时，已改位置为 $T$。此时新旧拼成的表为 $(x'_T,x_{I\setminus T},y,z)$，其无条件密度相对真实表为
$$
     \frac{q(x'_T\mid y)}{q(x'_T\mid x_{I\setminus T},y,z)}
                       \le e^{C n^2}.                              \tag{5}
$$
用 (3) 两次即可。对任何实柱函数 $W$，在该表上 $E|W|\le e^{C n^2/p}\|W\|_{L^p(q)}$，由密度均值一及 Hölder。此处只比较一次拼表的边缘，不把各次密度相乘。

记 $u_{i,\Lambda}$ 为给定 $\Lambda\setminus\{i\}$ 后的 $i$ 位对数比。改变 $i$ 时 $H$ 的增量绝对值至多为
$$
            |u_{i,I\cup D\cup O}-u_{i,I\cup D}|
$$
在当前拼表上的值。令 $J$ 为 $\lceil C n\rceil$ 或 $\infty$，使两组条件位置都夹在 $i+B_n$ 和 $i+B_J$ 之间。则
$$
    \|u_{i,I\cup D\cup O}-u_{i,I\cup D}\|_{L^p(q)}
                 \le C\|u_J-u_n\|_{L^p(q)} .                       \tag{6}
$$
确实先由对数比取回单点概率。两组条件下的概率都可从最大盒的概率投影得到，最小盒的概率不变。用条件收缩，再由共同正下界换回对数比。由平移不变性常数与 $i$ 无关。

把 (6) 按 (5) 用于 (4)，相加至多 $C n^3$ 步即得 (1)。连续版本存在时，给定 $B_n\setminus0$ 的概率是给全外部的概率在相应柱上平均，故 $\|u_\infty-u_n\|_\infty\le\operatorname{var}_n u_\infty$。即使不取连续版本，(1) 也强迫在 $n<j\le C n$ 的某一档有 $\|d_j\|_{L^{n^2}(q)}\gtrsim n^{-4}$。
