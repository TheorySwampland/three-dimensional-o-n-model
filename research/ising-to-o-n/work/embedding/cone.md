# 端角比较的最大值原理

在有限非负耦合 XY 图上，选两个不交顶点集 $A,B$。$A$ 上给定端角 $\theta$，$B$ 上或者全固定到角零（$P$），或者逐点自由（$F$）。其余各点都自由。允许额外非负的角零外场。写
$$
 F_B(\theta)=\log\frac{Z_P(0)Z_F(\theta)}{Z_F(0)Z_P(\theta)}.
$$

**定理。** 若各 $|\theta_i|\le \varepsilon_i\le\pi/2$，则
$$
 \boxed{\qquad
 0\le F_B(\theta)\le F_B(\varepsilon).
 \qquad}                                                       \tag{1}
$$
特别地，在没有额外外场时令 $T$ 为 $A$ 相对 $B$ 的共同角曲率，即 $A,B$ 全固定到零时的总端荷 $Q_A$ 的方差。此时
$$
 F_B(\theta)\le F_B(\|\theta\|_\infty\mathbf1)
 \le \tfrac12 T\|\theta\|_\infty^2
 \qquad(\|\theta\|_\infty\le\pi/2).                            \tag{2}
$$
共同角的估计来自[相位上界](phase.md)，因为自由 $B$ 时共同转动 $A$ 不改变配分函数。与对两个配分函数分别用相位界不同，(2) 不支付 $A$ 内各个强相互作用的代价。

## 两个实分量的比较

先删去 $A$，把 $A$ 的作用记为其余点上的实二维外场 $(h_x,t_x)$。$A$ 内部边和只在 $A$ 上的外场对同一 $\theta$ 的比值完全消去。即使 $A,B$ 间有直接边，也只需把这些边算进 $B$ 上的外场。先把 $P$ 换成 $B$ 上外加纵场 $H\ge0$，所有点均自由积分，记
$$
 R_H(h,t)=\frac{Z(h+H\mathbf1_B,t)}{Z(h,t)}.
$$
以下在 $h\ge0$ 的条件下证明
$$
 R_H(h,t)\ge R_H(h,|t|),
 \qquad
 R_H(h',t')\ge R_H(h,t)\quad
     (h'\ge h\ge0,\quad 0\le t'\le t).
                                                                    \tag{3}
$$
这里各向量按坐标比较。

令 $r_x=\sin^2\phi_x$，$a_x=\sqrt{1-r_x}$，$b_x=\sqrt{r_x}$。给定 $r$，余弦和正弦的符号为两个条件独立的 Ising 模型，耦合分别为 $J_{xy}a_xa_y,J_{xy}b_xb_y$，场为 $h_xa_x,t_xb_x$。以 $Z_I(u;f)$ 表示幅度 $u$ 对应的 Ising 配分函数，含场 $f_x u_x$。在 $h,t\ge0$ 时，$r$ 的律
$$
 Z_I(a;h)Z_I(b;t)\prod_x\frac{dr_x}{\pi\sqrt{r_x(1-r_x)}}
$$
归一化后满足 FKG。事实上 $\log Z_I(u;f)$ 对任意两个不同幅度的混合二阶导数非负。链式法则的一阶项是非负耦合乘 Ising 二点函数，二阶项是带非负系数的单项式协方差，由 Griffiths 第二不等式非负。两个幅度向量中，每个向量对 $r$ 均按同一方向单调，故混合导数的符号保留。这给出格条件，可先在开方有界远离零的截断区间用离散网格近似，再取极限。

同一导数论证给 $\partial_{u_x}\partial_{f_y}\log Z_I(u;f)\ge0$。因此增加纵向非负场时，$r$ 的密度比递减，增加横向非负场时递增。由 FKG 得相应的随机序。再用
$$
 \partial_{h_x}\log Z(h,t)
 =\mathbb E_{h,t}[a_x\langle\sigma_x\rangle_{a;h}],
 \qquad
 \partial_{t_x}\log Z(h,t)
 =\mathbb E_{h,t}[b_x\langle\sigma_x\rangle_{b;t}],
$$
其中括号内分别为相应条件 Ising 期望。前一被积函数随 $r$ 递减且随 $h$ 递增，后一随 $r$ 递增且不直接含 $h$，仍由 Griffiths 不等式得到。把 $h+H\mathbf1_B$ 和 $h$ 处的导数相减，给 (3) 的第二个结论。

为处理横场的符号，令
$$
 U_t(r)=\frac{Z_I(b;t)}{Z_I(b;|t|)}.
$$
此函数关于 $r$ 递减。具体地，加入一个幽灵顶点，边强度为 $|t_x|b_x$，这些边上的偏好符号为 $\operatorname{sgn}t_x$，其余边偏好正号。将每条 Ising 边的权写为
$$
 e^{-K}\left(1+(e^{2K}-1)\mathbf1_{\sigma_i\sigma_j=s_{ij}}\right).
$$
展开后 $U_t$ 是正耦合随机簇模型下所有开边的符号约束可同时满足的概率。约束可满足是开边集的递减事件，所有边强度随 $r$ 不减，故由随机簇单调性得所称结论。随两种纵向场各自取均值得
$$
 \frac{R_H(h,t)}{R_H(h,|t|)}
 =\frac{\mathbb E_{h+H\mathbf1_B,|t|}U_t(r)}
        {\mathbb E_{h,|t|}U_t(r)}
 \ge 1 .
$$
于是 (3) 得证。

## 回到端角

设额外角零场为 $h^0$。按 $A$ 给定的角，
$$
 h_x(\theta)=h_x^0+\sum_{i\in A}J_{xi}\cos\theta_i,
 \qquad
 t_x(\theta)=\sum_{i\in A}J_{xi}\sin\theta_i .
$$
于是 $h(\theta)\ge h(\varepsilon)\ge0$ 且 $|t(\theta)|\le t(\varepsilon)$。由 (3)，$R_H(h(\theta),t(\theta))$ 不小于 $R_H(h(\varepsilon),t(\varepsilon))$。将比值除以 $I_0(H)^{|B|}$ 并令 $H\to\infty$，得到 (1) 的上界。下界是[实相位 Rayleigh 单调性](../walsh/finite/opposite.md#任意相位)在加上 $B$ 的角零钉扎时的应用。

当 $A$ 的角按某一非负权共同积分时，设 $\nu_F$ 是以 $Z_F(\theta)$ 重加权后的概率律。则放开 $A$ 产生的混合对数代价恰为
$$
 -\log\mathbb E_{\nu_F}e^{-F_B(\theta)}.
$$
故若 $0\le s\le\pi/2$，该代价至多
$$
 \tfrac12 T s^2-\log\nu_F\{\|\theta\|_\infty\le s\}
$$
（无额外场）。这一步只需一个单面角事件。要得到按点二次平均的改进，还需把 (2) 的一致范数换成有空间权重的估计。
