# 真角预测判据只需整桥的环时间

**条件推导，研究稿待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。沿用[两次换端](bridge.md)的 $G,X_R,a_R,b_R,d_R,\Gamma_R,M_R,D_R$ 和普通复桥 $\mu_{ab}$。下文把[超三半增长判据](uniform.md)的相遇步骤改成真角预测。此时只需原图和一批预定环上的软时间衰减，不需要在相遇步骤中检验任何真实路径的首入、迟返或历史筛选。

## 一个球上的预测

在大有限自由盒中取平方振幅 $0\le q\le1$，写 $z_i^q=\sqrt{q_i}e^{\mathrm i\theta_i}$，边强乘 $\sqrt{q_i q_j}$。对非负源 $f$，写
$$
      Z_f^q=\sum_i f_i z_i^q,\qquad
      H^q_{fi}=E_q[ Z_f^q\bar z_i^q],\qquad
      P_B^q(f)=\|E_q[ Z_f^q\mid \theta_j,\ j\in B]\|_2 .
$$
给定的是整份真角。距离均取最大范数，$B=Q_r(o)$，$2B=Q_{2r}(o)$。定义
$$
        m_B^q(f)=\frac{1}{|2B|}\sum_{j\in2B} H^q_{fj}.
$$

先假设[普通超一次历史](../pole/history.md)。$R,r$ 二进，$r\to\infty$，$R/r\to\infty$。对任意固定 $0<\delta<C$，只在以下一类体源上检验，
$$
       f=\frac{\mathbf1_{Q_R\cap\{i:\,\delta R\le |i-o|\le CR\}}}
                       {R^3\sqrt{a_R}}.
$$
特别 $m_B^q(f)\lesssim_{\delta,C}\sqrt{a_R}$。图有两种取法。

