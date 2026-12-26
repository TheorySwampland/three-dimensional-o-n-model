# 共同方向的内部积分与极点

**研究推导，待复核。** 在[层间旋转](turn.md)的条件下证明该文 (1)。特别 $d\ge2$，$V$ 是共同方向对应的层主空间，$\Pi_d$ 取前 $d$ 个颜色，$C$ 在 $V^\perp$ 上有严格谱隙。使用该文 (7) 的内部区间，或 (8) 的末端，小超额 $\alpha$ 取得充分小。沿用相应的 $Q,X,t,Z_X$。在内部记 $r=s+\epsilon$，其中 $t=s,\ \epsilon=\eta/\sqrt s$，在末端记 $r=t=\tau$。只需处理 $r\to0$。

## 无场方向的高模

用相对胞径 $\delta=r^\theta$ 的正磁胞投影 $F$，$D=I-F$，$\theta$ 固定且充分小。在内部取对第一轴正交的任意两轴 $b,c$，末端可取任何两轴。对任何确定空间收缩 $L_{ij}$ 及 $i\ne j$ 有某个 $c_0>0$ 使
$$
 \boxed{\qquad
    \mathbb E_Q\left|
          \langle X_i^b,L_{ij} X_j^c\rangle
                    -\langle F X_i^b,L_{ij} F X_j^c\rangle
                          \right|\lesssim r^{c_0}.
         \qquad}                                                     \tag{1}
$$
常数在内部允许依赖紧集上界 $L$。此处没有对旋转后的层间符号作正关联假设。

内部用各层独立加 $a_i h$ 场的概率 $\nu$ 作参照。末端直接用原图乘积概率 $\nu$。令
$$
             M_i^X=v^{\mathsf T}X_i,\qquad
             A_X=1+|Z_X|+\sum_i |M_i^X|^2 .
$$
两种情形均有
$$
        dQ/d\nu\lesssim e^{A_X/t},\qquad
                            \mathbb E_Q e^{c_1 A_X}\lesssim1 .
