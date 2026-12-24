# 把一访预测的起始段推至任意固定倍率

**研究推导，待复核。** 取[带一访分母的报告](full.md)全部假设，尤其是 $R g_R\ge c_0$、$d_R\log R\to0$、有底的大窗和 $1<\rho<3/2$ 可积二荷纪录。物理精度记成 $s=t/X_*$，$X_*=ng,\ n=R^3,\ g=g_R,\ b=b_R,\ q=b/g$。取任意固定 $T<\infty$，先送格距后改变 $T$。

## 一访负矩及整行的逼近

按[原格点记号](root.md#结论)，$\rho_t=\iota_i(t)/I_i^0$，$r_i=\widehat{X_i X_f}$，$a_i=\widehat{X_iY_i X_f}$，$m_i^{\rm lin}$ 为最佳线性预测。记 $Y_D$ 的原协方差为 $C$，$m^{\rm lin}$ 为整盒的最佳线性预测，$o(s)=s Y_D+W(s)$。则 $m^{\rm lin}=C(I+s C)^{-1}o(s)$。用真报告律，有
$$
 \boxed{\begin{aligned}
        &\left\|\sup_{t\le T}
         \big(|\rho_t-1|+|\rho_t^{-1}-1|+|r_i(t)/r_i^0-1|\big)
                                                        \right\|_p=o(1),\\
        &\left\|\sup_{t\le T}
             |a_i(t)-\alpha q r_i(t)m_i^{\rm lin}(t)|\right\|_p=o(b),\\
        &\sup_{t\le T}\left\|
         \left|\widehat{X_i X_f Y_D}
                          -r_i(t)m^{\rm lin}(t)\right|_2\right\|_p
                                                =o(\sqrt{g X_*}) .
 \end{aligned}}                                                     \tag{1}
$$
任意固定 $p\ge1$，各项一致于 $i\in D$。最内层 $|\cdot|_2$ 是向量的欧氏范数。这特别将[低剂量 (1)](../saturation/newton/match.md#结论)的带分母估计推到任意固定倍率。

先说明无需中等范围指示的矩估计。在[低频中等范围](full.md#低频的中等范围)及[最大特征值估计](full.md#只在末时截断的最大特征值)上已有末时 $\rho_T^{-1}$、$\lambda_T$、$a_i(T)/I_i^0$ 的任意预定正阶矩。还能加入[大盒行估计](root.md#用行的对数矩控制大值)中的 $n\|G_{i,\cdot}(T)\|^2$。确实这个量的对数漂移绝对值及二次变差率都至多 $C\|G_t\|_{\rm HS}$，由该页行的漂移及变差式；首值有界。像 $\lambda$ 一样用指数局部鞅，最后由布朗桥收回到末时。$G$ 可在同时含磁窗和报告的大盒上计算，只读 $D$，创新平方和只会少一些非负项。

以上各末时量的任意固定矩均可取消低频指示。对 $\lambda_T$、$a_i(T)/I_i^0$、$n\|G_{i,\cdot}(T)\|^2$，由自旋有界、$g\asymp R^{-1}$、$b\gtrsim R^{-\rho}$，有某个固定的多项式粗界。对 $\rho_T^{-1}$，在 $\iota_i$ 中只保留两枚端点都取 $i$ 的项，余项非负。原单位的磁窗满足 $f_i\gtrsim1/(n\sqrt g)$，因此
$$
       \iota_i(T)\ge f_i^2\,\widehat{X_i^2 Z_i^2}
             \ge \frac{c}{n^2g}
                 \exp\big(-C |O_i(T)|/\sqrt{ng}\big),
$$
其中 $O(T)=T y_D+W(T)$ 仍为小写单位的报告。最后只要给定其余真实自旋，使用有限度数与报告的单点似然下界。指数的任意固定矩有界。低频维数先固定，$\|P O(T)\|>M\sqrt{\log R}$ 的概率至多 $C e^{-c M^2\log R}$，由[实源高斯支配](../../continuity/ergodic.md#一任何平移不变态的高斯支配)和高斯噪声得到。选足够大的固定 $M$ 即可。此处是先按所需阶数选块宽，再按维数和尾常数选 $M$。

由行估计，$r_i(T)/r_i^0$ 有全部固定矩，$\rho_T$ 亦然，因 $\rho_T\le C\lambda_T$。三份正鞅或正次鞅用极大值界，结合[根的二阶逼近](root.md#平移回一枚给定的根)及[一访总变差](visitnoise.md#结论)得到 (1) 首行。$a_i/I_i^0$ 也是鞅。用[整程逼近](full.md#结论)及首行，得到 $a_i/I_i^0-m_i^{\rm lin}/r_i^0$ 在真报告律下的整程各阶逼近。$I_i^0=\alpha q(r_i^0)^2+o(b)$，$m_i^{\rm lin}/\sqrt g$ 的上确界有一致固定矩，故得次行。

为证末行，记 $L=X_i X_f$。在 $t$ 后再读一枚精度一的 $y_D=Y_D/\sqrt{X_*}$ 报告。对任一当前可选的欧氏单位向量 $v$，与新报告的 $v$ 方向作条件 Cauchy，
$$
    |\operatorname{Cov}_t(L,v\cdot y_D)|^2
           \le \mathbb E_t[(r_i(t+1)-r_i(t))^2]\,
                         (1+\|\operatorname{Cov}_t(y_D)\|_{\rm op}) .
$$
左边可取整个协方差向量模长的平方。用首行在 $T+1$ 的版本及[后验张量](noise.md#结论)，再将 $y_D$ 的后验均值换为线性预测，便得末行。

## 确定矩阵试验

取[一次截断](../saturation/newton/window.md)的大窗版本，$n_D=|D|\asymp n$，$B_D(s)=n_D^{-1}\sum_i\mathbb E[a_i(t)^2/\iota_i(t)]$，$t=s X_*$。磁亏损记为 $\delta=(\mathbb E X_f^2)^2-\mathbb E X_f^4/3$。对任意固定 $T>0$，有
$$
       \boxed{\qquad
           n_D b^2\ \le\
               C\delta\left[o_T(b X_*)+
                    \int_{T/X_*}^{\infty} B_D(s)\frac{ds}{s^2}\right].
                   \qquad}                                         \tag{2}
$$
常数 $C$ 不依赖 $T$。若 $\delta=O(q)$，首项乘 $\delta$ 后即为 $o_T(n_D b^2)$。否则不能自行约掉。

说明[起初一段消去](../saturation/newton/initial.md)在这里的改动。记 $s_*=T/X_*$，
$$
   C^i_{jk}=\mathbb E[L Y_jY_k]/r_i^0,\qquad
      \mathcal L(K)_{ij}=\sum_l K_{il}C^i_{lj},\qquad
          K_0+s_*\operatorname{sym}\mathcal L(K_0)=I .
$$
每个 $C^i$ 是协方差矩阵，因给 $Y$ 后 $L$ 的均值非负。故在实对称矩阵的 Hilbert–Schmidt 内积下，$\operatorname{sym}\mathcal L$ 是非负自伴算子，**任意** $s_*>0$ 的逆预解都是压缩。写 $L_0=\mathcal L(K_0)$，$S(s)=C(I+sC)^{-1}$。由[低剂量校准的固定阶比较](../saturation/newton/initial.md#校准矩阵)及[允许大窗的去对角](score.md#端点密度的总变差)，
$$
  \|\mathcal L(I)-\alpha q C\|_{\rm HS}=o(nb),\qquad
   \sup_i\|C^i-C\|_{\rm HS}=o(X_*).
$$
代入 $I-s_*\alpha q S(s_*)$，其在 $K_0$ 方程中的残差为 $o_T(q)$。由压缩性和 $\|\mathcal L\|=O(X_*)$，
$$
      \|K_0-I\|_{\rm HS}=O_T(q),\qquad
                \|L_0-\alpha q S(s_*)\|_{\rm HS}=o_T(nb).
$$
所以[确定矩阵试验](../saturation/newton/dual.md#确定矩阵试验)的分子取平方前为 $-\sum_i I_i^0/N+o_T(n_D b)$，用到该试验的协方差矩阵 $H$ 满足 $\|H\|_{\rm HS}=o(X_*)$。这由[无标记定阶比较](noise.md#从定阶张量到总变差)取四阶即可。

在 $0\le s\le s_*$ 取 $K(s)=K_0+s\operatorname{sym}L_0$。反对称项 $J(s)$ 只在 $s X_*\le c$ 的低剂量段取 $-\operatorname{skew}L_0$，其余段取零，$c>0$ 是固定小数。低剂量段仍有[三次消去界](../saturation/newton/window.md#低剂量消去)，常数允许依赖 $T$。在任一固定 $0<t\le T$，乘上 $r_i$ 后的试验向量，在去掉反对称项时为
$$
       a_i(t)-r_i(t)(\operatorname{sym} L_0\,o(s))_i
           -(s_*-s)(\operatorname{sym}L_0)_{i,\cdot}
                                   \widehat{L Y_D}.
$$
把后两项的 $L_0$ 换成 $\alpha q S(s_*)$，把末项的向量换为 $r_i m^{\rm lin}$，首项换为 $\alpha q r_i m_i^{\rm lin}$，所得为零，由 $S(s)-S(s_*)=(s_*-s)S(s_*)S(s)$。按 (1)，换算误差的逐行四阶范数平方和为 $o_T(n_D b^2)$。具体 $o(s)$ 对确定单位行的四阶范数为 $O_T(X_*^{-1/2})$，$m^{\rm lin}$ 对确定单位行的四阶范数为 $O_T(\sqrt{X_*})$，更高固定阶亦然。乘上相应矩阵的 Hilbert–Schmidt 范数即得。低剂量段的反对称项按[原来的同窗报告比较](../saturation/newton/initial.md#精度内部)付 $o_T(n_D b)$ 的带分母平方和，因为 $\|\operatorname{skew}L_0\|_{\rm HS}=o_T(nb)$。

最后用 $\|\iota_i^{-1}\|_2=O(1/b)$，在每个固定 $t$ 上得到 $o_T(n_D b)$ 的带分母平方和。在零附近再用所引的 $O_T(n_D b\,t^3)$，故起始段在 $ds/s^2=X_*\,dt/t^2$ 下的费用为 $o_T(n_D b X_*)$。余下按原试验用单位矩阵，最后在远时降至零，得到 (2)。固定 $R$ 时可先在足够大周期图作计算，原图二次矩及 $D$ 上的报告分布均可按局部边缘逼近。在大窗有底时，给定 $Y_D$ 以后，$r_i^2/\iota_i$ 的有限盒一致上界也可由[读前的单点幂](../elliptic/forecast/before.md#单点权的两个幂次)取得，常数允许依赖 $R$。
