# 两条真实链在多项式对数盒上有任意次幂的相对精度

**研究推导，待复核。** 沿用[两动点上盖 (1)](signed.md)、[小组参数](clump.md#固定的幂)和[共同薄外圈](thin.md)。三维临界自由 XY。两条链趋向同一个无非磁三次正底的 $Q$，允许任意磁三次重数。两份字母均由实际原格产生，前后有共同规则。保留到右端的真实深度，深度与 $\mathscr L=\log(e/d)$ 的比趋于无穷。距离为二阶加任意固定多项式权 $a\ge4$，所有用到的时刻均不超过 $d$。

## 结论

存在固定 $\tau_*>0$。给定任意 $M\ge10$，预留充分大的固定倍 $\mathscr L$ 的前后步数后，对半宽 $\lfloor\mathscr L^2\rfloor$ 的表 $B$ 及其任一子表 $D$，
$$
 \boxed{\quad
         (p+q)\left\{\left|\log(p_D/q_D)\right|>d^{\tau_*}\right\}
                                                      \le d^M .
       \quad}                                                       \tag{1}
$$
只要求共同窗口的上盖及真壁余量。窗口倍数可依赖 $M$，$\tau_*$ 不随 $M$ 变。证明只用原格的固定矩和真壁传播，不把任一端当作已知正的不动律。特别两端的互距与它们到基点的距离不需同阶。

## 反号偶的严格面积余量

由[反号偶表的平方 Hellinger 界 (3)](../replica/entropy.md)，有固定 $2<\beta<3$，对每个预定 $1<p_0<\infty$，
$$
          \big\|\mathsf H^2(\mathcal L(X\mid S),\mathcal L(X))\big\|_{p_0}
                         \le C_{p_0}(u/R_0)^\beta .                 \tag{2}
$$
$X$ 是半宽 $u$ 的真角表模去共同反号，$S$ 是半径 $R_0$ 的整壁，$R_0\gg u$。说明严格余量的统一性。先用[半周商互信息 (1)](../risk/flags.md#两端真角的互信息和半周商)选 $2<\beta<\beta_1<\min(4\gamma,3)$。所引证明在位置平均以前保留 $\beta_1$，平均的指数矩亦有效。回到中心时取小 $\xi>0$ 使 $(1-\xi)\beta_1>\beta$，再取空间差分次数 $k>p_0\beta/\xi$，故中心的同一证明给 (2)。该部分只用[标准柱曲率](../column/history.md)，没有使用该文后部的全格距假设。

设 $P$ 为任一侧实际全格律，$\Gamma$ 为半宽 $\lfloor \mathscr L^2\rfloor$ 的字母事件，在共同反号下不变。若 $O$ 只读半宽 $r=\lfloor d^{-y}\rfloor$ 以外的格胞，则
$$
        P(\Gamma\cap O)
            \le 2P(\Gamma)P(O)
                         +C_{p_0}(\mathscr L^2/r)^\beta
                                               P(O)^{1-1/p_0}.       \tag{3}
$$
确实先平均内端私有数，用[内部群](anchor.md#选择有限内部群)的反号等变得到 $X$ 上的 $[0,1]$ 值函数。取 $u=C\mathscr L^2$、$R_0=r/2$ 再各自乘本层原格长度。在给出 $S$ 后内外条件独立，平方根密度三角不等式给 $P(\Gamma\mid S)\le2P(\Gamma)+2\mathsf H^2$。乘外端指标后用 Hölder。$O$ 无须反号偶。以下的正负号事件 $\{\pm g_B>d^\tau\}$ 都有所需不变性，因为两侧概率在同时翻转时各自不变。

## 把外圈的面积消去

取 $0<y<g/100$，再令 $b_*=(\beta-2)y$，选 $0<v<b_*/20$ 作薄外圈的厚度指数。回到[分组参数](clump.md#固定的幂)选 $x\delta<v/10$ 即可。这些选择不依赖 $M$。取固定
$$
                   0<\tau_0<b_*/200,\qquad c_*=b_*/4 .
$$
以下先证 $B_\iota(\tau_0)\le d^{2M}$，记号用[面积估计](area.md)，目标时刻记为 $\iota$。给定 $M$，取固定整数 $m_0>4M/c_*$，再取 $\epsilon>0$ 使 $2m_0\epsilon<\tau_0$。对每步的 $\tau=\tau_0+2j\epsilon$，$0\le j<m_0$，取 $\theta=\tau+\epsilon$。于是
$$
                 B_\iota(\tau)
                  \le d^{c_*}\max_{0\le l\le J} B_{\iota+l}(\tau+2\epsilon)
                                  + d^{3M} .                        \tag{4}
$$
这里 $J=\lceil\log_b(1+2r)\rceil$。所有固定常数均可在 $d$ 足够小时吸收。

逐号用[薄外圈比较 (3)](thin.md#一枚内端的大似然)及 (3)，$\Gamma=\{\pm g_B>d^\tau\},\ O=O_\theta$。第一项含 $C d^{-\tau}P(O_\theta)$ 可吸收。确实由[面积上盖 (1)](area.md#外圈的似然异常只按面积与厚度收费)，共同二阶上盖给
$$
              B_{\iota+l}(\tau+2\epsilon)
                        \le C(1+\mathscr L)^{4a}d^{2-2\tau-4\epsilon},
$$
故 $P(O_\theta)\le d$。在 (3) 第二项取 $p_0$ 充分大使 $4M/p_0<b_*/20$。若 $P(O_\theta)\ge d^{4M}$，则 $P(O_\theta)^{1-1/p_0}\le d^{-b_*/20}P(O_\theta)$。否则只付 $d^{4M-b_*/20}$。于是
$$
  B_\iota(\tau)\le
     C d^{\beta y-\tau-b_*/20}\mathscr L^{2\beta}
                \left(d^{-2y-v-2\theta-2\epsilon}
                    \max_{0\le l\le J}B_{\iota+l}(\tau+2\epsilon)
                                      +d^{4M}\right)+ C d^{5M-\tau}.
$$
主项指数至少为 $b_*-\tau-b_*/20-v-2\theta-2\epsilon>2c_*$，即得 (4)。这里用到了严格高于二的幂，也用到了面积估计里可任小的阈值损失。

将 (4) 迭代 $m_0$ 次，最后以一上盖。所需后续时间仅为 $m_0 J$，每个时刻还要留[镜像消去](absorb.md#结论)用的 $nk$ 前向细化及窗口余量，皆为固定倍 $\mathscr L$。得到 $B_\iota(\tau_0)\le d^{2M}$。对任一子表 $D$，$g_D=E_\mu[g_B\mid D]$，故
$$
     \mu\{|g_D|>d^{\tau_0/2}\}
                         \le 2d^{-\tau_0/2}B_\iota(\tau_0).
$$
用 $\log(p_D/q_D)=2\operatorname{arctanh}g_D$，取 $\tau_*=\tau_0/3$ 即得 (1)。若另加由此表共同生成的私有处理，条件平均的最后一步仍完全相同。
