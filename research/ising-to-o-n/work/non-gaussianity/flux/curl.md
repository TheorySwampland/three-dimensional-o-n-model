# 允许小旋度的分方增压判据

**研究推导，待复核。** 取[小方替换](block.md)的 $L,r,\lambda,C^{[r],0}$ 和[双报告](extra.md)的观测与参数 $-1\le t\le0$。这里 $L$ 指局部边长，$A=L^2$，$\sigma$ 为有限盒的一步真外界。结论只要求小方替换后的一个泛函上界，有幂节省时可直接把幂节省传给体化学势增压。

## 条件

给定 $\sigma,\lambda$，写 $p$ 为本盒的 $Y$ 律。取 $b>0$ 固定。对实向量场 $G$ 考虑两个限制
$$
       \mathbb E_p |G|^2\le1,\qquad
       \mathbb E_p\|\nabla G-(\nabla G)^{\mathsf T}\|_{\rm HS}
                                                 \le L^{-b}.
                                                                   \tag{1}
$$
只须测试光滑紧支向量场，等价地可用有紧支撑、在局部 Sobolev 空间 $W^{1,1}$ 中且满足 (1) 的场。后者由欧氏卷积逼近，再令两条限制的共同放大系数趋于一；固定有限盒时 $p$ 有光滑正密度。

令 $s_0=r^{-1/10},s_1=r^{1/10},u=s/(1+s)$，$Z_s=sY+B_s$。写
$$
     D_{L,r}(\sigma,\lambda,t)=\frac1A\sup_{G\text{ 满足 (1)}}
       \left|\int_{s_0}^{s_1}
          \mathbb E_p\left[
             (J C^{[r],0}(u)):\operatorname{Cov}(G,Y\mid Z_s)\right]
                               \frac{ds}{1+s}\right|^2 .
$$

这里 $\mathbb E_p$ 包含新噪声，$C^{[r],0}(u)$ 后验中用的是 $Z_s/\sqrt{s(1+s)}$。上确界可在可数稠密族上取再容许有理缩放，因泛函对 $L^2(p)$ 连续。给定 $0<\alpha<1$，在每个足够大的二进 $L$ 取 $r\asymp L^\alpha$ 也为二进。若有 $\epsilon>0$ 满足
$$
       \int_{-1}^0 \mathbb E_{\sigma,\lambda}
                    D_{L,r}(\sigma,\lambda,t)\,dt
                         \le C L^{-\epsilon},                        \tag{2}
