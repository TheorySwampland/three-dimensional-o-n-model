# 平方标记高斯场的回归核

设 $N=2\alpha\ge2$ 为整数，有限指标集上 $D$ 实对称正定且非对角元非正，$A=D^{-1}$。取 $N$ 列独立的 $N(0,A)$ 实高斯，行向量为 $X_i$，用 $\prod_{x\in S}|X_x|^2$ 重权并归一，记期望为 $\mathbb E_S$。允许标记重复，删去一个标记只降一次幂。写
$$
       K^S_{ij}=\frac1N\mathbb E_S X_i\cdot X_j,\qquad
       \gamma^S_{ij}=K^S_{ij}/K^S_{jj}.
$$
本页给出无条件的回归比较，再用逐次删标给出两键正关联的一个有限递推。末段所需的符号仍待证明。

## 任意一个中点

对每个 $i,j,x$ 有
$$
 \boxed{\quad
       K^S_{ij} K^S_{xx}\ge K^S_{ix}K^S_{xj},\qquad
       \gamma_{ix}^{S+x}\le\gamma_{ix}^S.
 \quad}                                                               \tag{1}
$$

**实场的两个性质。** 取任意标记模型，给它一个沿第一轴的实场 $h\ge0$，记均值第一分量为 $m_i(h)$。下面用到
$$
 \begin{aligned}
 \mathbb E_h X_i\cdot X_j &\ge m_i(h)m_j(h),\\
 R\longmapsto m_i(Rh)/R&\quad\text{在正半轴不增}.
 \end{aligned}                                                       \tag{2}
$$

先证第一式。使用 $z_i=X_i^1+\mathrm i X_i^2$，正源 $p_i z_i+q_i\bar z_i$，在 $p_i=q_i=h_i/2$ 读数。配分有一个实稳定的两类变量逼近，且每个单项式的 $p$ 总次数和 $q$ 总次数相等。具体地，先完成平方，去掉常数后为
$$
 e^{2p^\top A q}\,
   \mathbb E\prod_{x\in S}
   \left[(X_x^1+(A(p+q))_x)^2+(X_x^2+\mathrm i(A(p-q))_x)^2
                                    +\sum_{\ell>2}(X_x^\ell)^2\right].
$$
多项式部分在各源实部严格正时无零点。用[根多项式的构造](wave-root.md)，允许同一二次因子重复，将第一、第二均值写成 $\mathrm i x_0,x_1$。此时 $\operatorname{Im}(-x_0)>|\operatorname{Im}x_1|$，由锥管无零性和共轭性可知。相位旋转给出次数条件，实系数可由翻转第二轴得到。指数用 $\prod_{ij}(1+2A_{ij}p_iq_j/k)^k$ 逼近。

对每个逼近 $P$，取整数 $k_j$ 足够大使
$\prod y_j^{k_j}P(p,1/y)$ 为多项式。它实稳定，因为 $P(p,1/y)=P(-\mathrm i p,\mathrm i/y)$ 且右边在各变量上半平面无零点。实稳定多项式在非零实点的对数绝对值对不同变量的混合偏导非正。只须固定其余变量为实，对二元因子按第二变量求根，实根随第一变量不增，再对第二变量的对数导数求导即可。取单因子并避开判别式为零的有限点后此论证直接成立，退化由连续性处理。倒转 $q$ 消掉一个负号，故对正源有 $\partial_{p_i}\partial_{q_j}\log P\ge0$。传到极限再取上述实场，得到第一分量协方差与第二分量协方差之和非负。其余横分量之间同轴二点各自非负，因为条件于绝对值及其余坐标后，其符号为零场铁磁 Ising 系统。于是 (2) 第一式成立。

对第二式，令第一轴的高斯场为 $\mathrm i t h$，完成平方得到指数乘关于 $t$ 的实根偶多项式 $p(t)$。先取 $h$ 各点严格正，保证最高项不为零。在 $h$ 所给方向之外再用第一轴的 $\mathrm i s e_i$ 扰动，去掉高斯指数后记相应二元多项式为 $P(t,s)$。它仍为实稳定多项式，因为 $A h>0$ 且 $A e_i\ge0$。故
$$
     \frac{\partial_s P(t,0)}{p(t)}
       =\sum_{\nu}\omega_\nu
        \left(\frac1{t-t_\nu}+\frac1{t+t_\nu}\right),
              \qquad t_\nu>0,\quad\omega_\nu\ge0 .
$$
确实在 $t$ 上半平面时左侧虚部非正，由关于 $s$ 求根得到。它是真分式，故实极点只能为单极且留数非负。奇性配对了两侧的极点。取 $t=-\mathrm i R$，加回高斯项后
$$
           m_i(Rh)/R=(Ah)_i+\sum_\nu\frac{2\omega_\nu}{R^2+t_\nu^2}.
$$
一般非负 $h$ 由逼近得到。

**条件分解。** 给定 $X_x=R e_1$，其余点仍是标记高斯模型，实场为 $R(-D_{jx})_{j\ne x}\ge0$。记 $f_i(R)=m_i/R$ 为该条件下第一分量均值与 $R$ 的比值，并取 $f_x=1$。由 (2)，$f_i$ 不增且条件点积均值至少为 $R^2 f_i(R)f_j(R)$。用 $R^2$ 倾斜半径分布，记为 $\lambda$。整体旋转不变性和单变量正关联给
$$
          K^S_{ij}/K^S_{xx}\ge \lambda(f_i f_j)
             \ge\lambda(f_i)\lambda(f_j)
             =\gamma^S_{ix}\gamma^S_{jx}.
