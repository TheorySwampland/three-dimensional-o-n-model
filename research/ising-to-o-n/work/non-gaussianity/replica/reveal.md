# 固定任意边集的角计数及实横场后只须估计一枚混合腿

**研究推导，待复核。** 取任一有限连通零场铁磁球面图，固定有限整数 $N\ge2$，$z=X+\mathrm iY$，$u$ 为垂直于该平面的其余坐标。顶点半径严格正，边集上 $J_e>0$。在任意边集 $D$ 上保留[实横场与角副本](../plateau/seamfield.md#平面副本与实高斯变量)的全部资料。允许 $D$ 为所有出盒边、全部外部边或其并。每条边有一对定向角计数与一枚 $N-2$ 维实高斯变量。这里未将横色也改成逐色高温计数。

除固定平衡的正负平面标签背景外，再固定两枚正平面标签。所有指定标签可用非负非零窗。记 $\mathcal K(F,G)$ 为加两枚反号窗 $\bar z_F,\bar z_G$ 后对上述资料所得的正测度，除以共同的原图真空配分。特别地，
$$
           \|\mathcal K(F,G)\|=\langle \mathcal P\,\bar z_F\bar z_G\rangle ,
$$
其中 $\mathcal P$ 包含背景及两枚多出的正号标签，测度范数取总变差。两枚待比较的窗 $f,U$ 非负非零。记
$$
        \alpha=\mathcal K(f,f),\qquad
        \beta=\mathcal K(f,U),\qquad
        \gamma=\mathcal K(U,U),\qquad R_0=\|\beta\|/\|\alpha\|.
$$

## 结论

有
$$
    \boxed{\qquad
         \|(\gamma-\alpha)_+\|
                     \le 2\max(8,R_0)\|\beta-\alpha\|.
             \qquad}                                                \tag{1}
$$
当两份纯表的总量相同，(1) 右侧乘二即为整个差的总变差上界。对任意 $p>2$，另有
$$
    \boxed{\qquad
        \|\gamma/\alpha\|_{L^{p/2}(\alpha)}
                 \le C_p\|\beta/\alpha\|_{L^p(\alpha)}^2 .
            \qquad}                                                 \tag{2}
$$
若 $\beta$ 不对 $\alpha$ 绝对连续，右侧记为无穷。有限时 (2) 包括 $\gamma\ll\alpha$ 的断言。所有常数与边集大小无关。对[两条同号真前缀](stoplaw.md)的三份测度也有 (2)。

式 (2) 并不自动给相对于纯表总量的估计。例如 $\|\beta\|\asymp\|\alpha\|$ 而 $\|\gamma\|=o(\|\alpha\|)$ 时，尚须解释如何在右侧保留该小因子。

## 连续揭示的正测度

对各条 $e=ij\in D$，取独立标准布朗运动 $B_e(t)$ 及两个独立的速率为 $J_e/2$ 的 Poisson 过程 $n_e^\pm(t)$，$0\le t\le1$。各边独立。以它们的概率律为参考。在积分的被积函数中把此边的指数作用换为
$$
 \begin{aligned}
 &e^{(1-t)J_e s_i\cdot s_j}
   \exp\!\left(
       \sqrt{J_e}B_e(t)\cdot(u_i+u_j)
              -\tfrac12 tJ_e(|u_i|^2+|u_j|^2)\right)\\
 &\hspace{18mm}{}\cdot
       e^{tJ_e}(z_i\bar z_j)^{n_e^+(t)}
                    (\bar z_i z_j)^{n_e^-(t)} .
 \end{aligned}                                                      \tag{3}
$$
三份插入积分相对于原图配分的比值分别记为 $a_t,b_t,c_t$。各项非负，因为给定全体横色以后只须作平面角的非负 Fourier 展开。$t<1$ 时原图仍连通且各原边保留正强度，三项都严格正。有限图还给出可积的路径上界，可用固定常数乘各边布朗最大模及计数总数之和的指数。

给定截至 $t$ 的记录，再平均从 $t$ 到 $t+h$ 的增量。布朗部分产生 $e^{hJ_e u_i\cdot u_j}$，两个 Poisson 部分合起来产生
$\exp(hJ_e(z_i\bar z_j+\bar z_i z_j)/2)$，恰补回剩余边的减量。故 $a_t,b_t,c_t$ 为非负鞅。终时只用布朗终值及两计数终值，积分给出的正是上述三份测度。给出整条揭示路径并不增大任两份终值资料的总变差距离，任意密度比的矩也保持。

## 每次新添一对标签时的第二根

在 $t<1$ 记
$$
                  R_t=b_t/a_t,\qquad S_t=c_t/a_t .
$$
逐记录按[平面双荷稳定性](../../continuity/cone-source.md#两个独立荷源及定向作用)，式 (3) 多出的实横场、负半定横作用及固定标签都许可。以 $U+x f$ 作反号源，配平的二次式正规化成
$$
                   x^2+2R_t x+S_t=(x+\mu_1)(x+\mu_2),
                       \qquad \mu_1\ge\mu_2\ge0.
$$
故 $S_t\le R_t^2$，并且 $\mu_1\le2R_t$。

若在 $t$ 有一枚角计数跳跃，保持所有已给资料在跳前的值，先添此次的正号标签。配平式成为三次。按[逐阶交错](../arrival/slab.md#额外一对与根交错)，它的三个根的相反数满足
$$
                   \nu_1\ge\mu_1\ge\nu_2\ge\mu_2\ge\nu_3\ge0 ,
$$
此处 $\mu$ 用跳前值。随后把负源沿本次的负号标签微分一次，所得二次式正比于跳后的配平式。该方向微分的根与原式交错。确实保持已有正腿不动，由总荷只剩反号源的三次齐次稳定多项式。代入 $U+x f+y\delta_j$ 后对 $y$ 在零点取对数导数，沿 $x$ 的上半平面虚部非正，故约掉共根后仅有一阶实极点、留数非负。两个次数差一，给出交错。于是跳后第二根的相反数至多 $\nu_2$，所以
$$
          \boxed{\qquad S_t\le 4R_{t-} R_t .\qquad}                 \tag{4}
$$
不同边及不同方向几乎处处不会同时跳跃。

## 首次越界

暂在 $\sigma<1$ 截断，$\alpha_\sigma,\beta_\sigma,\gamma_\sigma$ 为截至 $\sigma$ 的三份测度。$R,S$ 是后两份相对第一份的密度鞅。记 $R^*=\sup_{t\le\sigma}R_t$。若 $l\ge R_0$，在 $R$ 首次达到或超过 $l$ 时停，则连续抵达给 $S\le lR$，跳跃抵达给 $S\le4lR$。所以对达到事件 $E_l$，
$$
           \gamma_\sigma(E_l)\le 4 l\,\beta_\sigma(E_l).             \tag{5}
$$
可将 $l$ 先取小于目标高度的任意近值再上推，以消除左极限处恰好等于目标高度的情形。鞅在固定 $\sigma$ 以内均是可积终值的条件期望，故可用停时恒等式。对真前缀，同一证明用[混合正端](stoplaw.md#跳跃时混合相邻的活动端)的计算，在首次跳越 $l$ 时取
$t=l C_i(f,f)/C_j(f,U)$，得到 $C_j(U,U)\le4l C_j(f,U)$，故 (5) 也成立。

取 $l=2$，若 $R_0\le2$ 则在达到事件上
$$
               \gamma_\sigma(E_2)\le 8\beta_\sigma(E_2)
                        \le16(\beta_\sigma-\alpha_\sigma)(E_2).
$$
第二步用停时 $R\ge2$。补集上的终值由 $S_\sigma\le R_\sigma^2$ 给出 $(S_\sigma-1)_+\le3(R_\sigma-1)_+$，得到 (1)。若 $R_0>2$，直接用初始总量 $\|\gamma\|\le R_0\|\beta\|$。

为证 (2)，置 $h=p/2>1$。由于 $S_\sigma>l^2$ 必有 $R^*\ge l$，用 (5) 得
$$
 \begin{aligned}
    \int S_\sigma^h\,d\alpha_\sigma
       &= 2(h-1)\int_0^\infty
               l^{2h-3}\gamma_\sigma\{S_\sigma>l^2\}\,dl\\
       &\le R_0^{2h-2}\|\gamma\|
            +8(h-1)\int_{R_0}^{\infty}
                        l^{2h-2}\beta_\sigma\{R^*\ge l\}\,dl\\
       &\le R_0^{2h}\|\alpha\|+
             \frac{8(h-1)}{2h-1}
                  \int R_\sigma(R^*)^{2h-1}\,d\alpha_\sigma .
 \end{aligned}
$$
末项由 Hölder 和 Doob 的 $p$ 阶极大不等式至多为 $C_p\int R_\sigma^p\,d\alpha_\sigma$，第一项也有同一上界。由此即得 (2) 的截断版。

令 $\sigma\uparrow1$，(3) 中的三个终值密度在参考测度下均一次收敛，故 (1) 直接成立。若 (2) 右侧有限，截断后的右侧由条件 Jensen 不增。对任一有界终值测试 $H$，以参考概率下截至 $\sigma$ 的条件期望逼近，极限在三份测度下均成立。对截断版用对偶，即得终时的 (2)，包括绝对连续性。