$$
则体化学势增压满足 $g(\mu)\le C\mu^{2+\epsilon'}$，$\epsilon'>0$。条件 (2) 尚待证明。

## 两次替换

先把 (2) 的积分泛函换成 $G\mapsto\mathbb E_p[JY\cdot G]$，记相应的归一平方上确界为 $D_L$。沿[梯度分解 (3)](heat.md#梯度的同一分解)，试验向量场现在无需恰是梯度，仅在右侧多出一项
$$
                 \frac1{1+s_0}\mathbb E_p[J:\nabla G].
$$
因为给定 $X,Z_s$ 的高斯协方差项乘回 $1+s$ 后正是 $\mathbb E_p[J:\nabla G]$，不再恒零。此项绝对值至多 $C\sqrt A L^{-b}$，由反对称性和 (1)；其余步骤仍只用 $\mathbb E_p|G|^2\le1$。故[真空小方替换](block.md#角速度中的替换)给
$$
    \mathbb E_{\sigma,\lambda} D_L
      \lesssim \mathbb E_{\sigma,\lambda}D_{L,r}
               +L^{-2b}+r^{-\delta/10}+r^{-1/10}\log^6(2L).
                                                                   \tag{3}
$$

再对每份 $p$ 用[低 Fisher 信息的分解](../nullcone/refine.md#有限维引理)，
$$
       p=\int p_z\,d\gamma(z),\qquad
       C_P(p_z)\le L^B,\qquad
       \int I(p_z\mid p)\,d\gamma(z)\le C A L^{-B},
$$
其中 $B>2+2b$ 固定。用[旋转速度](../nullcone/speed.md#结论) $T(p_z)$，有
$$
            \int T(p_z)\,d\gamma(z) \le A D_L .                     \tag{4}
$$
事实上令 $F_z$ 从一张有限表的光滑紧支测试中可测地选取，允许再乘有界可测实系数，满足
$\int\mathbb E_{p_z}|\nabla F_z|^2\,d\gamma\le1$。置
$$
       G(y)=\int w_z(y)\nabla F_z(y)\,d\gamma(z),\qquad
                           w_z=dp_z/dp .
$$
由条件 Jensen 有第一条限制。由弱导数的乘积公式，$w_z\nabla^2F_z$ 对旋度无贡献，所以
$$
    \mathbb E_p\|\nabla G-(\nabla G)^{\mathsf T}\|_{\rm HS}
        \le 2\sqrt{\int I(p_z\mid p)d\gamma}
        \le C L^{1-B/2}\le L^{-b}.
$$
平方根密度具有平方可积弱梯度，故 $w_z$ 的一阶弱导数在每个紧集可积；先对有限测试类按 $z$ 积分即得上述分部。于是
$$
       \left|\int\mathbb E_{p_z}[JY\cdot\nabla F_z]\,d\gamma\right|
                               \le\sqrt{A D_L}.
$$

在有限测试表上逐组取接近最优的方向，将各方向按各组梯度平方范数归一，再依该线性泛函在单位方向的值分配系数，正得到 (4) 的有限表版。若系数无界先用截断再取极限，零分母的组填零。递增有限表至可数稠密族即可。

## 回到荷态

在周期横截面按本地边长 $L$ 平铺，各方独立取上述精度，时间参数在 $[-1,0]$ 均匀。以 $A_{\rm tot}$ 为截面总面积。按[条件均值分组](../nullcone/group.md#全层相加)的证明，仍可用 (4)，并且只需时刻与精度的平均。给出这两点的细节。

* 给定表和时刻后，给出每盒的一步真外界及其它方形记录，该盒的记录仍为本页 $p$。其位移范数至多 $C\sqrt A$，维数为 $2NA$，噪声独立。原分组证明中好组的单盒估计、截断与熵尾界逐字适用。用于该单盒估计的真实测试仍是归一化荷态 $u_t$，所有组都可算作好组。
* 给定所有表，[双报告的梯度式](extra.md#保持原键不变)给 $d_t=\int|\nabla u_t|^2p_{\rm tot}$ 在 $[-1,0]$ 的积分不超过 $E_q$。归一因子下界仍为 $e^{-2E_q}$，所以[荷态改权熵](../nullcone/bias.md#割上改权的回拉)和[有限层耦合](../nullcone/local.md#在荷态下读一组固定的真自旋层)一样成立。耦合中只需把每点的高斯噪声改成双份，给定两层后仍是逐点独立。

把每个盒的式子相加，再对时刻、精度同时作 Cauchy，取横截面边长沿 $L$ 的偶倍数趋于无穷。真空的固定窗口全变差收敛可用于有界的单盒截断费用。以 $x$ 为最优化学势下 $q/A_{\rm tot}$ 的任意聚点，得到某固定 $\eta>0$，
$$
   x \ \lesssim\
        L^{1+B/2}\mu x+
        \sqrt{\mu x\left(
             \int_{-1}^0\mathbb E_{\sigma,\lambda} D_L\,dt
                       +e^{-c A}+L^3\mu^\eta\right)}.
$$
这里 $\mu>0$，用 $E_q\le \mu q$ 以及 (4)。在 $\mu\downarrow0$ 时取二进 $L\asymp\mu^{-c_0}$，$c_0>0$ 充分小，使第一项可吸收且 $L^3\mu^\eta$ 为正幂。由 (2)、(3) 及 $g(\mu)\le\mu x$ 得结论。

可用 (1) 的严格小旋度标准直接测试中段。若只知道对真梯度成立，(4) 的历史平均会引入旋度，故还不能按本页取幂尺度。
