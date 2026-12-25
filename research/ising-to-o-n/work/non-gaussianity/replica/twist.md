# 条件圆周图的实指数梯度与任意多个负方向

**研究推导，待复核。** 三维最近邻零场球面，固定有限整数 $N\ge3$，偶周期磁化率端点 $\beta_*$、W 和[纯牛顿平台](../plateau/selector.md)的可积纪录。先送偶周期体积，再送格距。沿用[光滑乘法](../plateau/derivative.md)的 $X,Y,Z$ 轴。给定 $X,Y$ 以外的所有真实坐标，留下条件圆周图；其平方半径为 $q_i=(s_i^X)^2+(s_i^Y)^2$。另外也可只留 $X$ 的符号。以 $\mathcal A$ 记所给信息，$X_i=\sqrt2 s_i^X$。

## 结论

给定有界开盒 $O$，取实光滑紧支 $\varphi$，在 $O$ 的某开子盒一根坐标偏导非零。记 $\varphi_i=\varphi(i/R)$，$i,j$ 限在 $O_R=RO\cap\mathbb Z^3$。定义
$$
       K_{ij}=\frac{\mathbb E[X_iX_j\mid\mathcal A]}{R^6g_R},
                 \qquad
       B_{ij}=\cosh(\varphi_i-\varphi_j)\,\widetilde K_{ij}.
$$
允许下列三种 $\widetilde K$。

* 直接取 $K$。
* 在条件图的真实普通桥上，每个格步 $e$ 附加一个 $0\le h_e\le1$，允许依赖 $\mathcal A$，只要求对称、在固定紧区外为一，且 $1-h_e\le C/R^2$。把 $\widetilde K$ 取为只在开放桥上乘这些因子后的核，分母不变。
* 圆周图中将每条边的作用 $J_e$ 换成 $J_e h_e$，其余约定同上。取 $\widetilde K$ 为改变了整个圆周图及其归一化配分的普通核，仍给定原有 $\mathcal A$，不改变该信息的抽样律。

则对每个固定 $k\ge1$、$M<\infty$，
$$
            \boxed{\qquad
              \mathbb P\{n_-(B+M K)\ge k\}\longrightarrow1 .
                   \qquad}                                          \tag{1}
$$
$n_-$ 表严格负的特征值个数。故只需对其中任何一种核证明某个固定 $M$ 下负方向数在正概率事件上有界，就能排除这一平台。这里 $\varphi$ 的幅度可任意小但先固定。

## 两种改动的费用

给定非负光滑紧支 $F$，视为格点位置的读数。对后两种改动，
$$
   K_{ij}-\widetilde K_{ij}\ge0,\qquad
      \mathbb E\left[F^{\mathsf T}(K-\widetilde K)F\right]
                         \lesssim_F R b_R\to0 .                      \tag{2}
