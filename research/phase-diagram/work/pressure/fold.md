# 从零场压强的二阶差控制磁化率的起落

**研究推导，待复核。** 三维最近邻单位球面，任意固定有限 $N\ge2$，逆温在给定正紧区间 $J$。写 $p(\beta,h)$ 为沿第一轴加齐次场 $h$ 后的每点体压强，$p(\beta)=p(\beta,0)$，$e=p'$。以 $S$ 记[严格零场偶周期极限](../disorder/thermal.md)的单分量磁化率，在 $\mathcal D_N$ 上取 $S=\infty$。$m=m_*$ 按平移不变态定义。

## 一次跨越

设 $\alpha,\beta\in J$，$\delta=|\beta-\alpha|>0$ 充分小，$s=S(\alpha)<\infty$。定义以 $\beta$ 为中心的零场二阶差
$$
     Q(\beta,\delta)=p(\beta+\delta)+p(\beta-\delta)-2p(\beta).
$$
则有
$$
 \boxed{\begin{aligned}
    S(\beta)\ge 2s\quad &\Longrightarrow\quad s^{-8/3}\le C Q(\beta,3\delta),\\
                              m(\beta)^2&\le C s Q(\beta,\delta).
 \end{aligned}}                                                     \tag{1}
$$
两种温度次序均可。特别在任意 $\beta\in\mathcal D_N$，若该点二阶差商有界，则
$$
                S(\alpha)\ge c_\beta |\beta-\alpha|^{-3/4}
                    \qquad (0<|\beta-\alpha|\le\delta_0).           \tag{2}