$$
再以 $R^2$ 倾斜一次只会减小 $\lambda(f_i)$，得到第二个结论。

## 一次分部与最小值原理

固定任意 $d\ge0$，将 $D$ 换成 $D-tdd^\top$，记在零处的导数
$$
 F^S_{ij}=\frac1{2N}\operatorname{Cov}_S
       \left(X_i\cdot X_j,\left|\sum_k d_k X_k\right|^2\right),\qquad
      U=Ad,\qquad H^S=K^S d .
$$
对 $X_i$ 的每一分量用高斯分部，导数落在 $X_j$ 或一个平方标记上，再对 $t$ 求导，给出
$$
\begin{aligned}
 K^S_{ij}
   &= A_{ij}+\sum_{x\in S}\frac{A_{ix}}\alpha\gamma^{S-x}_{jx},\\
 F^S_{ij}
   &= U_i H^S_j+\sum_{x\in S}\frac{A_{ix}}{\alpha K_{xx}^{S-x}}
             \left(F^{S-x}_{xj}-\gamma^{S-x}_{jx}F^{S-x}_{xx}\right).
\end{aligned}                                                        \tag{3}
$$
第一式可从 $K^\varnothing=A$ 递推，特别给 $K^S\ge A$ 逐项成立。第二式中 $U_iU_x$ 的各项用第一式求和。基准值为 $F^\varnothing=UU^\top$。

令 $m_i$ 为 $S$ 中 $i$ 的重数，$J_{ij}=-D_{ij}$ 于 $i\ne j$。对同一点先用 (3) 乘 $D$ 取对角再微分，得到
$$
  (D K^S)_{ii}=1+m_i/\alpha,\qquad (D F^S)_{ii}=d_i H^S_i .
$$
略去跨连通分支的零项，记 $g_{ij}=F^S_{ij}/K^S_{ij}$。因而
$$
   (1+m_i/\alpha)g_{ii}
      =d_i H^S_i+\sum_{j\ne i} J_{ij}K^S_{ij}(g_{ij}-g_{ii}).         \tag{4}
$$
在每条正强度边上，若能证明
$$
                    g_{ij}\ge \min(g_{ii},g_{jj}),                    \tag{5}
$$
则在 $g_{ii}$ 全局最小的点用 (4)，右侧非负，所以所有 $F^S_{ii}\ge0$。若 (5) 适用于一切图和标记，取 $d=e_j$ 即得[主子矩阵判据](../continuity/permanent.md#等价定理)，从而推出同分量的球面两键正关联。只需更强的归一化二点
$K_{ij}/\sqrt{K_{ii}K_{jj}}$ 在上述变化下不减，也可得到 (5)。未证明这两种比较。

例如，若将 (5) 的右端改成 $g_{ii}$ 并要求边的两种顺序都成立，结论已假。取
$$
    A=\begin{pmatrix}1&1\\1&b\end{pmatrix},\qquad b>1,\qquad
    d=e_1,\quad S=\{2\}.
$$
此时 $U=\mathbf1$，$K_{12}=1+1/\alpha$，$K_{11}=1+1/(\alpha b)$，
$g_{12}=1$，
$g_{11}=(1+2/(\alpha b)-1/(\alpha b^2))/(1+1/(\alpha b))>1$。

## 回归投影的有序乘积

将有重标记视作不同标签。对标记 $x$ 和剩余集 $T$ 定义
$$
      P_x^T=I-\frac{K^T_{\cdot x}e_x^\top}{K^T_{xx}}.
$$
(1) 给 $P_x^T K^T$ 逐项非负。记 $\rho=(x_1,\ldots,x_m)$ 为 $S$ 中任意非空无重复标签有序列，$S_l=S-\{x_1,\ldots,x_l\}$。置
$$
        L(\rho)=P_{x_1}^{S_1}\cdots P_{x_m}^{S_m},\qquad
        w_i(\rho)=\prod_{l=1}^m
      \frac{A_{x_{l-1}x_l}}{\alpha K_{x_l x_l}^{S_l}},\qquad x_0=i.
$$
由 (3) 反复代入，从列 $F^S_{\cdot i}$ 展开，得到
$$
 \boxed{\qquad
      F^S_{\cdot i}=U_i H^S+\sum_{\rho} w_i(\rho)\,U_{x_m}
                                        L(\rho)H^{S_m}.
 \qquad}                                                             \tag{6}
$$
且 $H^S_i=U_i+\sum_\rho w_i(\rho)U_{x_m}$，同样由 (3) 第一式递推。只需取 $A$ 使 $D\mathbf1\ge0$ 且令 $d=D\mathbf1$，就可归一到 $U=\mathbf1$。事实上 $U>0$ 时将 $X_i$ 除以 $U_i$，精度按正对角合同改变，$d_i$ 变为 $U_i d_i$，恰为新精度的行和，所得 $g_{ij}$ 不变。一般情形先将 $d$ 扰动为严格正。

归一后 $F^S_{ii}=1+\sum_\rho w_i(\rho)(1+(L(\rho)H^{S_m})_i)$。尽管单投影作用于末端时给非负值，两次就可能小于 $-1$。仍取上例的 $A,d$，改为 $S=\{1,2\}$，$i=2$，$\rho=(1,2)$。则
$$
   (L(\rho)\mathbf1)_2
     =-\frac{(1+1/\alpha)(1-1/b)}{1+1/(\alpha b)}<-1
                     \qquad (b>\alpha+2).
$$
因此 (6) 的逐条路径非负不足以直接完成该比较。
