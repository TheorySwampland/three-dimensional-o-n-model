# 单点磁化响应的有限能量检验

沿用[单端判别](sparse.md)中的格点三维 $\beta_\chi$ 自由 XY、$A,H,J$ 与 $R_a$。本页给出一个只用原格点**一阶磁化**的检验。积分在真实样本上进行，先截断到一再取期望。无需无噪分离核的任何矩上界。以下为研究推导，待复核。

## 结论

记 $a=1/L$，磁场单位为 $b=b(a)$，$c_a=b^2L^3$。在同一份全格自旋和同一份独立 Brownian 路径上，对 $i\in H$ 同时读取
$$
    Y_s(i)=s\,s_i/\sqrt{c_a}+W_s(i),\qquad s>0.
$$
每个 $W(i)$ 是独立标准二维 Brownian 运动。固定 $s$ 时除以 $\sqrt s$ 就是全壳白噪声报告的格胞标准坐标。置
$$
 m_s(i)=\mathbb E[s_i\mid Y_s],\qquad
 m_s^A(i)=\mathbb E[s_i\mid A,Y_s],
 \qquad
 V_a(t)=\int_t^\infty
              \frac1{c_a}\sum_{i\in H}|m_s^A(i)-m_s(i)|^2\,ds .
$$
按最近邻性，$A$ 只需给出内盒的外缘一层。两份条件均值都按真实模型计算。给定 $Y_s$ 即给 $H$ 施加各点场 $Y_s(i)/\sqrt{c_a}$，因 $|s_i|=1$，指数中的其余项为常量。

**定量式。** 对每个有限格表及 $t>0$，
$$
  \boxed{\qquad
       \tfrac18\,\mathbb E[1\wedge V_a(t)]
          \le R_a(Y_t)
          \le \tfrac12\sqrt{\mathbb E[1\wedge V_a(t)]}
                     +\mathbb E[1\wedge V_a(t)] .
       \qquad}                                                       \tag{1}
$$
从而在[有号屏蔽](kernel.md)的二点幂界、收敛列及连续标度律下，(S) 等价于对每组固定 $0<r<u<v$ 及每个 $\epsilon>0$ 有
$$
             \lim_{t\to\infty}\limsup_{a\downarrow0}
                          \Pr\{V_a(t)>\epsilon\}=0 .                  \tag{2}
$$
**在 XY 模型还未证明 (2)。** 只取固定 $s$ 的磁化响应没有给出无穷积分。在无限精度端必须排除信息只在越来越大的 $s$ 才出现。

## 比值过程

比较两种生成方案。第一种按真实联合律 $P$ 给出 $A,H$ 和整条报告路径。第二种 $Q$ 先按相同的真实边缘生成 $H$ 及整条报告路径，再只看 $Y_t$ 重抽 $A$，核为 $\Pi_{Y_t}=\mathcal L_P(A\mid Y_t)$。按最近邻性，$P$ 中给定 $H$ 及整条路径后 $A$ 的核为 $\Pi(J)$。于是
$$
                   \|P-Q\|_{\rm TV}=R_a(Y_t).
$$
整条路径在无穷时恢复 $H$，因为 $Y_s/s\to(s_i/\sqrt{c_a})_{i\in H}$ 几乎处处。以下只需用 $\mathcal F_s=\sigma(A,Y_l:0\le l\le s)$，$s\ge t$。给定 $Y_s$ 的 Brownian 桥与信号独立，故边缘过去不再改变 $m_s,m_s^A$。在 $P$ 下已给 $A$，在 $Q$ 下 $A$ 只用已知的 $Y_t$ 生成。因此报告的条件漂移分别为 $m_s^A/\sqrt{c_a}$ 和 $m_s/\sqrt{c_a}$。

设 $Z_s=dP|_{\mathcal F_s}/dQ|_{\mathcal F_s}$，初始 $Z_t=1$。两份模型在固定格距的 $A,H$ 上相对边缘乘积都有严格正的有界密度及有界倒数，常数允许依赖格距，由有限体积 Gibbs 密度对任意外部条件的上下界即得。这也给 $Z_\infty$ 及其倒数同样的定性界。$Z_s$ 是 $Z_\infty$ 的 $Q$ 条件平均。写
$$
        d_s=(m_s^A-m_s)/\sqrt{c_a},\qquad
        B_s-B_t=Y_s-Y_t-\int_t^s m_l^A/\sqrt{c_a}\,dl .
$$
在 $P$ 下，$B_s-B_t$ 为 Brownian 运动，因条件漂移已扣除且二次变差为单位阵乘时间。于是
$$
     \log Z_s=\int_t^s d_l\cdot dB_l+
                                \tfrac12\int_t^s|d_l|^2\,dl .        \tag{3}
$$
也可直接对给定及不给定 $A$ 的两份有限维混合高斯似然取对数，用 Itô 公式相减，再减去时刻 $t$ 的初始差。所有有限时间段的被积函数有界。

对任一取值于 $[t,\infty]$ 的停时 $\tau$，记 $D_\tau$ 为停后资料的相对熵，$R_\tau$ 为其总变差。由 (3)，
$$
  D_\tau=\mathbb E_P\log Z_\tau
         =\tfrac12\mathbb E_P\int_t^\tau |d_l|^2\,dl,\qquad
  R_\tau=\tfrac12\mathbb E_Q|Z_\tau-1|\le R_a(Y_t).
                                                                    \tag{4}
$$
先在有界时间截断，再利用固定格距下 $\log Z$ 有界及右侧单调收敛。特别地，$V_a(t)$ 在每个固定格距都可积，其期望恰是 $2 I(A:H\mid Y_t)$。

## 两个停时

先在 $\int_t^s|d_l|^2\,dl$ 到一时停，未到则取无穷。此时
$$
       R_\tau\le\sqrt{D_\tau/2}
                      =\tfrac12\sqrt{\mathbb E_P[1\wedge V_a(t)]}.
$$
把 $P,Q$ 在 $\mathcal F_\tau$ 上的最优耦合继续到终点。相同的两份记录若停时为无穷，已经没有新资料。停时有限的概率至多 $\Pr_P(V_a(t)\ge1)$，这里只需计相同记录上的质量。由此得 (1) 上界。

再在 $Z_s$ 出 $(1/2,2)$ 时停。连续性给 $1/2\le Z_\tau\le2$。在这区间
$0\le z\log z-z+1\le |z-1|$，故
$$
            D_\tau\le2R_\tau,\qquad
            P(\tau<\infty)\le 2\mathbb E_Q|Z_\tau-1|
                                   =4R_\tau .
$$
末式用两个出口上 $z\le 2|z-1|$。未出时全部积分已包含在 (4)，出时只损失截断后的一。于是
$$
        \mathbb E_P[1\wedge V_a(t)]
              \le 2D_\tau+P(\tau<\infty)\le 8R_a(Y_t),
$$
即为 (1) 的下界。最后用[单端等价 (3)](sparse.md#一一个贴住报告的端点)即得 (2)。

这两个停时允许把 (2) 换成只估计比值出 $(1/2,2)$ 以前的普通期望能量。若该能量趋零，则 $D_\tau\to0$，故 $R_\tau\to0$，有限停时概率也趋零，仍得 (1) 所需的整段结论。没有截断的条件互信息趋零是充分条件，此处无需假定它。
