# 截面预测的宏观角导数

用[零场纯态的截面预测](../plane-stiffness.md#有限盒的预测)，固定右侧长方体及其截面参数。写
$$
   G_R=\lambda_t H_R,\qquad
   \Gamma^R_i=R^{5/2}v_i\partial_i G_R,\qquad
   v_i=M_iN_i .
$$
格点函数在 $R^{-1}(i+[0,1)^3)$ 上取对应值。固定有界开盒 $D$，内部包含一切可能的观察集 $S/R$ 及其固定正宽度的邻域。

**结论。** $\Gamma^R$ 在每个 $1<p<2$ 的 $L^p(D)$ 弱拓扑中依律紧，任意子列极限 $\Gamma$ 都有
$$
               \boxed{\quad\mathbb E\int_D|\Gamma|^2\le C.\quad}     \tag{1}
$$
进一步，先把 $\Gamma^R$ 在边长 $b_R$ 个格点的小盒内分别平均，只需 $b_R\to\infty$，$b_R/R\to0$。所得函数在 $L^p(\mu\times D)$ 中可以由有统一二阶界的函数逼近。这里不宣称原有角导数本身的无权平方和有无对数的界。

## 一、抽出所有截面共用的随机权

存在只依赖角度环境、平移协变的 $K_i\ge1$，与 $R$ 无关，有全部有限阶矩，并有
$$
           R^2\sum_i\mu\left[K_i^{-2}|\partial_i G_R|^2\right]\le C.
                                                                    \tag{2}
$$
为证，使用[截面导数公式 (7)](../plane-stiffness.md#有限盒的预测)。单点直接导数项用 Jensen 和该文 (5) 首行即可。局部得分记 $D_i^{\rm loc}$，它有界且只读 $Q_1(i)$。对每个二次幂 $l\ge1$ 令
$$
       L_i^l=\lambda_t(D_i^{\rm loc}\mid \sigma,\tau
                              \text{ 在 }Q_l(i)^c)-\lambda_t D_i^{\rm loc}.
$$
由[符号条件尾](field.md#正钉扎的代价)，
$\mu\lambda_t |L_i^l|^2\le C e^{-c l^{1/4}}$。这是因为条件二阶矩等于与局部得分的条件协方差。可先用有限多外部点再取极限，对条件符号函数的协方差只需乘两支撑间符号二点之和。取
$$
               K_i^2=1+\sum_{l=2^j,\ j\ge0} l^{2B}\lambda_t |L_i^l|^2 ,
$$
其中 $B$ 为充分大的固定数。由有界性和尾界，$K_i$ 有全部正矩。

固定一次截面 $S$，记
$$
      B_{i,l}=H_{S\setminus Q_l(i)}-H_{S\setminus Q_{2l}(i)} .
$$
若 $\operatorname{dist}(i,\Gamma(S))>2l$，则此差为零。确实删去的点没有触及预测所依赖的内边界，较小记录仍知道 $H_S$。$B_{i,l}$ 只读 $Q_l(i)$ 以外符号，故
$$
  \begin{aligned}
 K_i^{-1}|\operatorname{Cov}_{\lambda_t}(B_{i,l},D_i^{\rm loc})|
   &=K_i^{-1}|\lambda_t(B_{i,l}L_i^l)|
      \le l^{-B}(\lambda_t B_{i,l}^2)^{1/2}.
 \end{aligned}
$$
后项对 $\mu$ 的二阶范数不超过
$$
       l^{-B}\mathbf1_{\{\operatorname{dist}(i,\Gamma(S))\le2l\}}
                       \sqrt{\Delta_{2l}(i,S)} .
$$
据[截面估计 (6)](../plane-stiffness.md#有限盒的预测)，先平均截面，再取对 $i,t$ 的联合二阶范数，至多为 $C l^{-B+C'}/R$。取 $B>C'+1$，对至 $R^{1/8}$ 的二次幂求和。最初一段 $H_S-H_{S\setminus Q_1(i)}$ 只用有界得分和 $l=1$ 的截面估计。最后一段 $H_{S\setminus Q_{l_*}(i)}$ 取 $l_*$ 为不超过 $R^{1/8}$ 的最大二次幂，直接用上面的指数尾和 $|H|\le C R^{3/2}$。距截面超过 $2l_*$ 的位置可以改用半个距离对应的盒子，所减部分仍是零。因此尾段的联合二阶范数小于任意固定负次幂，(2) 成立。

## 二、块平均

用边长 $b_R$ 的格点半开小盒对空间作确定性平铺，令 $\langle\cdot\rangle_Q$ 表示其中一盒内的平均。取
$$
      \Gamma_i^{R,*}=\mathbf1_{\{\langle K^2\rangle_Q\le2\mu K_0^2\}}
                         \langle\Gamma^R\rangle_Q\qquad(i\in Q).
$$
先对每个确定环境用 Cauchy，
$$
      |\Gamma_i^{R,*}|^2
             \le 2(\mu K_0^2)\left\langle |\Gamma^R/K|^2\right\rangle_Q .
$$
按 (2)，$\mu\int_D|\Gamma^{R,*}|^2\le C$。另一方面对每个 $1<p<2$，
$$
 \sup_R\mu\int_D|\Gamma^R|^p<\infty
$$
由 (2) 和 $K_0$ 的 $2p/(2-p)$ 阶矩即得，在稍扩大的盒内也一样。由遍历性，任一盒被截去的概率都趋零，因为盒边长趋于无穷且概率由平移不变性不依赖盒的位置。用一个介于 $p$ 和 $2$ 之间的指数及 Hölder，知
$$
      \mu\int_D|\langle\Gamma^R\rangle_Q-\Gamma^{R,*}|^p\to0 .
$$
对每个紧支光滑测试，原场与块平均场配对之差在 $L^p(\mu)$ 中趋零，因为物理盒径趋零。取可数稠密测试和闭球上的弱紧性，先得所述各 $L^p$ 中的紧性，再由 $\Gamma^{R,*}$ 的二阶界、弱下半连续性及测试的一致极限，即得 (1)。

特别地，若 $U_R$ 在 $L^q(D)$ 强拓扑中依律紧，且 $\sup_R\mu\int_D |U_R|^{q'}<\infty$ 对某个 $q'>q>2$ 成立，则在任意共同收敛子列上
$$
                   \lim_R\mu\int_D\Gamma^R U_R
                         =\mathbb E\int_D\Gamma\, U .
$$
取 $p=q/(q-1)$，在弱紧球与强紧集上配对连续。再由上述 $L^p$ 界和 $q'$ 阶界得一致可积。这只传递配对，没有断言两个极限独立。
