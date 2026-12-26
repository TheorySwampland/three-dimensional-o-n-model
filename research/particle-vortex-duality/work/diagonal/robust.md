# 周期探针的端面与熵密度稳定性

**研究推导，待复核。** 取[全轴质量](bulk.md) $b$，$r_\pm=P'_\pm(b)$。单盒读数 $F$ 为 $(T,Y)$ 的实有界 Lipschitz 柱函数，各测试光滑且紧支在边长 $D\in d\mathbb N$ 的盒内。记
$$
       \Psi_F(t,s)=P(t)+\lim_{N\to\infty}\lim_{M\to\infty}
               V^{-1}\log\mathbb E^{N,M}_t\exp(s\sum_B F_{N,B}),
                 \qquad V=(dM)^3 ,
$$
其中各盒按[坐标反射复制](tilted.md#结论)，每轴偶数枚盒。定义
$$
      R_{N,M}=-T_N(\mathbf1_{\rm 环面})/(2eV) .
$$

## 结论

任取真实有限格概率 $\mu_{N,M}$，只要求
$$
        V^{-1}\operatorname{Ent}(\mu_{N,M}\mid\mathbb P_b^{N,M})
             \longrightarrow0,\qquad
          \mathbb E_{\mu_{N,M}}R_{N,M}\longrightarrow r_\sigma       \tag{1}
$$
按先热力学、再去格距的极限，允许共同的聚点列。第二条在 $P$ 可微时自动成立。若 $\mu_{N,M}$ 有固定物理周期 $D_0\in d\mathbb N$ 的平移不变性，则局部联合律必趋于 $\mathbb P_{b\sigma}$。这里取每轴边长为 $D_0$ 倍数的环面，不要求 $\mu_{N,M}$ 有任何反射对称性。若无周期性，[逐盒绝对误差](pattern.md)仍有结论。

压力的相应结论为
$$
 \boxed{\quad
       \partial\Psi_F(b,0)\cap\{r=r_\sigma\}
                    =\{(r_\sigma,D^{-3}\mathbb E_{b\sigma}F)\}.
      \quad}                                                        \tag{2}
$$
第一坐标 $r$ 为热质量斜率。特别 $P$ 在 $b$ 可微时，**所有**这种周期盒源的压强在 $(b,0)$ 可微。这包括不能直接用角谐波正性或径向序比较的有界混合读数。

## 平移平均后再取回

先只用 (1) 第一条。将 $\mu_{N,M}$ 在全格平移和三轴反射群上平均，得 $\bar\mu_{N,M}$。相对熵凸，平均后仍满足该条件。[熵界与紧性](translate.md#有界扰动下的一阶矩)只用熵上界和 $d$ 步平移，故极限存在于子列。对每个有界柱函数仍可用[切态的熵不等式](tangent.md#任意选择列都给切态)，于是任一极限 $\bar\mu$ 均在 $\mathcal K$。由[线性读数的一阶一致可积性](envelope.md#熵密度趋零时的一阶矩)，用一个积分为一的固定实标量窗及平移不变性，有
$$
                   \mathbb E_{\mu_{N,M}} R_{N,M}\ \to\ r_{\bar\mu}
$$
沿该列成立。已知 $r_-\le r_{\bar\mu}\le r_+$，说明可微点无须另设热均值条件。若 (1) 成立，[切态端点唯一性](anchored.md#结论)给 $\bar\mu=\mathbb P_{b\sigma}$。

若 $\mu_{N,M}$ 还有周期 $D_0$ 的对称性，[线性一阶矩与紧性](translate.md#周期热力学列的紧性)及[尾界](envelope.md#熵密度趋零时的一阶矩)对其也成立，只须把证明中的 $d$ 平移网格改成 $D_0$，同一估计允许独立于盒内偏置的常数。故可先取 $\mu_{N,M}$ 的极限 $\mu$，它保留 $D_0\mathbb Z^3$ 平移。原全格平均在极限中是
$$
        \frac1{8D_0^3}\sum_{\theta\in H}
              \int_{[0,D_0)^3}(\tau_x\theta)_*\mu\,dx
                                      =\mathbb P_{b\sigma} .         \tag{3}
$$
确实在任一紧支光滑测试的有界 Lipschitz 柱函数上，偏置之差按一阶矩界乘测试上确界差控制，足以通过这些 Riemann 和。由[单侧律的混合性](../gauge/ergodic.md#结论)，右侧对 $D_0\mathbb Z^3$ 的平移遍历。左侧各份都是该群的不变概率，故几乎每份都等于右侧。取恒等反射项并用平移连续性即得 $\mu=\mathbb P_{b\sigma}$。

## 次梯度的每一点都能检验

$\Psi_F$ 联合凸、局部有限，有限体积压强在参数紧集按两次极限一致收敛。给定 $(r,y)\in\partial\Psi_F(b,0)$，用[周期梯度选择](face.md#周期实现)在有限格极小化
$$
       \Psi_{F;N,M}(t,s)-r(t-b)-ys+\tfrac12((t-b)^2+s^2).
$$
可限制到固定小闭矩形，充分大层与体积时极小点在内部，趋于 $(b,0)$。梯度趋于 $(r,y)$。按此参数改权的概率 $\mu_{N,M}$ 保留 $2D\mathbb Z^3$ 平移和各盒之间的反射，有
$$
 \frac{\operatorname{Ent}(\mu_{N,M}\mid\mathbb P_b^{N,M})}{V}
     =(t-b)\mathbb E_\mu R_{N,M}
           +s D^{-3}\mathbb E_\mu F_{N,B}
           -\Psi_{F;N,M}(t,s)+P_{N,M}(b)\longrightarrow0 .
$$
若 $r=r_\sigma$，已证周期结论使 $y=D^{-3}\mathbb E_{b\sigma} F$。次梯度的第一坐标区间恰为 $[r_-,r_+]$，因为在 $s=0$ 的质量轴限制就是 $P$。故 (2) 成立。这里最大、最小热斜率本身都允许由质量沿有限环面调整取到。

## 一侧窄区间上的一阶展开

记 $a_\sigma=\mathbb E_{b\sigma}F$。设 $\tau\downarrow0$，$s=s(\tau)>0$，$s=o(\tau)$，则
$$
  \Psi_F(b+\sigma\tau,\pm s)
            =P(b+\sigma\tau)\ \pm\ sD^{-3}a_\sigma+o(s).            \tag{4}
$$
沿任意 $|u|\le s$，在 $(b+\sigma\tau,u)$ 取次梯度。其任意聚值属于 $\partial\Psi_F(b,0)$，而在 $(b,0)$ 写切平面不等式可知聚值的热坐标必为 $r_\sigma$，因 $u=o(\tau)$，压强对 $u$ 局部 Lipschitz。于是由 (2) 其源坐标趋于 $D^{-3}a_\sigma$，夹差商即得 (4)。仅需有限个固定模板时余项可共用。该式并未声称 $s$ 与 $\tau$ 同阶时的全部斜向导数由两端决定。
