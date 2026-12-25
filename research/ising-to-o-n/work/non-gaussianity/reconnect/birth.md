# 在无色圈上用生灭算子的平方检验能量方差

**研究推导，待复核。** 把[实能量方差与无迹二次型](../arrival/tree.md#任意有限分量)的比较写成一条无色圈不等式。测试可含原图没有的边。所需的负项只有不同圈之间的相互作用，二阶差分给一项可以保留的正补偿。本页给出等价式及一个逐态正性障碍，尚未在一般含圈图上证明目标比较。

## 一枚和两枚标记

有限零场铁磁单位球面图，整数 $N\ge2$，$\alpha=N/2$，原边强 $J_{ij}=J_{ji}\ge0$，允许零。取实对称矩阵 $H$，$J,H$ 对角均为零。取实对称无迹颜色矩阵 $Q$ 满足 $\operatorname{tr} Q^2=N$，记
$$
          A=\sum_{i<j}H_{ij}\,s_i\cdot s_j,\qquad
          B=\sum_{i<j}H_{ij}\,s_i^{\mathsf T}Q s_j .
$$
用 $\langle\cdot\rangle$ 表自旋期望。

每种圈 $\gamma=(i_1,\ldots,i_k)$ 为一张有序表，$k\ge2$，令 $i_{k+1}=i_1$，相邻位置不同。全部有序表各计一次。设 $p_i(\gamma)$ 为表中位置 $i$ 出现的次数，置
$$
          z_\gamma(t)=\frac{\alpha}{k\,2^k}
                     \prod_{l=1}^k(J_{i_l i_{l+1}}+t H_{i_l i_{l+1}}),
            \qquad z_\gamma=z_\gamma(0).
$$
以 $\eta_\gamma$ 为每种 $z_\gamma>0$ 的圈的重数，取总重数有限的表 $\eta$。圈律 $\pi$ 及其期望 $\mathbb E$ 由
$$
         n_i=\sum_\gamma p_i(\gamma)\eta_\gamma,\quad
         a_i=\alpha+n_i,\qquad
         \pi(\eta)=\frac1Z
             \prod_\gamma\frac{z_\gamma^{\eta_\gamma}}{\eta_\gamma!}
             \prod_i\frac1{(\alpha)_{n_i}}
$$
给出，$(a)_m=a(a+1)\cdots(a+m-1)$。对**全部**表 $\gamma$，包括 $z_\gamma=0$ 的表，写
$$
 \begin{aligned}
      b_\gamma&=\frac{z_\gamma}{\prod_i(a_i)_{p_i(\gamma)}},&
      h_\gamma&=\frac{z_\gamma'(0)}{\prod_i(a_i)_{p_i(\gamma)}},&
      k_\gamma&=\frac{z_\gamma''(0)}{\prod_i(a_i)_{p_i(\gamma)}} ,\\
      r_{\gamma\tau}
         &=\prod_i\frac{(a_i)_{p_i(\gamma)}(a_i)_{p_i(\tau)}}
                         {(a_i)_{p_i(\gamma)+p_i(\tau)}},&
      R_{\gamma\tau}&=1-r_{\gamma\tau},&
      Y&=\sum_\gamma h_\gamma .
 \end{aligned}
$$

有精确式
$$
 \boxed{\begin{aligned}
       \langle A\rangle&=\mathbb E Y,\qquad
                 \langle B^2\rangle=\mathbb E\sum_\gamma k_\gamma,\\
       \operatorname{Var}(A)-\langle B^2\rangle
             &=\operatorname{Var}_\pi(Y)-
                       \mathbb E\sum_{\gamma,\tau}
                                   R_{\gamma\tau}h_\gamma h_\tau .
 \end{aligned}}                                                   \tag{1}
$$
其中 $R_{\gamma\tau}=0$ 若两圈没有共点。$k_\gamma$ 按两枚有序标记在同一圈的两个不同步上计算。没有 $\smash{H_{ij}/J_{ij}}$ 的分母。

**验证。** 用独立标准 $N$ 维高斯向量 $g_i$ 先代替 $s_i$，沿边取对称颜色作用 $K_{ij}$。高斯配分的对数为
$$
       \sum_{k\ge2}\frac1{2k}
               \sum_{i_1,\ldots,i_k}\operatorname{tr}
                       (K_{i_1i_2}\cdots K_{i_ki_1})
$$
的形式幂级数，直接展开 $-\tfrac12\log\det(I-K)$ 即得。指数化后，一张圈表的每个顶点 $i$ 在高斯向量上次数为 $2n_i$。取回单位球面须逐项除以 $\mathbb E|g_i|^{2n_i}=2^{n_i}(\alpha)_{n_i}$，即上式的 $2^k$ 及圈律的顶点因子。取 $K_{ij}=(J_{ij}+tH_{ij})I$ 给原圈权及其标记。取 $K_{ij}=J_{ij}I+tH_{ij}Q$ 则一次标记的色迹为零，同圈两次标记的色迹仍为 $N$。对每步的强度用 $J_{ij}+|t|\,|H_{ij}|\max(1,\|Q\|)$ 放大，回到球面以后级数绝对可和，允许逐次取系数。特别 $Z$ 正是自旋配分。

每次开出一枚有标记的圈，原表的分母增加 $\prod_i(a_i)_{p_i(\gamma)}$。从两枚不同圈各取一次标记，两个分母合并时在分子多乘 $r_{\gamma\tau}$。这是两枚有编号的圈，即使表型相同也按不同圈处理。因此
$$
          \langle A^2\rangle=\mathbb E\left[\sum_\gamma k_\gamma+
                         \sum_{\gamma,\tau}r_{\gamma\tau}h_\gamma h_\tau
                                      \right].
$$
减去均值的平方得到 (1)。

## 生灭式

对圈表上的实函数 $u$，写 $u_\gamma=\Delta_\gamma u=u(\eta+\delta_\gamma)-u(\eta)$。带系数 $b_\gamma$ 的项只对 $z_\gamma>0$ 的表型计算。作用于有限支撑函数的算子为
$$
       Lu=\sum_\gamma b_\gamma u_\gamma
                 -\sum_{\gamma:\eta_\gamma>0}
                              \eta_\gamma u_\gamma(\eta-\delta_\gamma).
$$
因 $\pi(\eta)b_\gamma(\eta)=\pi(\eta+\delta_\gamma)(\eta_\gamma+1)$，其 Dirichlet 形式满足
$$
      \mathbb E[v(-L)u]=\mathbb E\sum_\gamma b_\gamma
                                    (\Delta_\gamma v)u_\gamma .
$$
每个出生率至多是空表处的值，空表处的总出生率至多为 $Z$。同样地 $Y$ 及 $\sum_\gamma |h_\gamma|$ 由空表单标记的绝对总量一致控制。总圈数有全部指数矩，可用加大固定倍数的全部边控制。故以下展开均可直接求和。

有
$$
 \begin{aligned}
       \mathbb E(Lu)^2
           ={}&\mathbb E\sum_\gamma b_\gamma u_\gamma^2
           +\mathbb E\sum_{\gamma,\tau} b_\gamma b_\tau
                           r_{\gamma\tau}(\Delta_\gamma\Delta_\tau u)^2\\
             &+\mathbb E\sum_{\gamma,\tau}
                          R_{\gamma\tau} b_\gamma b_\tau u_\gamma u_\tau .
 \end{aligned}                                                     \tag{2}
$$
确实把平方中的两次死亡分成同一圈及两枚不同圈。同一圈删去后给首项。其余各项都写在删掉所用死亡圈的底表上，记 $D=\Delta_\gamma\Delta_\tau u$。除公共的 $b_\gamma b_\tau$ 后，两次出生、两次死亡及交叉项之和为
$$
      u_\gamma u_\tau+r_{\gamma\tau}
                 \big[(u_\gamma+D)(u_\tau+D)
                   -u_\gamma(u_\tau+D)-u_\tau(u_\gamma+D)\big]
       = R_{\gamma\tau} u_\gamma u_\tau+r_{\gamma\tau}D^2 .
$$
这里用了 $b_\gamma(\eta+\delta_\tau)=b_\gamma(\eta)r_{\gamma\tau}$。

令 $g_\gamma=h_\gamma+b_\gamma u_\gamma$。可把比较精确化为
$$
 \boxed{\begin{aligned}
   \langle B^2\rangle-\operatorname{Var}(A)
       =\inf_u \mathbb E\left[
          \sum_\gamma b_\gamma u_\gamma^2
           +\sum_{\gamma,\tau} b_\gamma b_\tau
                    r_{\gamma\tau}(\Delta_\gamma\Delta_\tau u)^2
           +\sum_{\gamma,\tau} R_{\gamma\tau}g_\gamma g_\tau
                          \right] .
 \end{aligned}}                                                   \tag{3}
$$
下确界可只取有限支撑的实函数。因此若只想要 $\operatorname{Var}(A)\le C\langle B^2\rangle$，右边允许有 $-(C-1)\mathbb E\sum k_\gamma$ 的误差。

为证 (3)，先看 $L$ 在有限支撑函数上的像，其闭包为全部中心化二阶空间。若 $v\in L^2(\pi)$ 垂直于像，用每个单点的指示测试得 $Lv=0$ 逐态成立。各点的和绝对收敛，由细致平衡及总跳率的二阶矩即知。若所有边强为零，空间只有一点。否则，按总跳率乘 $\pi$ 后再归一化，给出离散跳链的平稳律，且 $v$ 关于此律可积。调和性及对 $\sqrt{1+v^2}$ 使用 Jensen，使每一条边的两端 $v$ 相等。任意圈表都可删回空表，故 $v$ 为常数，证明了稠密性。于是
$$
  \operatorname{Var}_\pi(Y)=
              \sup_u\big[-2\mathbb E(YLu)-\mathbb E(Lu)^2\big].
$$
因为 $\Delta_\gamma Y=-\sum_\tau R_{\gamma\tau}h_\tau$，代入 (1)、(2) 即是 (3)。

## 一次相交的正核和逐态障碍

在每张底表上置 $D_{\gamma\tau}=-\log r_{\gamma\tau}$，则
$$
   D_{\gamma\tau}=
       \sum_i\int_0^1
       (1-x^{p_i(\gamma)})(1-x^{p_i(\tau)})
             \frac{x^{a_i-1}}{(1-x)|\log x|}\,dx .
$$
这由展开 $(1-x^m)/(1-x)$ 并用两个幂的差除以 $|\log x|$ 积分得到，故 $D$ 半正定。逐项有
$$
         0\le D_{\gamma\tau}-R_{\gamma\tau}
                       \le \tfrac12 D_{\gamma\tau}^2 .
$$
所以 (3) 中可以删去最后一项，改付
$\tfrac12\mathbb E\sum D_{\gamma\tau}^2 |g_\gamma g_\tau|$ 作为下界的损失。这里的平方表示逐项平方。有限表型求和时直接由正核得到，所有表型的求和也成立，因为 $D_{\gamma\tau}\le C_N|\gamma|\,|\tau|$，带长度的固定次幂不影响绝对可和性。这个损失未利用重接，长圈多次经过同一区域时可能很大。

不能对每张底表直接断言 $R$ 半正定。取三点链 $i,j,k$，两条边都严格正。底表取很多枚 $j,k$ 的二步圈，令其数趋无穷。在边 $i,j$ 上取二步圈 $\gamma$ 及走两遍的四步圈 $\tau$。位置 $j$ 的比值趋一，位置 $i$ 的 $a_i=\alpha$。相应的二阶主子阵趋于
$$
       \begin{pmatrix}
        1/(\alpha+1)&2/(\alpha+2)\\
        2/(\alpha+2)&(4\alpha+6)/((\alpha+2)(\alpha+3))
       \end{pmatrix},
 \qquad
       \det=\frac{-2\alpha}{(\alpha+1)(\alpha+2)^2(\alpha+3)}<0 .
$$
因而固定充分大的有限重数就给出正概率的反例。甚至只看 (2) 的逐态二次式，把 $b_\gamma u_\gamma,b_\tau u_\tau$ 指定为上述负方向的坐标，其余一阶差分及全部二阶差分取零，再把 $J_{ij}$ 增大，第一项的对角代价趋零。对这里的一张底表，可直接指定在它和加一、两枚圈后的函数值，使所需差分实现，允许有界函数即可。这个例子只说明不能逐态丢掉积分的一致性，三点链本身仍满足[树上的比较](../arrival/tree.md#任意有限分量)。
