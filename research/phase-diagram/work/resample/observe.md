# 只观察与一张条件响应表正交的高斯方向

研究推导，待复核。取[两块分量的半径分配](../fieldpower/reveal.md#三根轴和一个有序坐标)，先给定 $\mathcal H_0$，称所得 $t\in[0,1]^V$ 的条件律为 $\mu$。它有严格正的连续密度 $p$，满足 FKG 格条件。以下同样可取其中四轴版本。记 $f=\sum_i x_i,\ g=\sum_i y_i$，则 $f,-g$ 均逐坐标严格递增，场强严格正。

## 保持一项均值的仿射线

取 $F=f$ 或 $f-g$。存在随机概率测度 $\nu$，使
$$
 \boxed{\qquad
      \mathbb E\nu=\mu,\qquad \nu(F)=\mu(F),\qquad
      \dim\operatorname{aff}(\operatorname{supp}\nu)\le1.
      \qquad}                                                       \tag{1}
$$
其中 $\mathbb E$ 只平均分解时引入的随机性。若非单点，则 $\nu$ 支撑在一条与立方体相交的直线上，写成 $t=l+rn$，$n\ge0,\ |n|_2=1,\ l\perp n$。条件线密度在整条交段上正比于
$$
                p(l+rn)\exp(b r-\lambda r^2/2),\qquad\lambda\ge0   \tag{2}
$$
其中 $b,\lambda$ 有限，可随机。对单点情形，下面所有含条件协方差的项均取零。

特别，若用 $F=f$，对所有 $i$ 同时保留精确的一阶等式
$$
 \begin{aligned}
   \operatorname{Cov}_\mu(f,t_i)
      &=\mathbb E\big[n_i\operatorname{Cov}_\nu(f,r)\big],\\
   -\operatorname{Cov}_\mu(f,g)
      &=\mathbb E[-\operatorname{Cov}_\nu(f,g)] .
 \end{aligned}                                                       \tag{3}
$$
对 $F=f-g$，第一行改用 $F$，第二行改为左侧等于右侧减去 $\operatorname{Var}(\nu(f))$。这直接由全协方差公式得到。若只保留一个局部响应，也可把 $F$ 换成 $x_j$，见下文不需要严格递增的处理。

## 连续观察

为具体构造 (1)，先取逐坐标严格递增的 $F$。令 $W_s$ 是 $V$ 维标准布朗运动，取初值 $A_0=0,\ b_0=0$，在时刻 $s$ 置
$$
 \begin{aligned}
    d\mu_s(t)&\propto p(t)\exp(b_s\cdot t-t^\mathsf T A_s t/2)\,dt,\\
    m_s&=\mu_s(t),\qquad u_s=\operatorname{Cov}_{\mu_s}(t,F),\\
    P_s&=I-\frac{u_s u_s^\mathsf T}{|u_s|_2^2},\\
    dA_s&=P_s\,ds,\qquad db_s=P_s(dW_s+m_s\,ds).
 \end{aligned}                                                       \tag{4}
$$
当 $A_s$ 的非对角元非正时，$\mu_s$ 满足格条件，故 $u_s$ 各坐标非负。每一坐标都严格正，因为给定其余坐标时一维条件协方差严格正，余下由正关联及条件随机序给非负项。于是 $P_s$ 的非对角元非正，$A_s$ 始终保有该符号。比如可先在系数中把 $A$ 的非对角元取与零的较小值，得到局部 Lipschitz 的系数，所解路径自动满足原方程。投影及漂移有界，因而强解延至所有有限时间。

直接对归一密度用 Itô 公式，对任何有界测试 $\phi$ 得
$$
       d\mu_s(\phi)=\operatorname{Cov}_{\mu_s}(\phi,t)^\mathsf T
                                                      P_s\,dW_s .  \tag{5}
$$
确实 $d[b]_s=P_s\,ds$ 取消了指数中 $A$ 的微分，归一化的交叉项取消 $P_s m_s\,ds$。因此 $\mu_s(F)$ 沿路径恒定。对可数稠密连续测试使用有界鞅收敛，得概率测度弱极限 $\nu$ 及 (1) 的前两式。

写 $C_s=\operatorname{Cov}_{\mu_s}(t,t)$。对 $m_s$ 各坐标平方取期望可得
$$
           \mathbb E\int_0^\infty
                 \operatorname{Tr}(C_s P_s C_s)\,ds\le V .
$$
被积式至少是 $C_s$ 除最大特征值以外的特征值平方和。因 $C_s$ 几乎处处收敛，极限秩至多一，得 (1)。若非单点，极限协方差各项非负，故可取上述非负方向 $n$。

## 终端密度

非单点情形下 $u_s\to n\operatorname{Cov}_\nu(r,F)$，其中标量严格正。故 $P_s\to I-nn^\mathsf T$。由 (4) 及有界扩散系数下鞅的强大数律，
$$
         A_s/s\to I-nn^\mathsf T,\qquad b_s/s\to l.
$$
取 $A_s$ 的最小特征值 $\lambda_s$ 及相应单位向量 $n_s\to n$，在充分大的 $s$ 该特征值简单。在 $n_s^\perp$ 上把二次式配方，得均值为该子空间限制逆算子作用于 $b_s$ 正交投影、协方差为同一逆算子的高斯变量 $Z_s$。其均值趋于 $l$，协方差趋零。故 $r_s=n_s\cdot t$ 在 $\mu_s$ 下的密度正比于
$$
       \exp\big((b_s\cdot n_s)r_s-\lambda_s r_s^2/2\big)
                            \,\mathbb E_Z[p(r_s n_s+Z_s)] ,
$$
其中 $p$ 在立方体外延拓为零，$\mathbb E_Z$ 仅平均所写高斯变量。若 $V=1$，正交子空间读成零维。

几乎必然 $\nu$ 不给立方体边界质量，因为其平均是 $\mu$。最后那个期望在交段内部各紧子段一致趋于 $p(l+rn)$，在交段外几乎处处趋零，且全程有界。若 $\lambda_s+|b_s\cdot n_s|$ 无界，取发散子列并用此量除指数中的二次式，再取子列使系数收敛。所得为非常数凹二次式或非常数线性式。交段内部任何不最大化该式的点均有一个邻域，其概率相对另一紧子段指数趋零。最大点至多一个，而极限在开交段内且非单点，矛盾。故两参数有界，取收敛子列用有界收敛得 (2)。

对仅连续不减的 $F$，可对 $F+\epsilon\sum_i t_i$ 作上述构造并取随机概率测度的弱极限，得到 (1) 和对应的全协方差等式。秩至多一及协方差逐项非负都是闭条件，故仍可选非负方向。这样无需为局部响应另证严格递增。此极限论证本身未要求也未给出 (2)。

## 可用的正测度

取 $F=f$。在线上写
$$
     k_\nu(r)=\operatorname{Cov}_\nu(f,\mathbf1_{\{n\cdot t>r\}})
                          \ge0,\qquad
     \int \Phi\,d\eta_i=\mathbb E\int n_i k_\nu(r)\Phi(l+rn)\,dr .
$$
这些正测度有
$$
 \begin{aligned}
    \eta_i(1)&=\operatorname{Cov}_\mu(f,t_i),\\
    \operatorname{Cov}_\mu(f,\Phi)&=\sum_i\eta_i(\partial_i\Phi).
 \end{aligned}                                                       \tag{6}
$$
只要 $\Phi$ 连续可微就可沿直线积分。平均掉 $\mathcal H_0$ 后各质量至多 $C M^2/h$，由[单阈值一阶界 (1)](../fieldpower/reveal.md#三根轴和一个有序坐标)在未读任何 $t$ 的时候对阈值积分即可。

在四轴版本中，给定 $\mathcal H_0$ 后 $a_i=d_i^2t_i,\ b_i=d_i^2(1-t_i)$，第二圆周上单位角的二次谐波均值记为 $Q_i^B$。由[圆周局部导数 (3)–(5)](../disorder/average.md#微分后的路径传播)，有 $-h\partial_i g\le C Q_i^B/(1-t_i)$。故待估的交叉协方差可用
$$
             -h\operatorname{Cov}_\mu(f,g)
                   \le C\sum_i \eta_i\big(Q_i^B/(1-t_i)\big)
$$
控制，端点取连续极限。为得到 $1/3$，还需在 $\eta_i$ 上给这个条件角量一个平均的额外 $M^2$ 因子。$\eta_i$ 不等于质量相同的原测度，(1) 也没有保证它相对原测度的随机序。
