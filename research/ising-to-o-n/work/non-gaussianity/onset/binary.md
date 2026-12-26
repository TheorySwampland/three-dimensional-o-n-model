# 每点一个符号就够的振幅试验

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，$N=3,4$ 在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的偶周期热力学极限。以下有限图计算也用于两块各一轴的 XY。把[两块一次投影](../symmetric/projection.md)改为每个位置取一次正反号。后面的多项式只需不重复的位置表。

## 一次报告

按所引页取两个颜色块，各有 $d,e\in\{1,2\}$ 根轴。$X,Y$ 各取一根实际自旋轴，$q_i$ 为第一块的平方振幅减去 $d/N$。非负有限窗 $f$ 取 $\mathbb E X_f^2=1$。在有限图上写
$$
   F=d\,\mathbb E[X_f^2\mid q],\qquad
   G=-e\,\mathbb E[Y_f^2\mid q],\qquad
   D=\operatorname{Cov}(F,G)=de(1-\mathbb E X_f^4/3),\quad
   h_i=\operatorname{Cov}(F,q_i)=\operatorname{Cov}(G,q_i).
$$
所引页给出这些等式、$F,G$ 递增以及 $q$ 的 FKG 格条件。取有限点集 $I$，给定自旋后独立抽 $O_i=\pm1$，
$$
           \Pr(O_i=y\mid q)=\tfrac12(1+\theta_i q_i y),
                          \qquad 0<\theta_i\le1/2 .
$$
帽表示给定全部报告的均值。对 $U=F,G$ 记
$g_i^U=\mathbb E\operatorname{Cov}(U,q_i\mid O)$。则
$$
 \boxed{\qquad
      0\le g_i^U\le h_i,\qquad
      \sum_{i\in I}\theta_i^2 g_i^F g_i^G
                               \le C D(1+\log_+(8/D)) .
     \qquad}                                                       \tag{1}
$$
在 $D=0$ 取右侧为零。非负 $w_i$ 满足 $H=\sum_I w_i q_i$ 方差一。令 $J=X_f^2-Y_f^2$，得
$$
 \boxed{\quad
    \mathbb E[\widehat J\widehat H]\ \ge\
      \frac{\sum_i w_i h_i -
         C\big(\sum_i w_i^2/\theta_i^2\big)^{1/2}
                       \sqrt{D(1+\log_+(8/D))}}{\max(d,e)} .
       \quad}                                                      \tag{2}
$$

## 一阶系数

任意排序，依次用独立标准正态 $Z_i$ 产生报告。给定前缀 $\mathcal H_i$ 以后，令 $p_i=(1+\theta_i\mathbb E[q_i\mid\mathcal H_i])/2$，当 $Z_i\ge\Phi^{-1}(1-p_i)$ 时取正号。$\Phi$ 是标准正态分布函数，$\phi=\Phi'$。每次给出一个新报告只作单点正权倾斜，从负号换成正号的密度比递增。故后验始终正关联，$p_i$ 对此前各报告递增，$\widehat F,\widehat G$ 均为 $Z$ 的逐坐标递增函数。按全协方差公式，
$$
 0\le\operatorname{Cov}(\widehat F,\widehat G)\le D,\qquad
      \mathbb E\operatorname{Cov}(U,q_i\mid\mathcal H_i)
                                    \ge g_i^U\ge0 .
$$
后式对空前缀也成立。

令 $p=p_i$。给定前缀，$\widehat U$ 在 $Z_i$ 的两个区间上的均值差就是给定新报告正、负时 $U$ 的后验均值之差。故
$$
 \begin{aligned}
   \mathbb E[Z_i\widehat U\mid\mathcal H_i]
       &=\phi(\Phi^{-1}(1-p))\,
          \frac{\theta_i}{2p(1-p)}
                          \operatorname{Cov}(U,q_i\mid\mathcal H_i)\\
       &\ge c\,\theta_i\operatorname{Cov}(U,q_i\mid\mathcal H_i),
 \end{aligned}
$$
因为 $1/4\le p\le3/4$。取期望，两函数的一次 Hermite 投影内积至少为 (1) 左端和式乘 $c^2$。方差由 Jensen 和磁四矩上界至多八，故[高斯一次投影 (2)](../symmetric/projection.md#两个递增函数的一次投影)给出 (1)。由塔式法则 $\widehat J=\widehat F/d+\widehat G/e$。将 $h_i-g_i^F,h_i-g_i^G$ 分别乘 $w_i/d,w_i/e$ 相加，利用
$$
       \sum_i w_i\min(g_i^F,g_i^G)
           \le\big(\sum_i w_i^2/\theta_i^2\big)^{1/2}
                             \big(\sum_i\theta_i^2g_i^F g_i^G\big)^{1/2}
$$
即得 (2)。固定 $I,f$ 后 (2) 只读有限位置和有限报告，故可先在偶周期图证明再取极限。

## 分离的两盒

令 $1<\rho<3/2$，在[外圈预测判据](../flux/appell.md#所需的估计)的二荷纪录、三维二叉分盒及末端点集上取 $b=b_R$，$Y_*=n_0 b^2$。$n_0$ 是所取的点数，$n_0\asymp R^{D_0}$，这里把所引页的计数维数记为 $D_0\in(2\rho,3)$。取该页的磁窗 $f$，与测量盒有固定比例的空带。在全部选点上 $h_i\gtrsim b$，且 $\sigma^2=\operatorname{Var}\sum_I q_i\asymp n_0^2 b^2$。后者的上界按所引页 (2) 求和，下界由 $F$ 的二阶上界和共同协方差。由 $b\gtrsim R^{-\rho}$ 有 $Y_*\to\infty$。

取 $w_i=1/\sigma$ 及 $\theta_i=\theta=\sqrt{\tau/Y_*}$，$\tau>0$ 先固定，$R$ 充分大。若沿某列 $D\to0$，则
$$
       \boxed{\qquad
          \liminf_R \mathbb E|\widehat J|\ge c_0>0
                           \quad\text{对每个固定 }\tau>0 .
                 \qquad}                                           \tag{3}
$$
常数可统一。事实上 $\sum w_i h_i\gtrsim1$ 且 $\sum w_i^2/\theta_i^2\lesssim 1/\tau$。由 (2) 及 $\|\widehat H\|_2\le1$ 得到二阶范数的下界。以普通磁矩上界控制 $\widehat J$ 的四阶范数，插值即可。

因而只须估计报告 $O$ 与一枚磁窗平方差 $J$ 的配对。若能令左侧先取上极限再送 $\tau\downarrow0$ 后为零，即得这类纪录上自身方差归一的四阶亏损有严格正下界。这个归约也允许把每个 $\theta_i$ 换成给定的较大数，不超过 $1/2$，因为独立反号可以还原原来的报告。
