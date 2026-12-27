# 扣掉三阶信号造成的局部熵

**研究推导，待复核。** 在[高谱门槛](threshold.md#三个门槛)的三、四分量试验中，同协方差高斯的熵仍要为近距离三阶累积量付费。以下给出该费用在真实、固定剂量下的显式扣除。被扣除的预测本身可能有发散的二次矩，它对报告的导数却有一致的四阶 Schatten 界，因而对高谱门槛的贡献有界。

## 结论

三维最近邻零场单位球面，$N=3,4$，先在[偶周期磁化率端点](../../continuity/endpoint.md)取同温周期热力学极限。用[振幅试验](innovation.md#试验和结论)的实心盒、$n=R^3$、$Q_i=q_i/(\sqrt n\,b_R)$ 及初值，允许固定倍数的放大。要求
$$
                b_l\lesssim b_R(R/l)^\rho
               \qquad(1\le l\le R),\qquad 1<\rho<9/8 .
$$
记 $A=\operatorname{Cov}Q$，$T=\operatorname{cum}_3 Q$，$K=\operatorname{cum}_4 Q$。由 $Y_s=sQ+W_s$ 观察，$W$ 为独立标准布朗运动。对 $s>0$ 以 $\mathcal N(0,sI+s^2 A)$ 匹配 $Y_s$，定义
$$
      f(s)=D_{\rm KL}\big(\mathcal L(Y_s)\Vert\mathcal N(0,sI+s^2 A)\big),
         \qquad f(0)=0,\qquad
      F(s)=f(s)-\frac{s^3}{12}\|T\|_{\rm HS}^2 .
$$
则任一固定 $t>0$ 下 $F(t)\ge-C_t$。记 $D$ 为该试验的磁四阶亏损，$\delta=D(1+\log_+(8/D))$，约定零值为零。存在固定 $C_0,a_0,c>0$，对 $2 C_0\delta\le a\le a_0$、$a>0$，
$$
        \boxed{\qquad
                    F(2a)\ge c\log(1/a).
               \qquad}                                             \tag{1}
$$
特别是沿亏损趋零列，每个固定正剂量下 $F(t)\to+\infty$。所以只需在某个固定正剂量证明 $F$ 一致上界，即得严格正的磁四阶亏损。四分量两块等维时 $T=0$。三分量时允许 $\|T\|_{\rm HS}^2$ 发散，本文未将 $F$ 的上界从静态树估计中推出。

## 初值的几项收缩

以下对 $0\le s\le t$ 取界，常数允许依赖固定 $t$。记 $T_i$ 为固定第一指标取出的对称矩阵，$L_{ij}=\operatorname{tr}(T_iT_j)$。对任意列 $x$ 写 $T[x]=\sum x_i T_i$。对矩阵 $V$ 写 $T[V]$ 为列，坐标为 $\langle T_i,V\rangle$，两列的双线性缩并也写作 $T[x,y]=T[xy^\top]$。有
$$
 \boxed{\qquad
       \|A\|_{\rm op}+\|K\|_{\rm HS}
                  +\|L\|_{\rm HS}+\operatorname{tr}(L A)\le C .
       \qquad}                                                     \tag{2}
$$
令 $\rho<\gamma<9/8$，用 $n^{-1}$ 倍位置计数测度，核
$u_{ij}=(R/(1+|i-j|_\infty))^\gamma$，大距离可截于固定倍数。由[振幅树 (1)](../cascade/tree.md#模型和结论)，
$$
      |A_{ij}|\le C n^{-1} u_{ij}^2,\qquad
      |T_{ijk}|\le C n^{-3/2}u_{ij}u_{jk}u_{ki} .
$$
同页的四点界给 $\|K\|_{\rm HS}\le C$，具体按[四点树的三条边](color.md#两份二访的涨落)计费。$\|A\|_{\rm op}$ 用行和。

$\operatorname{tr}(LA)$ 的上界是四枚点的积分图。两枚三角形共享一边，在两枚剩余顶点之间再接两条边，全部边各付一份 $u$，共八条。$\|L\|_{\rm HS}^2$ 的图有六枚点，取两组这样的双三角，各组的两个剩余顶点在两组间分别合并，得到十二条边。两图每组 $m\ge2$ 个顶点内部边数 $e$ 均满足 $\gamma e<3(m-1)$。确实两点至多双边，三点至多四边，四点起用度数四给 $e\le2m$。

为说明该判别，在每份位置表上取最小生成树。距离按格距下截一、上截 $R$。树路上最长边与原距离在固定倍数内，由交换最长边及三角不等式即得。按树和树边次序枚举，各原边把指数放到树路上最后出现的边。给定树边的二进距离 $l$，位置体积每边只付 $C(l/R)^3$。任一非空前缀分成若干连通块，已分配的边正好是块内的原边。故体积幂减去已分配的奇异幂有严格正的前缀和，二进求和有界。以上同样处理重合位置。这证明了 (2)。

## 二次预测的导数

记 $B_s$ 为报告创新，$m_s=\mathbb E[Q\mid Y_s]$，$C_s=\operatorname{Cov}(Q\mid Y_s)$。下式将 $s$ 的下标暂时省略，
$$
 \begin{gathered}
       D_s=(I+sA)^{-1},\qquad H_s=A D_s,\qquad
       Z_s=D_s Y_s,\qquad r_s=m_s-H_sY_s,\\
       p_s=\tfrac12 D_s T[Z_s Z_s^\top-sD_s],\qquad
       M_s=D_s T[Z_s]D_s,\qquad u_s=r_s-p_s .
 \end{gathered}
$$
$D_s$ 为矩阵，区别于无时间下标的磁亏损。$p_s$ 是以匹配高斯为参照的二次预测，关于 $Y_s$ 的导数为 $M_s$。则
$$
          \boxed{\quad
               \mathbb E\operatorname{tr} M_s^4
                         +\mathbb E |M_s r_s|^2\le C_t .
                 \quad}                                             \tag{3}
$$

先说明四次项。省略 $s$ 下标时 $\operatorname{Cov}Z=sD\preceq sI$，四阶累积量为 $s^4 D^{\otimes4}K$。在四阶 Schatten 范数中可以去掉 $T[Z]$ 两边的压缩。按三种配对展开四矩，第一部分等于同协方差高斯时的四矩。由于 $\operatorname{tr}(T[z])^4$ 是凸函数，可加独立高斯补到协方差 $sI$，再用
$$
           \sum_i T_i^2=L,\qquad
           \sum_{i,j}\|T_iT_j\|_{\rm HS}^2=\operatorname{tr}L^2 .
$$
三种配对每种至多 $s^2\operatorname{tr}L^2$，交错项由 Cauchy 即可。四阶累积量的系数表是 $\operatorname{tr}(T_iT_jT_kT_l)$，全表二范数至多 $\operatorname{tr}L^2$，将前后两因子各成一组再用 Cauchy 即得。由 (2) 完成第一项。

将第二项的 $r_s$ 换成未预测的残差 $X=Q-H_s Y_s$，由条件 Jensen 只增。关键是
$$
         \mathbb E ZX^\top=0,\qquad
         \mathbb E XX^\top=AD,\qquad X=DQ-H_s W_s .
$$
去掉输出端压缩，计算 $\mathbb E|T[Z,DX]|^2$。在高斯配对中只剩 $Z$ 与 $Z$、$DX$ 与 $DX$ 各自相配，至多 $s\operatorname{tr}(LA)$，因相应协方差分别受 $sI$、$A$ 支配。四阶累积量只用信号的 $K$，两份 $Z$ 各给一份 $sD$，两份 $DX$ 各给一份 $D^2$。收缩前的系数
$\sum_i (T_i)_{ab}(T_i)_{cd}$ 的全表二范数恰为 $\|L\|_{\rm HS}$，故由 (2) 完成 (3)。若直接将 $r_s$ 放大成 $m_s$ 和 $H_sY_s$ 的两项，可能丢掉这里的同份零收缩。

## 熵的等式

写 $e(s)=\mathbb E|u_s|^2$。则
$$
            \boxed{\qquad
                  2 F'(s)=e(s)+O_t(s^3).
                  \qquad}                                          \tag{4}
$$
确实[高斯信道的熵导数](threshold.md#与同协方差高斯的熵)给 $2 f'=\mathbb E|r_s|^2$。对交叉项先换回 $X$，由三阶累积量
$$
 \begin{aligned}
       \mathbb E\,r_s^\top p_s
           &=\tfrac12 s^2\langle T,(D^2\otimes D\otimes D)T\rangle,\\
       \mathbb E|p_s|^2
           &=\tfrac12 s^2\langle T,(D^2\otimes D\otimes D)T\rangle
                                                     +O_t(s^4).
 \end{aligned}
$$
第一行的 $D^2$ 来自 $X$ 在信号上的系数及 $p_s$ 的输出压缩。第二行只余两种跨因子配对，累积量费用与 (3) 第二项相同。因 $0\preceq I-D^2\preceq2sA$，$0\preceq I-D\preceq sA$，三槽同时恢复恒等的误差至多 $4s\operatorname{tr}(LA)$。这证明 (4)，也给 $F(t)$ 的一致下界。

## 回到实际高谱

由 $dY_s=m_s\,ds+dB_s$ 和高斯报告的创新公式，
$$
 \begin{aligned}
       dm_s&=C_s\,dB_s,\\
       dZ_s&=D_s\,dB_s+D_s r_s\,ds,\\
       dp_s&=M_s\,dB_s+(M_s r_s-H_s p_s)\,ds,\\
       du_s&=(C_s-H_s-M_s)\,dB_s-(H_s u_s+M_s r_s)\,ds .
 \end{aligned}
$$
第三式使用 $(sD_s)'=D_s^2$ 消去 Itô 收缩。于是由 (3)，
$$
       e'(s)\ge\mathbb E\|C_s-H_s-M_s\|_{\rm HS}^2-C_t(1+e(s)).
                                                                    \tag{5}
$$
固定格距时全是有界信号加高斯，在固定时间段上可先局部化再放开。

取 $2a\le t$。由 (5) 的 Gronwall 下界在 $[a,2a]$ 求平均可知
$$
       a\, e(a)\le C_t\left(a+\int_a^{2a}e(s)\,ds\right).
$$
再在 $[0,a]$ 积分 (5)，用 $e(0)=0$。$a$ 足够小时 $\|H_s\|_{\rm op}\le1/(2a)$。把 $M_s$ 的本征值截到 $[-1/(2a),1/(2a)]$ 后与 $H_s$ 相加，所得矩阵不超过 $a^{-1}I$，截去的部分的平方费用至多 $4a^2\operatorname{tr}M_s^4$。由到这一凸集的 Hilbert–Schmidt 距离，有
$$
       a\int_0^a \mathbb E\|(C_s-a^{-1}I)_+\|_{\rm HS}^2 ds
              \le C_t\left(a+\int_0^{2a}e(s)\,ds\right)
              \le C'_t(a+2F(2a)).
$$
末式在放大常数前先用 (4) 的 $O_t(a^4)$ 误差，可再缩小 $a$。与[高谱必要条件 (2)](threshold.md#三个门槛)比较即得 (1)，固定 $t$ 处再用 (4) 的非负主项。这里用到的 FKG 只为取得高谱必要条件及初始表的树估计。
