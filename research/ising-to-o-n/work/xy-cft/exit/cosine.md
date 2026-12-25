# 对单个有界磁读数展开局部响应

**研究推导，待复核。** 取[局部响应](response.md)中的共形基场 $P$、有限径向谱带及 $1/2<\Delta<1$。把互离磁词换成下面的真实读数，
$$
       X_f=\Phi(f),\qquad C_f=\cos X_f
              \quad(f\in C_c^\infty(\mathbb R^3;\mathbb R^2)),\qquad
       P_g=\Phi(g)^2 .
$$
$C_f$ 与 $P_g$ 的实线性张成按形式读数计算，记作 $\mathcal T$。置
$$
       N(C_f)=-\langle X_f\sin X_f\rangle,\qquad
       N(P_g)=2\langle P_g\rangle .
$$
记 $\mathcal T_*$ 为其中满足 $N(F)=0$ 及 $J_A(F)=0$ 对所有 $A\in E_d,\ 0<d\le3/2$ 者。则[响应展开 (2)](response.md)对 $F\in\mathcal T_*$ 仍成立。即对于单位球内中心化、不变的普通读数 $H$，$A_d$ 为其相应径向分量，有
$$
 \boxed{\quad
    \epsilon^{-3}\int\langle H_{\epsilon,x}F\rangle\,dx
           =\sum_{0<d\le3}\epsilon^{d-3} I_{A_d}(F)
                        +O_F(\epsilon^\eta\|H\|_p).
     \quad}                                                        \tag{1}
$$
$p$ 固定有限，$\eta>0$，只依赖基场。$H$ 可随 $\epsilon$ 变化。原先的术语中单个磁词只在各腿互离时使用，(1) 允许一枚固定窗的全部幂一起出现，因此还能用一张有界读数表同时处理识别和一阶误差。

## 全纯参数

先在 $F=e^{\mathrm i t X_f}$ 上，令 $t$ 取复紧集，再对两个符号平均或在零点用 Cauchy 公式取二阶导数。为此在近腿公式中先保留 $N(F)=\mathrm i t\langle X_f F\rangle$ 的主项，远区先保留 $J_A(F)$ 项。所有截尾界在固定复紧集上一致，故最后才取 $\mathcal T_*$ 中的线性组合。远端的常量及其余项估计由[外侧有限部分](anchor.md#指数窗上的响应)给出。低能的完整 $I_A$ 用[远端截断](real.md#把积分延拓到所有互离词)，能量三用[近端参照扣除](../isolation/insertion.md)。两者在 $\mathcal T_*$ 上都等于近端挖孔后直接取极限。

## 近区的逐壳计算

保留[互离磁词证明](response.md#近一条磁腿的公共主项)中的 $H'$、$\eta_1$。另取 $0<\eta<\eta_1<1$，使 $3-2\Delta>\eta_1$。在有界 $x$ 区域中，记
$$
        Y_{(r,s]}=\mathrm i t\,\Phi(f\,\mathbf1_{\{r<|\,\cdot-x\,|\le s\}}),
        \qquad F_r=\exp(Y_{(r,\infty)}).
$$
这里 $F_r$ 表孔径，不是整体伸缩。固定小半径以下，
$$
 \begin{aligned}
    \|Y_{(r,2r]}\|_q&\le C_q r^{3-\Delta},\\
    F_r-F_{2r}&=Y_{(r,2r]} F_{8r}+G_r,\qquad
                        \|G_r\|_q\le C_q r^{6-2\Delta}
 \end{aligned}                                                       \tag{2}
$$
对所有固定有限 $q$ 成立，最后一层半径比可改为不超过二。用 Wick 矩上界和指数 Taylor 即得，换孔径的费用是两个小窗的一阶量相乘。$G_r$ 只读半径 $r$ 外部，故当 $r\ge c_0\epsilon$，$c_0$ 固定足够大，
$$
                |\langle H'_{\epsilon,x}G_r\rangle|
                  \le C\|H\|_p(\epsilon/r)^{3+\eta_1}r^{6-2\Delta}.
$$

以 $r$ 作单位，将 $H'_{\epsilon,x}Y_{(r,2r]}$ 准备在半径 $4r$ 的球中。和[单腿式 (4)](response.md)一样，最低磁分量的主项是
$$
              r^3 b(H',\epsilon/r)\,\mathrm i t
                            \sum_i f^i(x)\phi^i(x),
                 \qquad |b|\le C\|H\|_p(\epsilon/r)^{3+\eta_1}.
$$
现在外端的 $F_{8r}$ 与该球没有固定物理间距。将它逐壳展开成一加上 $F_s-F_{2s}$ 的和，$s\ge8r$，直到超过固定大球。常数项与奇准备配对为零。传播到 $s$ 的磁谱余项多给 $(r/s)^{\eta_1}$，窗系数换到 $x$ 多给 $O(r)$。用 $\|F_s-F_{2s}\|_2\le C s^{3-\Delta}$，得到
$$
 \begin{aligned}
  &\left|\left\langle\left[
       H'_{\epsilon,x}Y_{(r,2r]}-
          r^3 b(H',\epsilon/r)\,\mathrm i t
                       \sum_i f^i(x)\phi^i(x)\right] F_{8r}\right\rangle\right|\\
  &\qquad\le C\|H\|_p(\epsilon/r)^{3+\eta_1}
                r^{3+\eta}\sum_{s\ge8r}^{\rm dyadic}s^{3-2\Delta-\eta}
   \le C'\|H\|_p(\epsilon/r)^{3+\eta_1}r^{3+\eta}.
 \end{aligned}                                                       \tag{3}
$$
和只取到固定大球。主项中的 $F_{8r}$ 可换成无孔的 $F$，因为
$$
              |\langle\phi^i(x)(F-F_{8r})\rangle|
                                      \le C r^{3-2\Delta}.
$$
展开指数，每项至少有一枚腿在孔内。它若与点腿配对，积分 $|x-y|^{-2\Delta}$，否则有界行和再乘孔体积，其余配对按 Wick 上界及指数阶乘求和。于是 (3) 仍成立。

对最内球 $r=c_0\epsilon$，展开 $F-F_r=Y_{(0,r]}F_{8r}+G$。余项有 (2) 的同阶界，在这一步直接用原 $H_{\epsilon,x}$ 的普通矩。球内乘积只需普通二阶界，传播到 $s$ 的谱余项同 (3)，去掉其中 $(\epsilon/r)^{3+\eta_1}$ 即可。对低能 $A_d$ 的挖孔余项，仍用半径 $r$ 的壳，单点态伸缩给 $r^{-d}$ 代替 (3) 的 $\|H\|_p(\epsilon/r)^{3+\eta_1}$，另乘 $C\|A_d\|$。

## 扣除共同项

积分 $x$ 后每个主项都只是相应标量乘 $N(F)$。先在有限上下半径之间作计算，对各 $C_f$ 和 $P_g$ 作上述取值和导数，再按原式线性组合，$N$ 及远端正则化项全部消失。低能孔径余量在半径 $c_0\epsilon$ 时为 $O_F(\|A_d\|\epsilon^{3-d+\eta})$，高能部分的余量按[互离词的求和](response.md#逐壳消去)为 $O_F(\|H\|_p\epsilon^{3+\eta})$。因此得到 (1)。这也证明 $I_A$ 与 $J_A$ 在 $\mathcal T$ 上的伸缩公式仍为[实频率分类中的公式](real.md#把积分延拓到所有互离词)，不需要额外的接触项输入。
