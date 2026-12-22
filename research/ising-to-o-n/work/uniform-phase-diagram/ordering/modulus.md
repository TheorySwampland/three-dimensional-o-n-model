# 撤场与变温时磁化的共同连续模

三维最近邻单位球面铁磁，任一固定有限整数 $N\ge1$。取 $J\Subset(0,\infty)$，逆温度 $\beta\in J$。写 $p_\beta(h)$ 为每点体压强，$M_\beta(h)=p_\beta'(h)$ 为齐次正场磁化，$m_\beta=p_\beta'(0+)$。零场可取平移不变态的最大磁化长度，见[压强与磁化](../../continuity/join.md)。下文为研究证明，待复核。

**结论。** 对每个 $0<\gamma<1/12$，有只依赖 $J,N,\gamma$ 的常数，使得
$$
 \boxed{\quad
 \begin{aligned}
     0\le M_\beta(h)-m_\beta &\le C(\log(2/h))^{-\gamma}
                                  &&(0<h\le1),\\
     |m_{\beta'}-m_\beta| &\le C(\log(2/|\beta'-\beta|))^{-\gamma}
                                  &&(\beta,\beta'\in J,\quad 0<|\beta'-\beta|\le1).
 \end{aligned}
 \quad}                                                               \tag{1}
$$
因此第一式在所有 $m_\beta=0$ 的温度给出小场磁化的上界。这里没有假设临界点唯一、磁化随逆温度单调或零场二点可和。有序区内部另有[平方根渐近](../ordered/coefficient.md)及[局部变温界](../ordered/temperature.md)，两者的常数允许依赖磁化下界。

## 一　正场磁化作参数

固定 $\beta,h$，记 $M=M_\beta(h)$，$u=\log(2/h)$。磁化严格为正，例如在偶环面上以奇点自旋为条件，偶点自旋有一致正的单点条件方差，故 $0\le h\le1$ 时每点压强的二阶导数有一致正下界。取任意 $B>8$，下证
$$
     h M_\beta'(h)
         \le C\exp\left(C M^{-4}-c M^B u\right).                      \tag{2}
$$
只须在 $u\ge C_0 M^{-B-4}$ 证明。其它情形可用 $0\le hM_\beta'(h)\le M$，再放大 (2) 中的常数。该不等式由[半平面无零点 (1)](../../continuity/cone-source.md)得到。确实单变量配分为指数型偶整函数，按虚轴零点 $\pm\mathrm i y_k$ 分解为常数乘 $\prod_k(1+h^2/y_k^2)$，故 $M_\Lambda(h)/h$ 不增。Ising 的无零点也可用[半边收缩](../../continuity/road.md#一全格参数与能量)。有限环面压强取在正半平面实轴上为实的对数分支，实部局部一致有上界且正实轴上一致有下界，正规族及实轴体极限给出所有正场导数的收敛。

下文先在边长 $L$ 的偶周期立方体上工作，体积 $V=L^3$，测度记为 $\mu$，$T_i$ 是场轴分量。只在每个固定的 $\beta,h$ 送 $L\to\infty$。将 $T_i=r_i\sigma_i$ 分为振幅与符号，$r_i=|T_i|$。给定其余投影 $z$，$r$ 已知。用 $C^\sigma$ 表示条件符号的截断二点，$m_i=\mu(T_i\mid z)$。$N=1$ 时 $r_i=1$，没有投影。

对每个固定 $p\ge1$，
$$
              \limsup_{L\to\infty}\ \sum_j\|C^\sigma_{ij}\|_p
                               \le \exp(C_p M^{-4}).                 \tag{3}
