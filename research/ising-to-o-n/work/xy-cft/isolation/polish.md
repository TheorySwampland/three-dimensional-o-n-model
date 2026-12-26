# 任意二阶内端的预测只有任意高幂的粗糙余量

**研究推导，待复核。** 固定三维自由 XY 的非高斯共形候选，$1<2\Delta<3/2$，有[标准柱曲率](../../os/vector/twist.md)一致上界。沿用[满球报告](filled.md#结论)的定义。目标是在任一固定高矩里近似内端测试的条件期望，而误差只测普通二阶。这样做可把平均总变差的增益用于事先指定的稀有内端测试。

## 结论

取自然尺度为一，$0<s<1/8$，
$$
      \mathscr W=\sigma(\Phi|_{B_1^c},W),\qquad W_i=\Phi(h_i)+\xi_i,
           \qquad \alpha=3/2-\Delta .
$$
仍取半径 $d$、上界 $Cd^{-3/2}$、有界重叠的窗。令 $F$ 为 $B_s$ 内真磁场的任意二阶函数，可读额外的私有噪声及高表噪声 $\zeta$。$(\xi,\zeta)$ 是两组联合标准高斯，独立于真场。相关矩阵 $D=\mathbb E[\xi\zeta^*]$ 满足
$$
              \|D\|\le C s^\alpha,\qquad
               D_{i,\cdot}=0\ \text{若}\ |x_i|\ge1/2 .
$$
若用共同噪声，取 $d\le s$。若不共用则无此限制。对任何固定 $N>0$ 和 $2<p<\infty$，
$$
   \boxed{\qquad
          \mathbb E[F\mid\mathscr W]=V+R,\quad
                \|V\|_p\le C_{p,N}\|F\|_2,\quad
                \|R\|_2\le C_{p,N}s^N\|F\|_2 .
          \qquad}                                                  \tag{1}
$$
$V,R$ 可取为 $\mathscr W$ 的函数。对任意子资料仍成立，直接投影即可。常数可随 $N,p$ 增长，不声称精确的二阶到高阶超收缩。

## 高斯次数与放大精度

取 $\|F\|_2=1$，先令 $F$ 有界，并将其余私有噪声平均掉。取 $J\ge1$ 使 $\alpha J/2>N$。只需 $s$ 充分小，否则直接取 $V=0$。无共用噪声时如有必要将整表细分至 $d\le s$，然后再让[外侧细分](rim.md#设置)的 $b\downarrow0$。以 $\mathscr V$ 表真外部及已细分的外侧，$I$ 是未换的内侧。仍以 $h$ 表内侧相对标准高斯 $\gamma$ 的条件密度，$m_i=\Phi(h_i)$。

先给定真场与 $\xi$。将 $F$ 按 $\zeta$ 的 Hermite 次数展开。次数至少 $J$ 者，条件期望的二阶范数至多 $\|D\|^J\le C_J s^{\alpha J}$。每个次数 $0\le k<J$ 给出
$$
                 \frac1{\sqrt{k!}} F_k(\Phi):\operatorname{He}_k(\xi_I),
               \qquad \|F_k\|_{L^2(\operatorname{Sym}^k)}\le1 .
$$
$\operatorname{He}_k$ 是由 $e^{y\cdot z-|z|^2/2}$ 在 $z=0$ 的 $k$ 次导数定义的 Hermite 张量。$F_k$ 仍有界，因把每个真场值固定后，上式的二阶范数至多 $\|F\|_\infty$。这里仅用相关矩阵的奇异值分解和正交性。

对每个 $k$，定义给定 $\mathscr V$ 时的放大分子
$$
      L(y)=\mathbb E[F_k\, e^{\sqrt A\,y\cdot m-A|m|^2/2}
                                                \mid\mathscr V] ,
$$
$A$ 为只依赖 $p$ 的充分大常数。原次数项的预测值为下列分子除以 $h$ 再代入 $W_I$，
$$
                 \frac1{\sqrt{k!}}\delta_\gamma^k T_{1/\sqrt A} L .
                                                                    \tag{2}
$$
$T$ 为高斯平均，$\delta_\gamma$ 以 $(y_i-\partial_i)$ 逐槽缩并。(2) 由对指数核逐次施加 $(y_i-\partial_i)$ 得到。

对任一张量值 $Q$，以 $\|\cdot\|_\gamma$ 表其在 $\gamma$ 下的二阶范数。按[一次噪声项](even.md#噪声的一次项)的同一证明，在次数 $n$ 块上 $\delta_\gamma^k$ 范数至多 $\sqrt{(n+k)!/n!}$，先留 $T_{1/2}$ 吸收，再把剩余高斯平均换到 $\delta_\gamma^k$ 外面，按超收缩得 (2) 对 $Q$ 的 $L^{2p}(\gamma)$ 范数至多 $C_{k,p}\|Q\|_\gamma$。取 $A\ge 4(2p-1)$ 即可。由[反超收缩](channel.md#从一份表再加噪)及 Hölder，存在 $H\ge1$，是整内侧表某个固定放大精度下条件密度二阶矩的固定幂，使
$$
      \left\|\frac{\delta_\gamma^k T_{1/\sqrt A} Q}{h}
                          \right\|_{u,h\,d\gamma}
          \le C_{k,p} H(\mathscr V)\|Q\|_\gamma ,
                            \qquad u=2,p .                          \tag{3}
$$
因此目标是把 $L$ 拆为两部分，使 $H\|Q\|_\gamma$ 依次有一致 $p$ 阶范数及 $O(s^N)$ 的二阶范数。

## 一定存在的空环

置
$$
   r_0=8s,\qquad r_{j+1}=s^{-1/(3J)}r_j\quad(0\le j<J).
$$
所以 $r_J=8s^{2/3}$。令 $s$ 足够小，使 $r_J\le1/8$，各相邻比至少 $64$。在 $L$ 的 Hermite 展开中，中心半径小于 $r_J$ 的坐标若总次数至少 $J$，先在这些坐标将信号额外放大 $r_J^{-\alpha}$，再用高斯平均撤回。对该正交投影 $Q_{\rm tail}$ 得
$$
        \|Q_{\rm tail}\|_\gamma
          \le r_J^{\alpha J} K_*^{1/4}
                          \mathbb E[|F_k|^2\mid\mathscr V]^{1/2}.
$$
此处 $K_*$ 为刚才两种精度各加倍后的条件密度二阶矩，末步是[两份条件副本](filled.md#每一壳上的两个因子)及 Cauchy。按[内端平方倾斜](rim.md#设置)即得
$$
         \limsup_{b\downarrow0}\big\|H\|Q_{\rm tail}\|_\gamma\big\|_2
                                        \le C_{J,p} r_J^{\alpha J}
                                        \le C_{J,p}s^N .
$$

余下的每个 Hermite 单项式在 $J$ 个互不相交壳 $[r_j,r_{j+1})$ 中至少有一个壳完全没有出现。按首个这样的壳分组，再按半径小于 $r_j$ 的坐标总次数 $l<J$ 分组。总共不超过 $J^2$ 组。对每组，记 $r=r_j$，$t=r_{j+1}$。先只要求该壳为空且内区次数恰为 $l$，最后用正交投影恢复组内的其它要求，$\gamma$ 下二阶范数不增加。

以 $y_-$ 表中心半径小于 $r$ 的坐标，$m_+$、$y_+$ 表中心半径至少 $t$ 的内侧坐标。令 $M=r^{-\alpha}m_-$。上述未作最后投影的分子精确为
$$
       \frac{(\sqrt A\,r^\alpha)^l}{l!}
          \operatorname{He}_l(y_-):
           \mathbb E\!\left[
                 U e^{\sqrt A\,y_+\cdot m_+-A|m_+|^2/2}
                                    \,\middle|\,\mathscr V\right],
       \quad
       U=\mathbb E[F_k\otimes M^{\otimes l}\mid\Phi|_{B_{t/2}^c}] .
                                                                    \tag{4}
$$
因为剩下的所有信号和 $\mathscr V$ 只读这个真外部和独立随机性。(4) 的缩并只作用在最后 $l$ 个张量槽。

## 从空环传给完整实表

对 (4) 的 $U$ 用[磁腿张量 (1)](tensor.md#设置和结论)，取误差幂 $3JN$。把其中 $V,E$ 分别代回 (4)，再作余下的正交投影，记为 $Q(V),Q(E)$。对任一项 $U'$ 用 $y_-$ 的 Hermite 正交和 $y_+$ 的两份条件副本，有
$$
       \|Q(U')\|_\gamma
         \le C_{J,p} K_+^{1/4}
                      \mathbb E[|U'|^2\mid\mathscr V]^{1/2},
$$
$K_+$ 为远坐标放大到 $2A$ 精度的条件密度二阶矩。因 $V$ 有任意固定阶矩，$H,K_+$ 也有任意固定阶的统一上极限，
$$
     \limsup_{b\downarrow0}\big\|H\|Q(V)\|_\gamma\big\|_p\le C_{p,N}.
$$
对 $E$ 用张量估计中的权 $H K_+^{1/4}$，得
$$
     \limsup_{b\downarrow0}\big\|H\|Q(E)\|_\gamma\big\|_2
                  \le C_{p,N}(r/t)^{3JN}= C_{p,N}s^N .
$$
合并全部分组及 (3)，$J$ 固定，故已得所需两项。投影回原表后送 $b$ 趋零，可用两份有界球的弱紧性取极限，和仍为原来所求预测。对一般二阶输入以有界截断再作一次同样的弱极限。对完整白噪声报告则将有限维正交格胞投影递增，预测在二阶收敛，再作弱极限即可。

此证明允许高斯次数固定后任意提高径向截止，但只对 $s$ 充分小的极限有效。特别地，$s$ 取一个与精度无关的固定常数时，没有给出任意精度而高矩费用不增的近似。