$$
内部密度恰为 $\prod_i l_R(a_i h)\,e^{q Z_X/t}/J_q(h)$，用[下界 (4)](turn.md#两种补偿)。末端的原始分母由 Jensen 至少为一。指数矩来自[小超额下的界 (9)](turn.md#一个有小超额的水平)。

将 (1) 中的差记作 $D_*$。取 $p$ 为不小于 $A/t$ 的最小偶数，$A$ 充分大。按[独立实场的高模式 (2)](axis.md#参考律的高阶矩)，$\|D_*\|_{L^p(\nu)}\lesssim_A r^{c_0}$。这里把 $D_*$ 分成第一端作用 $D$ 以及第一端作用 $F$、第二端作用 $D$ 的两项。所引证明允许把 $t^\theta$ 换成更粗的 $r^\theta$。确实其 (4) 的作用量只用 $\delta^{c_2}+t^\alpha$，迹界的 $t^{c_3}\delta^{-c_2}$ 只会减小，(5) 中的 $C_L\eta\delta^{-3}$ 亦然。于是
$$
      \mathbb E_Q[|D_*|\mathbf1_{j\le A_X<j+1}]
          \lesssim_A r^{c_0}e^{(j+1)/A}\,
                              Q(A_X\ge j)^{1-1/p}.
$$
取 $A>4/c_1$ 可合计，证明 (1)。

## 低模的熵

记 $P=I-vv^{\mathsf T}$，$F,P$ 在各层各色作相同的空间作用。存在 $g,c_2>0$ 使
$$
    \boxed{\quad
       t\,\operatorname{Ent}(Q\mid\nu)
          \ge \tfrac12\mathbb E_Q\left[
                \sum_i |M_i^X|^2+(1+g)\|FP X\|^2\right]
                           -O(t^{c_2}).
          \quad}                                                    \tag{2}
$$
给出带强场时的误差。对 $b=F b,\ \|b\|\le H=t^{-1/16}$，先在每层用[原图的全分量谱隙 (4)](../continuation/response/ising.md#保留任一分量的空间谱隙)，内部用源 $a_i v h+b_i/\sqrt t$，末端只用后一项。内部除去单层的配分，$\log l_R(a_i h)$ 在紧区间有界。$h$ 的线性交叉项由 $X$ 的平移扣除。因每胞质量至少为 $c\delta^3$，有
$$
 \begin{aligned}
       t\log\mathbb E_\nu e^{\langle b,X\rangle/t}
          &\le\tfrac12\big[\|b\|^2-\gamma\|P b\|^2/N\big]
                       + O_L(t+t\tau^2 H^4\delta^{-6}/t^2)\\
          &\le \tfrac12\big[\|b\|^2-\gamma\|P b\|^2/N\big]
                       + O_L(t^{3/4}\delta^{-6}).
 \end{aligned}
$$
$\gamma>0$ 取单层谱隙的统一下界。

在此球中取含零的 $t$ 网，按[低模相对熵](../onset/entropy.md#在事先选定的空间上计相对熵)最大化线性测试减上述二次型。网费用至多 $C t\delta^{-3}\log(1/t)$。没有球约束时最大值给出 (2) 中的二次项，$1+g=(1-\gamma/N)^{-1}$。球内最大点用网损失 $O(t^2)$。球外只取零，损失在期望下至多 $C H^{-2}\mathbb E_Q\|FX\|^4\lesssim H^{-2}\delta^{-6}$。最后一步由[空轴的单窗次高斯界和均值](turn.md#空轴控制其余方向)，逐个取胞基，再用 Cauchy。取 $\theta$ 充分小即得 (2)。

## 内部区间的导数

以下先用 $t=s$。把 $Z_X=Z_\parallel+Z_\perp$ 按前 $d$ 轴和其余轴分开。对第二轴的贡献 $Z_2$，由 (1) 可只算 $F X$，均值误差为 $O(r^{c_0})$。每胞用[第二轴差 (10)](turn.md#内部的主模和第二轴)，得到
$$
       \mathbb E_Q\sum_i\|F X_i^2-a_i v H^2\|^2
                \lesssim s\,\operatorname{tr}(FK)+\epsilon
                \lesssim r\delta^{-3}.
$$
由 $L_{ij}v=v,\ A a=a$ 及 $H^2$ 的二阶矩，$\mathbb E_Q Z_2=1/2+O(r^c)$，此后 $c>0$ 允许缩小。其余共同横轴给相同结果。第一轴由[逐点协方差比较](../../continuity/last-axis.md#两个比较)逐项以上述第二轴控制，因为每条空间边逐项非负。
还须加上均值项，按[式 (11)](turn.md#内部的主模和第二轴)至多 $O(r)$。因此
$$
 \begin{aligned}
         \mathbb E_Q Z_\parallel &\le d/2+O(r^c),\\
         \mathbb E_Q Z_\perp
           &\le \tfrac{1-\sigma}2
                           \mathbb E_Q\sum_i |(I-\Pi_d)M_i^X|^2
                    +\tfrac12\mathbb E_Q\|FP X\|^2 + O(r^c),
 \end{aligned}                                                      \tag{3}
$$
$\sigma\in(0,1)$ 只需不大于 $C$ 在 $V^\perp$ 的谱隙。第二行用 (1) 同时投影两端，主模上用 $C$ 的限制，空间余模上用 $\|\mathcal A\|\le1$。

另一方面 $s\,\operatorname{Ent}(Q\mid\nu)\le q\,\mathbb E_Q Z_X+O_L(s)$，由前面的精确密度。又
$$
       \mathbb E_Q \sum_i|\Pi_d M_i^X|^2
                             \ge\mathbb E_Q |H|^2=d+O_L(\epsilon^2).
$$
与 (2)–(3) 比较并用 $q\le1$，得到
$$
           \mathbb E_Q\left[\sum_i|(I-\Pi_d)M_i^X|^2+
                                             \|FP X\|^2\right]
                                  \lesssim_L r^c.
$$
故
$$
             s\,\partial_q\log j_q(u)=\mathbb E_Q Z_X-d/2
                                   \le C_L r^c.                    \tag{4}
$$
只需这一侧。

证明任意 $q\to1,\ s\gg\tau$ 沿内部列都有
$$
            j_q(u)=\psi_1(u)+o(1)\qquad (|u|\le L)
                                                                    \tag{5}
$$
且收敛一致。按[固定次临界式 (3)](turn.md#两种补偿)及对角法，先取 $b_R\downarrow0$ 充分慢，$b_R\gg s$，在起点 $q_0=1-b_R$ 有 (5)。若 (5) 不成立，按[下极限 (4)](turn.md#两种补偿)只能是上冲。取比上冲小的充分小固定 $\alpha$，在 $[q_0,q]$ 取第一次
$$
           \max_{|u|\le L}(j_{q_*}(u)-\psi_{q_*}(u))=\alpha .
$$
到这处为止处处有 (7) 的小超额，故 (4) 在这整段一致适用。对每个 $u$ 积分，总上冲在对数单位中至多
$$
           C_L\int_s^{b_R}\!
                   (z+\sqrt{\tau/z})^c\,\frac{dz}z
              \lesssim_L b_R^c+(\tau/s)^{c/2}\longrightarrow0 .
$$
这与首次上冲矛盾，证明 (5)。

由共同方向的 Lee–Yang 根乘积，$\log j_q$ 是平方半径的凹函数。取 (5) 在 $0,1$ 处的弦，$\psi_1(e_1)<\psi_1(0)$，得全空间高斯尾。因此
$$
            Z(q)\longrightarrow
                       (2\pi)^{-d/2}\int_{\mathbb R^d}\psi_1(u)\,du
                         \qquad(q\to1,\ s\gg\tau).                 \tag{6}
$$

## 末端

若 $Z(1)$ 没有 (6) 的极限，只能由上方超出，由[末端下界 (6)](turn.md#两种补偿)可知。结合 (6) 及连续性，可取 $q\to1$ 使 $Z(q)$ 比该极限恰多一个充分小的固定 $\alpha$。用[末端的小超额界 (8)–(9)](turn.md#一个有小超额的水平)，此时 $t=\tau,\ X_i=\eta Y_i$，各轴都可在 (1) 中使用。记 $\Pi_V$ 为共同主空间的投影，$M^X$ 合并所有层的读数。对 $\sigma$ 仍用 (3) 中的选择。由高模去除及主空间谱隙，
$$
 \begin{aligned}
   \mathbb E_Q Z_X&\le
        \tfrac12\mathbb E_Q\left[
             \|M^X\|^2-\sigma\|(I-\Pi_V)M^X\|^2+\|FP X\|^2
                                  \right]+O(\tau^c),\\
   \tau\operatorname{Ent}(Q\mid\nu)
          &\le q\,\mathbb E_Q Z_X+\tfrac s2\mathbb E_Q\|\Pi_V M^X\|^2 .
 \end{aligned}
$$
第二式用原始分母至少为一。对照 (2)，
$$
        \mathbb E_Q\left[\|(I-\Pi_V)M^X\|^2+\|FP X\|^2\right]
                        \lesssim\tau^c,\qquad
        \tau\mathbb E_Q(W-U_+)\le O(\tau^c).
$$
取 $a_R\to\infty$ 充分慢使 $a_R\tau^c+a_R\tau\to0$，$q'=q-a_R\tau$。由 Jensen，
$$
     \frac{Z(q')}{Z(q)}
           =\mathbb E_Q e^{-a_R\tau(W-U_+)}
                  \ge e^{-a_R\tau\mathbb E_Q(W-U_+)}
                  \ge 1-o(1).
$$
而 $1-q'\gg\tau$，与 (6) 及所取超额矛盾。故[层间旋转的压强 (1)](turn.md#旋转和压强)成立。