$$
相比[无条件距离指数 $6/11$](../disorder/thermal.md#第一项和可和处的邻域)，(2) 改善了这类点上的幂次。$N\le4$ 时可直接用[磁化率一次倒数](../../../ising-to-o-n/work/phase-diagram/reciprocal.md)得到更强的距离界。压强二阶差商几乎处处有界，没有据此断定它在某一指定失效点有界。

令 $P_\gamma(h)=p(\gamma,h)-p(\gamma)$。先给出用到的两个模型输入。

* $S(\alpha)<\infty$ 时，$P_\alpha(h)\le s h^2/2$。这是偶环面上 $M(h)/h$ 递减，先从零场积分再取极限。若 $S(\beta)\ge 2s$，对 $0<h\le c s^{-11/6}$ 则 $P_\beta(h)\ge (7/4)s h^2/2$。事实上由[各分量数的实场微分式 (3)](../disorder/duration.md#从磁化率下降到平均步数)，用 $L\le S_h=M(h)/h$ 并在有限周期盒上积分得到 $S_h^{-11/5}\le S_0^{-11/5}+C h^{6/5}$。送体积极限时只用周期磁化率的收敛或发散。将 $c$ 取小即得。单分量对角 $1/N$ 保证 $s$ 远离零。
* 对零场热导数及 $P_\beta(h)\ge h m(\beta)$，可用[平移不变态的分类与压强右导数](https://hexagonmath.org/pdf/2612.07648v1#page=1)或[周期极限的压强论证](../../../ising-to-o-n/work/continuity/face.md)。零场各平移不变态具有相同近邻点积，故由凸性 $p$ 可微，$e$ 连续不减。这里仅需平移不变态给出压强斜率，对任意边界的 Gibbs 态没有分类假设。

对 $0<\lambda<1$，取 $\gamma=\beta+(1-\lambda)(\beta-\alpha)/\lambda$。在 $(\beta,h)$ 两个变量上同时用压强凸性，得到
$$
   P_\beta(h)-(1-\lambda)P_\alpha(h/(1-\lambda))
     \le (1-\lambda)p(\alpha)+\lambda p(\gamma)-p(\beta).            \tag{3}
$$
取 $\lambda=1/4$，右侧至多 $Q(\beta,3\delta)$，只须减去 $\beta$ 处的支撑直线。取 $h=c s^{-11/6}$，当 $S(\beta)\ge2s$ 时左侧至少 $(7/4-4/3)s h^2/2$，故有第一项。取 $\lambda=1/2$，右侧恰为 $Q(\beta,\delta)/2$，左侧至少 $h m(\beta)-s h^2$，取 $h=m(\beta)/(2s)$ 即得第二项。若 $S(\beta)=\infty$，第一项的半径也可直接用 $\delta$，在实场下界中把 $7/4$ 换成三即可。

## 所有可和间隔的总量

记 $\mathcal I$ 为 $\{S<\infty\}$ 中两端都在 $J\cap\mathcal D_N$ 的连通分支。写 $s_I=\min_{\beta\in I} S(\beta)$。最小值存在，因为 $S^{-11/6}$ 的零扩展[连续](../disorder/slope.md#体极限)。则
$$
     \boxed{\qquad
      \sum_{I\in\mathcal I} s_I^{-4/3}<\infty,\qquad
      \#\{I\in\mathcal I:s_I\le s\}=o(s^{4/3}).
            \qquad}                                                \tag{4}
$$
同一证明同时控制任意不交的两倍升降区间。

给 $J$ 外加固定小邻域得正紧区间 $J'$, 令 $\mu$ 为 $p$ 在 $J'$ 上的二阶导数测度，延拓到全直线时在外侧置零。记
$$
       D(x)=\sup_{r>0}\frac{\mu([x-r,x+r])}{2r},\qquad
       w(x)=1+\sqrt{D(x)} .
$$
有 $|\{x:D(x)>t\}|\le C\mu(J')/t$。确实，在该集合任意紧子集上取有限个满足严格不等式的开区间覆盖，按半径递减依次保留与先前所取区间不交的区间。三倍放大后仍覆盖该紧集，原长之和由总质量控制。故 $w$ 在 $J$ 上可积，且在任意可测集 $B\subset J$ 上 $\int_B w\le |B|+C\sqrt{|B|\mu(J')}$。

若 $\alpha,\beta$ 满足 (1) 的第一项，对于它们之间的每个 $x$ 有
$$
    Q(\beta,3\delta)
        \le 3\delta\,\mu([\beta-3\delta,\beta+3\delta])
        \le 24\delta^2 D(x).
$$
因此
$$
         S(\alpha)^{-4/3}
             \le C\left|\int_\alpha^\beta w(x)\,dx\right| .          \tag{5}
$$
对较大的 $\delta$ 由 $w\ge1$ 及 $S\ge1/N$ 也成立。取 $\alpha$ 为每个 $I$ 的最小值点，取 $\beta$ 为任一端，求和即得 (4) 第一式。第二式对尾部用第一式，固定有限项另计即可。

## 可比的绝对连续函数

令 $f=S^{-4/3}$，在 $\mathcal D_N$ 上置零。在 $J$ 上定义
$$
        F(x)=\inf_{y\in J}\left\{f(y)+C\left|\int_x^y w(u)\,du\right|\right\}
$$
其中 $C$ 取 (5) 的常数。若 $S(y)\ge 2S(x)$ 用 (5)，否则 $f(y)\ge 2^{-4/3}f(x)$。由此
$$
       2^{-4/3} f\le F\le f,\qquad |F(x)-F(y)|\le C\left|\int_x^y w\right|.
$$
所以 $F$ 在 $J$ 上绝对连续，导数属于弱 $L^2$，零集恰为 $J\cap\mathcal D_N$。这里只对 $F$ 得到该导数界。对 $S$ 本身的各层导数见[温度平方积分](layer.md)。

有界二阶差商点只涉及 (2) 的条件。即使每个端点都满足 (2)，(4) 仍容许无限多个深度趋零的间隔。对 $\mathcal D_N$ 内可能存在的无磁化区间，(1) 也没有给出矛盾。