$$
下面指明[周期投影的证明](../ordered/torus.md#三共享投影的两份符号)中常数的取法。正场下 $\overline T_\Lambda$ 距 $M$ 超过 $\delta$ 的概率至多 $C_{\beta,h,\delta}e^{-c_{\beta,h,\delta} V}$，由正场压强可微及实场小扰动即得。对那里的分散盒并 $U$、$n=|U|$、半径 $r$，故有
$$
       \mu e^{t\sum_U(T_i-M)}
            \le 2\exp(C t^2 r^2 n+|t|\delta n),\qquad |t|\le 4/r^2 .
$$
这里 $L$ 可充分大，依赖 $\beta,h,\delta,r$，因为 $n\le C_r L^{1/4}$。主项常数只用紧区间的高斯支配，$N=1$ 同样成立，见[二值位移](../../continuity/scalar-variance/signal.md#边位移)。

取 $\delta=c_0 M^2$，按[共享环境 (5)–(6)](../../continuity/scalar-variance/projection.md#共享环境的两份符号)取 $t=-c_1 M^2/r^2$ 控制两份符号，$c_0,c_1$ 充分小。得到 $\sum_U T_i T'_i\le0$ 的概率至多 $C e^{-cM^4 n/r^2}$。选 $r=\lceil C_2 M^{-4}\rceil$ 即可吸收分散盒族和子族的计数。余下的振幅坏盒和接通代价同[逐盒接通](../../continuity/scalar-variance/projection.md#小振幅盒与逐盒接通)，给定未揭示的一盒可用概率至少 $e^{-Cr}$。单点条件密度常数对 $0<h\le1$ 一致，$N=1$ 无振幅坏盒。于是距离 $D\ge 2r$ 的平均截断二点至多 $C\exp[-c e^{-Cr}(D/r)^{1/4}]$，用 $0\le C^\sigma\le1$ 后求和即得 (3)。特别地 $N=1$ 有 $h M_\beta'(h)\le h e^{CM^{-4}}$，已经得到 (2)。

## 二　两枚腿都能到达场

以下设 $N\ge2$。取一根横轴 $Y$，一个正格步 $d$，写 $Q_i=T_iT_{i+d}-Y_iY_{i+d}$，$b=\nu_h Q_0$，$\nu_h$ 为正场周期极限。先有
$$
       (N+2)M^4\le (N+2)\nu_h(T_0^2-Y_0^2)\le 6\beta b+h M .        \tag{4}
$$
首式在有限图条件于 $T,Y$ 以外各坐标后用[圆周整数荷 (2)](../../embedding/charge-axis.md#整数电荷的二次幂下界)，半径至多为一，再用 Jensen。为证次式，按[两色副本计数](../ordered/anchor.md#一开链上的边副本)展开正场环面。点 $0$ 的配对数为 $n$，其中 $n_o$ 次访问属于两端为场腿的开链。由[球面份额 (2)](../residual/site.md#一单点矩阵的精确展开)或直接取球面偶矩，闭环独立均匀染色后 $\mu(T_0^2-Y_0^2)=\mathbb E[2n_o/(N+2n)]$。有开链访问时 $n\ge1$。开链每步平均每点计为 $3\beta\mu Q_0$，两枚端腿合计再给一次访问，每点场腿均数为 $h\mu T_0$。这给出 (4)。在所需的 $u\ge C_0 M^{-B-4}$ 区间取 $C_0$ 足够大，则 $b\ge c M^4$。

给定 $z$，用 $M_{ij}$ 表示两枚 $T$ 测试腿各自接场的条件权，定义见[实际场投影](../center/ghost.md)。对固定 $R\ge1$ 及 $i\sim j$，
$$
       \limsup_{L\to\infty}\mu\{M_{ij}<e^{-C R}\}
                         \le C e^{-c M^B R}.                         \tag{5}
$$

先取边长 $R$ 的块 $D$。对任意 $\eta>0$ 和 $0<\epsilon\le1$ 有
$$
  \log\nu_h\exp\left[t\sum_{i\in D}(Q_i-b)\right]
       \le \epsilon |t|\, |D|
                 + C_\eta\epsilon^{-\eta} t^2 |D|^2/R .              \tag{6}
$$
沿[块与全图之差 (7)](../ordered/torus.md#二块与全图之差)扩大到全环面，用 $Q_i-\overline Q_\Lambda$。其中每轮第 $k$ 个 Taylor 项的二次常数平方根至多 $C^{k+1}$，一致范数至多 $C^{k+1}/k!$。故将第 $l$ 轮的一致误差取为 $c\epsilon/(l+1)^2$ 所需的截断次数可取
$$
 k_l\le C_3+C_4\frac{v_l}{\log(2+v_l)},\qquad
 v_l=\log(2/\epsilon)+2\log(l+2).
$$
于是该轮二次常数平方根至多 $C_\eta\epsilon^{-\eta/2}2^{l/8}$。再乘该轮单位流的二范数 $C(2^l R)^{-1/2}$ 后对轮次求和，得有限图版本。全图均值 $\overline Q_\Lambda$ 依概率趋于 $b$，因为[正场平移不变态唯一](../../continuity/face.md)，每个平移经验律聚点几乎必然平移不变且满足正场 Gibbs 条件（对固定局部更新差的平移平均用二阶矩）。固定 $t,R$ 送 $L\to\infty$ 得 (6)。

令 $O_D$ 数 $D$ 内沿 $d$ 发出的边上所有开链副本。按[开链上的边副本 (2)–(3)](../ordered/anchor.md#一开链上的边副本)交换闭环的 $T,Y$ 色，$s\in(0,1]$ 时
$$
       \Pr(O_D=0)
              \le 2\exp(C s^2|D|)\,
                      \mu\exp\left(-\beta s\sum_D Q_i\right).
$$
在 (6) 用 $\epsilon=b/2$，选 $s=c_\eta b^{1+\eta}/R^2$，取 $4(2+\eta)=B$，得左端上极限至多 $C e^{-c M^B R}$。由条件 Markov，找不到满足 $M_{kl}\ge(2\beta |D|)^{-1}$ 的候选边 $kl$ 的概率至多为上述概率的两倍。按[移动两个端头](../ordered/anchor.md#二把两个端头移回所求的边)把腿移到指定边。所用单点负矩及触路副本数的指数尾对 $\beta\in J,\ h\le1$ 一致，代价为因子 $e^{-CR}$ 及例外概率 $C e^{-cR}$。取块包含所求边的起点、正方向相同，便得 (5)。

## 三　块常数的代价

取 $R=\lfloor c_2 u\rfloor$，$c_2>0$ 足够小，使 (5) 给出小于 $h^{1/4}$ 的边权的例外上界 $C e^{-c_3 M^B u}$。令
$$
              \ell=\left\lfloor\exp(a M^B u)\right\rfloor
$$
其中 $0<a<\min(c_3/6,1/8)$。按[纵向响应第三节](../ordered/longitudinal.md#三用边上的项控制块内差)分块，在每个好块 $D'$ 要求 $|D'|^{-1}\sum_{i\in D'} m_i\ge M/2$，且块内各边的 $M_{ij}\ge h^{1/4}$。每块坏概率的上极限至多
$$
          \delta_h=C e^{-c M^2\ell}+C\ell^3 e^{-c_3 M^B u}.
$$
第一项由环面位移及条件 Jensen 直接给出，取体极限时全图均值趋于 $M$，固定块指数矩可传极限。

说明该证明其余常数的依赖。写 $F=\sum_i m_i$，$b_i=m_i\partial_{z_i} F=c_i z_i$。由 (3) 在 $p=1,4$ 的界及[径向导数 (3)](../ordered/longitudinal.md#一隐去纵向符号)，平均条件方差除以 $V$、$\|c_i\|_4$ 和 $\||b_i|/\sqrt{m_i}\|_4$ 的上极限均至多 $e^{CM^{-4}}$。横向符号的 Cauchy 估计给块内 $b_i$ 平均的二阶矩至多 $e^{CM^{-4}}\ell^{-1/2}$。用[平方恒等式 (5)](../ordered/longitudinal.md#三用边上的项控制块内差)的质量项估计好块常数方向及坏块，用边项估计好块内的起伏。好块总权的下界只在加权均值的 Cauchy 与块内 Poincaré 两步引入 $M^{-1}$ 的固定幂，均可计入同一指数。于是
$$
     h M_\beta'(h)
       \le e^{CM^{-4}}
               \left(h+\ell^{-1/2}+h^{3/4}\ell^2+\sqrt{\delta_h}\right).
$$
因 $M^Bu\ge C_0 M^{-4}$，有 $M^2\ell\ge c M^B u$，这就证明了 (2)。

## 四　从一个场强向下积分

置 $\gamma=1/(B+4)$。若 $M\le K u^{-\gamma}$，则第一式已成。否则在 $0<t\le h$ 上，只要 $M_\beta(t)\ge M/2$，就有
$$
        t M_\beta'(t)\le C\exp[-c M^B\log(2/t)] ,
$$
取 $K$ 足够大即可吸收 (2) 的正项。这一界除以 $t$ 后在 $(0,h]$ 上积分至多为
$$
         C M^{-B}e^{-c M^B u}\le C' e^{-c' u^{4/(B+4)}} .
$$
对充分大的 $u$，结果小于 $M/2$，因此不能有第一次降到 $M/2$ 的正场。可一直积分至零，得 (1) 首式。小的 $u$ 调整常数。

最后 $[p_\beta(h)-p_\beta(0)]/h$ 夹在 $m_\beta$ 与 $M_\beta(h)$ 之间。每点压强对逆温度的 Lipschitz 常数至多为三，在两温度取 $h=\sqrt{|\beta'-\beta|}$，即得次式。
