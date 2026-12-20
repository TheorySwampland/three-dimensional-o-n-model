# 配平竞争的起步和末端

取[连续配平](relax.md)中全图补荷的变分。下文给出两个方向性的结论。小参数处允许给各点选取不同的起步速度。大参数处用统一的补荷强度，固定有限柱后可确定导数的符号。两者都没有给出整个参数区间的单调性。

## 记号

有限连通图有正荷 $q\ne0$，两组负荷 $p_L,p_R\ne0$，均逐点非负。对 $\sigma\subset\{L,R\}$ 写 $p_\sigma=\sum_{\alpha\in\sigma} p_\alpha$。可在任意点集 $E$ 上用不同补荷强度 $h_i\ge0$，按[全图或中段的变分](relax.md#变分)定义
$$
 G_\sigma(h)=\inf_\lambda
           P(q+h e^\lambda,p_\sigma+h e^{-\lambda}),\qquad
 I(h)=G_L(h)+G_R(h)-G_{LR}(h)-G_\varnothing(h).
$$
点集外 $h_i=0$。记 $M_i^\sigma,N_i^\sigma$ 为变分平衡点上 $z_i,\bar z_i$ 的均值，$m_i^\sigma=\sqrt{M_i^\sigma N_i^\sigma}$。所写的 $\sigma$ 非空时两个均值都正。令
$$
 r_i^\sigma=\sqrt{N_i^\sigma/M_i^\sigma},\qquad
                        m_i^\sigma=r_i^\sigma M_i^\sigma .
$$
在有补荷的点 $r_i^\sigma=e^{\lambda_i}$。空集时 $m^\varnothing$ 按[无负荷规则](relax.md#变分)定义为真实场 $2h$ 的磁化，特别在 $h=0$ 时恒为零。

## 从无补荷开始

取 $E$ 包含 $q$ 的支撑，方向 $d_i=q_i/r_i^{LR}$，其中 $r^{LR}$ 在 $h=0$ 计算。则
$$
                          \left.\frac d{dt}\right|_{0+} I(t d)\ge0 .   \tag{1}
$$
首先，对非空 $\sigma$ 有
$$
         \left.\frac d{dt}\right|_{0+} G_\sigma(t d)
                           =2\sum_i d_i m_i^\sigma .
$$
事实上在 $h=0$，补充荷的第一个正、负幂次的系数各自严格为正。把压强在固定 $\lambda_i=\log r_i^\sigma$ 上的增量作为上界，得配分增量为 $O(t)$。极小点上的正系数展开因此使 $d_i>0$ 的各个 $e^{\pm\lambda_i}$ 都有界，界可以依赖图和原荷。故可在紧集上用一阶展开，最小的一阶系数恰为所写的值。空集时直接使用真实场。

由[荷源计数的二阶符号](../center-plane/charge.md#全图的二阶符号)，加负荷使 $M$ 不减、$N$ 不增。因此 $r_i^L,r_i^R\ge r_i^{LR}$。另一方面，总荷平衡给
$$
 \begin{aligned}
   \sum_i q_i M_i^{LR}
     &=\sum_i(p_L+p_R)_i N_i^{LR}\\
     &\le\sum_i (p_{L,i}N_i^L+p_{R,i}N_i^R)
       =\sum_i q_i(M_i^L+M_i^R).
 \end{aligned}                                                        \tag{2}
$$
代入 $d$ 得
$\sum_i d_i(m_i^L+m_i^R)\ge\sum_i q_i(M_i^L+M_i^R)
 \ge\sum_i d_i m_i^{LR}$，即 (1)。

在任意共同补荷 $h$ 下，$r_i^L,r_i^R\ge r_i^{LR}$ 和 (2) 也都保持。确实，对每个补荷点，[平衡点的电势响应](relax.md#配平点的角响应)在增加原负荷时非正。故变分后的全部正荷不增、负荷不减，所用的 $M,N$ 单调性保持。总荷平衡中补充荷的正负均值又逐点约去。因而在所有 $q$ 处的 $h_i$ 都严格正时，沿当前 $d_i=q_i/r_i^{LR}$ 的导数有
$$
 \frac12 D_d I(h)\ \ge\
      \sum_i q_i\left[
        \Big(\frac{r_i^L}{r_i^{LR}}-1\Big) M_i^L+
        \Big(\frac{r_i^R}{r_i^{LR}}-1\Big) M_i^R-
                 \frac{m_i^\varnothing}{r_i^{LR}}\right] .            \tag{3}
$$
在零点消失的最后一项，在正参数处不能忽略。

## 大补荷的第一个修正

现在对全图所有点取同一 $h$，固定有限图，所有极限都先在该图上取。用[经典变分](relax.md#大补荷极限)的极小点 $\ell^\sigma$ 定义
$$
 \begin{aligned}
 C_\sigma&=\sum_{\{i,j\}} J_{ij}
                 [\cosh(\ell_i^\sigma-\ell_j^\sigma)-1],\\
 T_\sigma&=\sum_i(q_i e^{-\ell_i^\sigma}
                         +p_{\sigma,i}e^{\ell_i^\sigma}),\qquad
 \Phi_\sigma=C_\sigma+T_\sigma .
 \end{aligned}
$$
空集取 $C_\varnothing=T_\varnothing=0$。用 $\delta X=X_L+X_R-X_{LR}-X_\varnothing$。有
$$
 \boxed{\quad
 I(h)=I_\infty-\frac{N-1}{4h}(I_\infty+\delta C)+O(h^{-2}),
 \qquad
 I'(h)=\frac{N-1}{4h^2}(I_\infty+\delta C)+O(h^{-3}).
 \quad}                                                              \tag{4}
$$

证明时先固定任意实数组 $\ell$，作[积分线平移](relax.md#大补荷极限)。在真实场 $2hT$ 的乘积概率下，余下的复指数记为 $V_\ell(s)$。在各点同时朝正 $T$ 的构形 $s_*$ 处，
$$
    V_\ell(s_*)=\sum J_{ij}+C(\ell)+T(\ell).
$$
若 $\ell=\ell^\sigma$，该构形的球面梯度为零。平面外分量上直接为零，$Z_i$ 分量上的导数为
$$
  \mathrm i\left[q_i e^{-\ell_i}-p_{\sigma,i}e^{\ell_i}
                        +\sum_j J_{ij}\sinh(\ell_j-\ell_i)\right],
$$
恰由极小方程为零。记 $\Delta$ 为乘积球面的 Laplace 算子，坐标函数的本征值是 $-(N-1)$。于是
$$
  \left.e^{-V_\ell}\Delta e^{V_\ell}\right|_{s_*}
     =-(N-1)\left[T_\sigma+
                     2\left(C_\sigma+\sum J_{ij}\right)\right]
       \qquad(\ell=\ell^\sigma).
$$
这里使用双线性微分公式，余下的每条边在两个不同顶点都线性。

对 $g=e^{V_\ell}$，上述乘积律下
$$
         \mathbb E_h g=g(s_*)+(4h)^{-1}\Delta g(s_*)+O(h^{-2}).
$$
余项可在 $\ell$ 的任意固定紧集连同两阶 $\ell$ 导数一致估计，且求一次 $h$ 导数后是 $O(h^{-3})$。具体地，在所有 $s_i^T>1/2$ 的球冠中用其余分量作局部坐标 $y_i$，在原点度量是单位阵且一阶导数为零。乘积概率对每个切向坐标的反号不变。单坐标二次矩为 $1/(2h)+O(h^{-2})$，四次矩为 $O(h^{-2})$。这些式子及其一阶导数可在单点用 $v=2h(1-s_i^T)$，按密度正比于
$e^{-v}v^{(N-3)/2}(1-v/(4h))^{(N-3)/2}$
在 $v<h$ 积分并逐项展开得到。球冠外及其 $h$ 导数为指数小。在三阶 Taylor 式中，奇次项均消失，四阶余项对 $h$ 求导相当于与 $2\sum_i s_i^T$ 取协方差，扣掉常数后再多 $O(h^{-1})$。

取对数，减去共同的单点项和边强之和。极小点因紧集上一致收敛而趋于 $\ell^\sigma$。极限目标有正定 Hessian，因为图连通且至少一个点受原荷，故有限 $h$ 的极小点偏差是 $O(1/h)$。代回目标，偏差只在二阶余项出现。计算 $h$ 导数只需在极小点作显式偏导，故该偏差此时给 $O(h^{-3})$。若原负荷为空，先以[无原负荷规则](relax.md#变分)去掉正荷，固定 $\ell=0$ 即可。取四项差后，边强常数项全部相消，得到 (4)。

## 柱上的符号

取[两端裸负荷的柱](relax.md#裸端荷的竞争)，$q=\mathbf1_B$，两个原负荷为各自端面上的正常数。则
$$
                       \delta C\ge0,\qquad I_\infty>0.
$$
经典极小势层内恒定。在每侧延伸段也恒定。增加任一负荷时，势逐点不增，因为极小方程微分后的 Hessian 正定且非对角元非正，逆逐项非负。记第 $k,k+1$ 层间的通量为
$$
        j_k=\beta\sinh(\ell_{k+1}-\ell_k).
$$
只有左端负荷时 $j_k^L\ge0$，只有右端时 $j_k^R\le0$，且
$$
                             j_k^R\le j_k^{LR}\le j_k^L .
$$
事实上从左原端面出发，首个通量为左负荷乘该面 $e^\ell$，随后在每个中段层扣除该层 $e^{-\ell}$。加右负荷使首项下降，每次扣除又增大。右端方向对称。这便证得夹逼。因 $\cosh-1$ 随通量绝对值增加，逐层相加得 $\delta C\ge0$。

对任意两正端强度，经典极小值的混合偏导严格负。确实一侧偏导为该侧 $e^\ell$ 的和，增大另一侧强度时每点势的导数严格负，因为上述 Hessian 的逆在连通图上逐项严格正。两强度同时趋零时常数试验势给极小值趋零，只有一侧趋零时用单调性和另一极小势试验取极限。因此严格的混合差给 $I_\infty>0$。

代回 (4)，**固定每张有限柱后，充分大的 $h$ 都有 $I(h)<I_\infty$ 且 $I'(h)>0$**。这个方向与 (1) 一致。大参数的起点以及误差项尚未给出适合原端强度随柱长增大的统一界。
