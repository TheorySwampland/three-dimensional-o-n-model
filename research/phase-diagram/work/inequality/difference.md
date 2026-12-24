# 两点差的协方差方向控制每个次数

以下是研究推导，待复核。沿用[部分置换](chain.md)的 $\alpha=N/2$，但允许 $N=2$。上一页是相邻次数之比在部分区间内的正号。这里证明单个系数的同向变化覆盖全部次数，并给出相邻响应的具体比较对象。

## 协方差中的一条边

令 $g_x\in\mathbb R^N$ 为有限点集上的中心高斯向量，协方差 $A_{xz}I_N$，$A\succeq0$。各点给非负整数 $m_x$。令 $u\in\mathbb R^N$，$y=|u|^2/2$，置
$$
 f_x=|g_x+u|^2/2,\qquad F_m(A;y)=\mathbb E\prod_x f_x^{m_x}.
$$
在矩阵中按 $m_x$ 重复指标后，这就是[开链多项式](chain.md#共同平移和开链)的 $F$。对不同点 $x,z$，记 $b=e_x-e_z$，$D_b$ 是沿 $bb^{\mathsf T}$ 的一次微分。设 $m_x=m_z=h\ge1$，则
$$
 \boxed{\begin{aligned}
 D_b F_m(A;y)={}& h(\alpha-1)(F_{m-e_x}+F_{m-e_z})\\
 &+h^2\,\mathbb E\!\left[\frac{|g_x-g_z|^2}{2}
                    \prod_l f_l^{m_l-\mathbf1_{l=x}-\mathbf1_{l=z}}\right].
 \end{aligned}}                                                       \tag{1}
$$
两项作为 $y$ 的多项式，每个系数都非负。这不要求 $A$ 逐项非负。若某端没有指标，则只剩另一端 $l$ 的 $m_l(m_l+\alpha-1) F_{m-e_l}$，两端都空时为零。

由高斯微分公式，$D_b$ 作用等于在期望内取 $\frac12\sum_{a=1}^N(\partial_{g_x^a}-\partial_{g_z^a})^2$。两处分别作用的项是 $h(h+\alpha-1)(F_{m-e_x}+F_{m-e_z})$，混合项用
$$
 (g_x+u)\cdot(g_z+u)=f_x+f_z-|g_x-g_z|^2/2
$$
合并即得 (1)。此计算可逐 Wick 配对，允许协方差奇异。

**为什么每阶都非负。** 取 $u$ 在一固定二维平面上转动，整个期望由旋转对称不变。固定 $g$ 后，用 $w_x$ 表示 $g_x$ 在这两轴上组成的复数除以 $\sqrt2$，$r_x$ 为其余轴模方的一半。则
$$
                    f_x=|w_x+\sqrt y e^{\mathrm i\theta}|^2+r_x .
$$
任意多这样的因子相乘，先选择取 $r_x$ 的部分，余下是关于 $\sqrt y e^{\mathrm i\theta}$ 的一个多项式的模方。对 $\theta$ 平均得到各项系数模方乘对应的 $y$ 次幂。额外的 $|g_x-g_z|^2/2$ 与角度无关，故结论仍成立。这个步骤也覆盖奇数 $N$。不需要把全部实轴两两组成复平面。

## 偶环面的真实系数

在[温度矩阵](chain.md#哪个次数给出原模型)中，令 $m_x=m$，$A=B_\beta/m$，$n=mV$。写 $a_j=[y^{n-j}]F_m(A;y)$。若 $0\le\beta\le m/3$，则
$$
              \boxed{\qquad -\partial_\beta a_j\ge0
                                  \quad(0\le j\le n).\qquad}          \tag{2}
$$
事实上 $-\partial_\beta A=(B_\beta-B_\beta^2)/(m\beta)$，行和为零。记 $P$ 为最近邻邻接阵，$t=\beta/(2m)$，则
$$
 B_\beta^2-B_\beta=\frac1{(1+6t)^2}
     \sum_{l\ge0}(l-6t)\left(\frac{t P}{1+6t}\right)^l .
$$
故 $6t\le1$ 时非对角元均非负。于是 $-\partial_\beta A$ 是各 $bb^{\mathsf T}$ 的非负和，权为 $w_{xz}=(B_\beta^2-B_\beta)_{xz}/(m\beta)$，每个无序点对只计一次。$\beta=0$ 取连续极限。将 (1) 按这些权求和即得 (2)。任意固定的正紧温区都允许把 $m$ 取得足够大后使用。

## 在零条与一条开链之间

置 $D(y)=-\partial_\beta F_m(A;y)$。令 $p_0=a_n$，$p_1=a_{n-1}$，$d_0=D(0)$，$d_1=D'(0)$。则
$$
        \partial_\beta\log\frac{p_1}{p_0}
                    =\frac{d_0}{p_0}-\frac{d_1}{p_1}.                 \tag{3}
$$
在 (2) 的温区，右侧的两项非负，可以在两者中使用相同的正权测试。令 $\Psi$ 为满足 $\mathbb E\Psi>0$ 的以下任一种非负权
$$
     \prod_l (|g_l|^2/2)^{m_l-\mathbf1_{l=x}},\qquad
     \frac{|g_x-g_z|^2}{2}
                     \prod_l (|g_l|^2/2)^{m_l-\mathbf1_{l=x}-\mathbf1_{l=z}} .
$$
把原权也记为 $\Psi_0=\prod_l (|g_l|^2/2)^{m_l}$。记 $\mathbb E_\Psi$ 为给原高斯律乘权并归一。对上述三种权，若 $G_\Psi(y)=\mathbb E\Psi(g+u\mathbf1)$，则
$$
       \frac{G'_\Psi(0)}{G_\Psi(0)}
       =\frac{m^2}N\mathbb E_\Psi\left|\sum_x g_x\right|^2-m V.        \tag{4}
$$
确实 $A^{-1}\mathbf1=m\mathbf1$，故高斯均值平移只给 $\exp(m u\cdot\sum g_x-mVy)$。再用内部旋转对称并取一次 $y$ 系数。按 (1)，$d_1/d_0$ 在 $d_0>0$ 时是 (4) 对前两类权的凸组合，各项权重为该项在 $D(0)$ 所占的比例。$p_1/p_0$ 则为原权的 (4)。

要使 (3) 非负，还需证明这个凸组合不超过原读数。这一比较用到带 $|g_x-g_z|^2$ 的因子，与只在两个点各删一次球面幂不同。(2) 确定了两个响应各自的方向，尚未确定差的方向。