* 原图 $q=\mathbf1$。
* 固定有限张[端点环表 (2)](annular.md#结论)，环心 $o$，最小半径大于 $100(1+2r)$，各半径是 $r$ 的预定固定倍数。用[根闭迹过程](../../non-gaussianity/interior/damping.md)自原图按
  $$
                    v_i=\sum_j\mathbf1_{I_{s_j}(o)}(i)/\Gamma_{s_j}
  $$
  运行一单位时间，取其终图 $q$。环表条件中的端点可取 $x\in2B$ 和 $y\in\operatorname{supp} f$。

要求存在有界非减函数 $\omega$，$\omega(t)\to0$ 于 $t\downarrow0$，使上述两类图满足
$$
 \boxed{\qquad
         \frac{a_r}{a_R}\,\mathbb E[P_B^q(f)^2]
           \le \omega\!\left(\frac{\mathbb E m_B^q(f)}{\sqrt{a_R}}\right)
                                      +o(1).
 \qquad}                                                            \tag{1}
$$
$\mathbb E$ 只对图平均。$\omega$ 可依赖 $\delta,C$ 和普通历史常数，不能依赖环表。先送自由盒穷竭，再在固定环表倍数下送 $r,R/r$ 趋于无穷，余量对盒心一致。原图部分只需左侧有界。对一枚真自旋 $a$，$|a-o|\asymp R$，相应的原图充分上界是 $P_B^{\mathbf1}(a)^2\lesssim a_R^2/a_r$。它比[块最大相关给出的上界](../../non-gaussianity/transport/box.md) $C a_R r/R$ 要强。

**结论。** [首越平均 (1)](landing.md#首越处的比较)与这里的 (1) 即推出
$$
              X_R/X_r\gtrsim(R/r)^{3/2+\sigma},\qquad
                   \inf_R D_R>0                                    \tag{2}
$$
对某个 $\sigma>0$，适用于所有 $1\le r\le R$。两个预测输入仍待证明。末节给出只涉及固定阶磁读数的充分条件。

## 直接控制薄的相遇桥

给定 $q$，由[预测与标记路 (1)](../../continuity/predict-ward.md)，
$$
          \mu^q_{ff}\{\mathrm{hit}\ B\}\le P_B^q(f)^2 .
$$
这是对两个实分量求和，端腿带图中幅度。再用[所有步列读数的时间衰减 (1)](../../non-gaussianity/interior/damping.md)按图平均，
$$
 \int_{\mathrm{hit}\ B}
        e^{-\sum_j T(I_{s_j}(o))/\Gamma_{s_j}}\,d\mu_{ff}
                      \le \mathbb E[P_B^q(f)^2].                    \tag{3}
$$
原图对应空和。由 (1)，原图命中量至多 $C' a_R/a_r$。在环表有 $n$ 对半径、各对的荷比不超过 $\epsilon$ 时，
$$
                    \mathbb E m_B^q(f)
                       \lesssim \sqrt{a_R}\,(e^{-c n}+\epsilon).
                                                                    \tag{4}
$$
确实，对 $x\in2B,y\in\operatorname{supp} f$，$\mathbb E H^q_{yx}$ 正是原桥的上述指数积分。由[指定环的收缩](annular.md#环外误差与收缩)，即使用固定小的正倍数乘速率也有上界 $C' a_R(e^{-cn}+\epsilon)$。对 $x,y$ 作规定平均即可。

对任何给定 $\xi>0$，先取 $n$ 大、$\epsilon$ 小，再固定相应的半径表。由 (1)、(3)–(4) 有
$$
        \mu_{ff}\left\{\mathrm{hit}\ B,\
                    \sum_j T(I_{s_j}(o))/\Gamma_{s_j}\le1\right\}
                         \le \xi\,a_R/a_r .                          \tag{5}
$$
这里桥在命中前后都可计时。其余命中桥的质量至多 $C'\sum_j b_R/b_{s_j}$，直接用总读数的一次矩及[一个远端 (2)](../../large-charge/onefar.md#结论)。

在 $D_R\ge d_*>0$ 的半径，按[两桥相遇的覆盖](bridge.md#两桥的相遇)选格盒，取 $\delta=c_*/2$，$C$ 充分大。上面的 $f$ 正是各格盒所需的受限端窗。两路都用原图命中上界给 $p_*\lesssim M_R/M_r$。再将其中一路按 (5) 分开，得到
$$
       p_*\le C'\frac{M_R}{M_r}
                    \left(\xi+\sum_j\frac{a_r}{a_{s_j}}
                                          \frac{d_R}{d_{s_j}}\right).
$$
这就给出了[排除恰好三半](uniform.md#排除恰好三半)所需的两项，首越平均先给普通历史和高斯不变概率的增长率。其余按该文从不变概率转到全部半径，证明 (2)。

## 用有限阶磁读数检测

在 $2B$ 上取任意多项式 $L$，最多 $k$ 阶，按有标号的各腿和位点有序求和。每腿取 $z_i^q$ 或 $\bar z_i^q$，$j$ 阶系数逐项绝对值不超过
$$
                          K\,(r^3\sqrt{a_r})^{-j}.
$$
$k,K$ 固定，系数可依赖图 $q$ 和源，但给定图后不依赖自旋。一阶以外并不要求系数定号、分离或齐次。总有
$$
        |E_q[Z_f^q\bar L]|
                     \le C_{k,K}\,m_B^q(f)/\sqrt{a_r}.              \tag{6}
$$
事实上在每项直接用复 Wick，保留与 $f$ 配对的那枚腿。它求和付 $|2B|m_B^q(f)$，每对其余腿在恢复全格后至多付 $C r^3 X_r$，正好抵消归一化。这个估计也适用于任意单点源，包括在 $B$ 内的点。

若有固定 $\tau>0,k,K$，在上述原图及随机图上都能找到这样的 $L$，使
$$
            \mathbb E|E_q[Z_f^q\bar L]|^2
                    \ge\tau\,\mathbb E[P_B^q(f)^2],
                                                                    \tag{7}
$$
则由 (6) 和 $m_B^q(f)\lesssim\sqrt{a_R}$ 可在 (1) 取截断的一次函数。还可允许任意精度的加法误差。具体地，在 (7) 右端改用 $\tau(\mathbb E[P_B^q(f)^2]-\xi\,a_R/a_r)$，$\tau,k,K$ 允许依赖精度 $\xi>0$，但仍不依赖环表。于是 (1) 可用一族 $\xi+C_\xi t$ 的下确界，再由固定 $\xi=1$ 的界在所用紧区间截断。

首越部分也有只检验球面的版本。在[首越实验](landing.md#首越处的比较)实际停止后用当时的 $q$，球心取活动点 $y$，半径 $s=\lfloor r/3\rfloor$。令 $\Sigma=\partial Q_s(y)$，$B'=Q_s(y)$。若分别以 $y,w'$ 为源，在每个源 $i$ 上有
$$
       \|E_q[z_i^q\mid\theta_\Sigma]\|_2
                   \le C\sup_L |E_q[z_i^q\bar L]|                   \tag{8}
$$
且 $L$ 用 $B'$ 的定标与上述相同的有界次数和系数条件，则首越平均成立。确实给定球面真角后两侧独立，故 $H^q_{yw'}$ 至多为 (8) 两个左端的积。由 (6)，两个右端分别至多为
$$
                C\frac{U_r^q(y)}{r^3\sqrt{a_r}},
                   \qquad C\frac{a_R}{\sqrt{a_r}} .
$$
因此 $H^q_{yw'}/a_R\lesssim U_r^q(y)/X_r$。在 (8) 只须占首越桥固定正比例的样本都可用这两项，常数还允许损失 $(R/r)^{o(1)}$。该球面比较要求读首越后的图，和 (1) 的环上随机削弱用途不同。这里没有从未削弱图的二点估计推出 (7) 或 (8)。