$$
这里首式按元素。第二种情形按[实轴和余色](../traceaxis/color.md#一份公共的底层测度)积分，忘掉 $\mathcal A$ 即原图一条桥。用 $1-\prod h_e\le\sum(1-h_e)$ 及[局部格步和真实时间](../steep/coordinate.md#真时间与条件均时)，固定紧区内步数的积分至多 $O_F(R^3 b_R)$，同[变轴估计 (2)](../plateau/moving.md#趋零的正密度)。这也可给全部 $N-1$ 根垂轴的真实值后只留单轴。

第三种情形先固定圆周半径表，令 $f=F(i/R)/(R^3\sqrt{g_R})$ 表带系数的普通磁窗，记条件均值为尖括号。沿耦合递增的插值，圆周 Ginibre 给出单调性，还给
$$
   0\le\partial_{J_{ij}}\langle X_f^2\rangle
           \le C\langle X_f Y_f X_iY_j\rangle,\qquad
                                     Y_i=\sqrt2 s_i^Y .
$$
确实同轴协方差 $\operatorname{Cov}(X_f^2,X_i X_j)$ 非负，异轴的 $\operatorname{Cov}(X_f^2,Y_iY_j)$ 非正。可先按圆周的两份绝对值给出两张条件 Ising 图，用[两轴振幅格条件](../cascade/switch.md#两个相反方向的开关)；两协方差之差由旋转等于 $2\langle X_fY_fX_iY_j\rangle$。右端按圆周旋转又是 $\langle z_f^2\bar z_i\bar z_j\rangle$ 的正常数倍，随各耦合不减。故对插值全程以原有条件图上界。取原图平均，恢复原图的同一混色四点。由[移动一枚实腿](../twoplane/current.md#移动单个实标签)及[两点旋转式的边和](../reconnect/torque.md#只用可积二荷纪录)，在紧区对所有相邻边求和至多 $O_F(R^3b_R)$。这里无需球面图自身的能量单调性。乘上 $O(R^{-2})$ 的改动，用[二荷振幅消失](../summable/charge.md)即得 (2)。

因而对任意随机实窗 $w,w'$，只要它们的绝对值被同一个固定 $F$ 乘依概率有界的随机变量控制，就有
$$
                   w^{\mathsf T}(K-\widetilde K)w'\to0
                                             \quad\text{依概率}.    \tag{3}
$$
对任何固定平滑宽度的[一阶乘法读数](../arrival/torque.md#一份随机实窗)均可使用。确实固定宽度后，卷积系数在固定紧集的上确界依概率有界，用有限阶光滑导数的二阶矩即可。

## 分散的磁窗

记 $\partial=\partial_j$ 为选定偏导。给定 $\eta>0$，在 $\partial\varphi\ne0$ 的一座小盒中取 $k$ 枚非负光滑磁窗 $f_l$，令 $G(f_l,f_l)=1$。可使下述实对称矩阵以至少 $1-\eta$ 的下极限概率严格正定，最小特征值超过某个固定常数，
$$
          C_{lh}=\tfrac12\left[
                   (e^\varphi f_l)^{\mathsf T}K(e^{-\varphi}f_h)
                 +(e^{-\varphi} f_l)^{\mathsf T}K(e^\varphi f_h)\right].
$$
事实上 $C_{ll}\ge f_l^{\mathsf T}K f_l$，用的是矩阵元素非负。令 $\delta>0$，有
$$
 \Pr(f_l^{\mathsf T}K f_l\le\delta)
             \le\Pr(|X_R(f_l)|\le\delta^{1/4})+\sqrt\delta,
                  \qquad
          X_R(f)=\frac1{R^3\sqrt{g_R}}\sum_i f(i/R) X_i .
$$
这是条件 Chebyshev。格距极限后第一项由磁高斯值给出。先选 $\delta$ 使对所有 $l$ 求并费用小于 $\eta/2$。另在盒中固定 $k$ 个互离中心，每枚 $f_l$ 都可选支在自己中心半径 $\rho$ 内，取同一非负光滑母窗乘 $\rho^{-5/2}$ 并适当定标。于是 $l\ne h$ 时 $\limsup_R\mathbb E C_{lh}\lesssim_k\rho$。固定 $\rho$ 足够小，使非对角行和任一超过 $\delta/2$ 的概率上极限小于 $\eta/2$。用对角占优即得结论。

写 $v_l=f_l/\partial\varphi$。按[光滑乘法的一次式 (1)](../plateau/derivative.md#条件核与系数)，有只用 $Z$ 平方的随机测试 $w_l$，使在先格距再送所用平滑级数的极限中，
$$
     \|w_l\|_K\to0,\qquad
          \| e^{\pm\varphi} w_l \mp e^{\pm\varphi} f_l\|_K\to0
                                             \quad\text{依概率}.
$$
其中 $\|b\|_K^2=b^{\mathsf T}K b$。故在 $w_l$ 上，$B+MK$ 的矩阵为 $-C+o(1)$，用到 (3) 时先固定每一份平滑测试。因而它在这 $k$ 个方向上严格负定的概率下极限至少为 $1-\eta$。所测核不依赖平滑级数参数，先去掉该参数再令 $\eta\to0$ 即为 (1)。

## 一份定向角流

在第三种核中取 $h_{ij}=\operatorname{sech}(\varphi_i-\varphi_j)$。令 $\theta_i$ 为原条件圆周图的角度，$z_i=\sqrt{q_i}e^{\mathrm i\theta_i}$，
$$
       D=\sum_{i<j}J_{ij}\sqrt{q_i q_j}
                     \tanh(\varphi_i-\varphi_j)\sin(\theta_i-\theta_j).
$$
在未改动的条件圆周图里，分母 $\langle\cos D\rangle$ 严格正，且对任何实列 $w$，
$$
          \boxed{\quad
                w^{\mathsf T} B w
                  =\frac{\left\langle
                       |\sum_i w_i z_i|^2\cos D\right\rangle}
                            {R^6 g_R\langle\cos D\rangle} .
                  \quad}                                             \tag{4}
$$
事实上将边作用再加 $\mathrm iD$，每个有向角步的系数由 $J_{ij}$ 改为
$J_{ij}h_{ij}\exp(\varphi_i-\varphi_j)$，反向取相反号的差。无源流中指数比逐点抵消，故分母是新旧两个正配分的比。插入 $z_i\bar z_j$ 后指数比只剩 $\exp(\varphi_j-\varphi_i)$。交换两端，按实列求和便得 (4)。这里不能直接令 $\cos D$ 换成一，(1) 表明在 W 的假设下，即使梯度只有 $O(R^{-1})$，它仍须产生任意多个负方向。
