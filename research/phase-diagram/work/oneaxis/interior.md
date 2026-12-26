# 只用公共柱内部的位移尾控制交比

**研究推导，待复核。** 在[空间块平滑](witten.md)中让块大小按距内部截面的距离缩小，可去掉改动边数的加性损失。再在谱参数上保留实际的截断事件，可以把交比约束集中在超过一个指定角度的那些点。

## 结论

使用[测地配对](geodesic.md)，令 $L$ 为共同段的层间步数，截面点数为 $S$。两端为真实自由柱长短端。既可保留全部外接部分，也可只在公共段作配对，后一种情形的端权由延长段积分得到。记
$$
    I=\{i:L/8\le \operatorname{layer}(i)\le7L/8\},\qquad
    X=\sum_{i\in I}\mathbb E t_i^2,\qquad
    Y=\sum_{i\in I}\mathbb E t_i^4.
$$
这里没有把 $S$ 加到 $X,Y$ 中。允许 $L$ 充分大，$N\ge3$。对任意整数 $1\le R\le L/32$ 有
$$
 \boxed{\quad
     Lq\le C\left[
       \frac X R + R\sum_{i\in I}
                       \mathbb E\big[t_i^2\min(1,R^3 t_i^2)\big]\right]
     \le C'\left[
       \frac X R+R\sum_{i\in I}
                        \mathbb E(t_i^2\mathbf1_{t_i\ge R^{-5/2}})\right].
           \quad}                                                  \tag{1}
$$
第一式也给出 $Lq\le C(X/R+R^4Y)$。当 $X>0$ 时取 $R$ 为 $(X/Y)^{1/5}$ 的整数近似，限制在允许区间内，即得
$$
        Lq\le C(X/L+X^{4/5}Y^{1/5}).                               \tag{2}
$$
若 $X=0$ 则由 (1) 已得 $q\le0$。

特别地，$S\asymp L^2$ 且有[中心异常所需的交比](../centerstep/posterior.md#保留对数交比所需的投影距离) $q\ge c L\log L$ 时，取 $R=\lceil C_1 X/(Lq)\rceil$，$C_1$ 固定且充分大。由 (1) 在 $R=1$ 的估计有 $X\ge c' Lq$，而 $X\le C L^3$，故该选择可用。吸收首项得到
$$
      \boxed{\quad
      \sum_{i\in I}\mathbb E\left[t_i^2
                 \mathbf1_{t_i\ge c_2(Lq/X)^{5/2}}\right]
                            \ \ge\ c_3\frac{(Lq)^2}{X}.
               \quad}                                               \tag{3}
$$

## 权和截断

以下沿用[位移的二阶式](witten.md#原位移的两个等式)中的 $p,U,D,K$。只在 $I$ 内取块和向量场。令 $I'$ 是层号在 $[L/6,5L/6]$ 的点，令 $a_i$ 为层号到 $I'$ 外部层号的距离，在 $I'$ 外取零。置
$$
             l_i=\min(a_i,R),\quad h_i=l_i/R,\qquad
             W=\operatorname{diag}(h_i I_{N-1}).
$$
$h_i$ 在层号 $[L/4,3L/4]$ 上为一，近邻差至多 $1/R$。固定 $0<u\le1$，记
$$
            F(u)=\mathbb E\operatorname{Tr}\big(W^2 D\mathbf1_{D>u}\big),
           \qquad Z=\sum_{i\in I}\mathbb E t_i^3.
$$
所有 $I'$ 内点到接入边及其外部都有固定缓冲层。

先有
$$
 \begin{split}
   \big|\mathbb E\operatorname{Tr}(W^2D)
                  +\mathbb E\langle Wp, K Wp\rangle\big|
                               &\le C(Z+X/R^2),\\
   \sum_{i\in I'}\mathbb E\,t_i\operatorname{Tr} D_{ii}
                               &\le C Z .
 \end{split}                                                       \tag{4}
$$
第一行在[逐点分部](geodesic.md#分部权的抵消)各项乘 $h_i^2$。单边三阶 Taylor 误差直接按三次量求和。$K$ 的近邻项将 $(h_i^2+h_j^2)/2$ 换成 $h_i h_j$ 只多 $(h_i-h_j)^2/2$，故付 $C X/R^2$。第二行取分部权 $w(t)=t$，可先用 $\sqrt{t^2+\epsilon^2}$ 再送 $\epsilon$ 至零。右侧为 $C\sum_{i\in I',j\sim i}\mathbb E[t_i^2 t_j+t_i^3]$ 的上界。$t_i$ 有一致上界，所以 $t_i^2\operatorname{Tr}D_{ii}$ 的求和也由 $C Z$ 控制。反向配对同样成立。

在 $I'$ 内取平方和为一的确定性截断族 $\chi_b$，支撑集为 $B_b$，存在 $r_b\in[1,2R]$ 满足
$$
 \begin{gathered}
           l_i\asymp r_b\ (i\in B_b),\qquad |B_b|\le C r_b^3,\qquad
                          \sum_b\mathbf1_{B_b}\le C,\\
              \sum_b|h_i\chi_b(i)-h_j\chi_b(j)|^2\le C/R^2
                              \quad(i\sim j).
 \end{gathered}
$$
可先按 $l_i$ 作二进截断，尺度 $r$ 的函数支在 $r/2\le l_i\le2r$，以 $l_i/r$ 的固定帐篷函数归一成平方和一，再乘[相同尺度的空间帐篷](witten.md#分块及吸收)。只使用 $I'$ 内的非零处。近邻变化在尺度 $r$ 上至多 $C/r$，乘回 $h_i$ 后即得所有性质。

## 每个尺度的分部

把各 $p_i$ 的长度截到
$$
                       b_0=c_0\sqrt u\,R^{-3/2}
$$
所得向量记为 $\bar p_i$。取 $f=\chi_b W\bar p$ 用于[条件律预解估计 (11)](witten.md#空间块内的热流)。截短及分块的总误差至多
$$
         C X/R^2+C\sum_{i\in I}
                     \mathbb E[t_i^2\mathbf1_{t_i\ge b_0/2}].
                                                                    \tag{5}
$$
事实上，若一端的 $s_i=|p_i|>b_0$，则 $t_i\ge b_0/2$。受影响的每个二次积只须用两端中较大的 $t$ 的平方估计。其余沿用 (4) 的近邻平方差。

为说明块间权的放置，写 $P_b$ 为块投影，$J$ 为各向量截短的分块微分，$D_0,M$ 为[位移微分公式 (5)](witten.md#原位移的两个等式)中的矩阵。记 $Z_1=(U-I)\mathbf1_{D>u}$，
$Z_0=(U-I)\mathbf1_{D\le u}$。本页的 $Z_0,Z_1$ 是**未乘** $D_0^{1/2}$ 的两段。高谱部分的梯度为
$\chi_b W J D_0^{1/2}Z_1D_0^{1/2}P_b$。其迹范数至多为
$$
             C(r_b/R)\operatorname{Tr}P_b |Z_1| P_b.
$$
在预解估计中还乘 $C b_0(r_b/R)\sqrt{|B_b|}$，故由有界重数和块内权可比，总期望至多
$$
               C b_0 R^{3/2}u^{-1/2}F(u)=C c_0 F(u).
$$

对低谱，取 $J$ 的收缩界。两边乘 $D_0^{1/2}$ 后，每个块元 $(i,j)$ 的平方范数至多多出
$C(t_i^2+t_j^2)\|(Z_0)_{ij}\|_{\rm HS}^2$，这里只在两点同处 $B_b$ 时计入。由 $Z_0^2\preceq C D$ 和 (4)，这些误差总期望至多为 $C Z$。剩余的对角项 $D_0-M$ 的块范数至多为 $C t_i^2$。它和 $(Z_0)_{ii}$ 的交叉项用
$$
    t_i^2\|(Z_0)_{ii}\|_{\rm HS}
          \le C\big(t_i^3+t_i\operatorname{Tr}D_{ii}\big)
$$
即可，平方项同样受控。保留 $\sum_b\chi_b(i)^2=1$，得主项至多为 $\mathbb E\operatorname{Tr}W^2 Z_0^2$。两向相加后该主项恰为
$$
       \mathbb E\operatorname{Tr}\big[
                 W^2(2D+D^2)\mathbf1_{D\le u}\big].
$$
故与[全图吸收](witten.md#分块及吸收)相同，取 $c_0$ 充分小，得到
$$
    F(u)\le\int_0^u F(v)\,dv+
           C\left[Z+X/R^2+
               \sum_{i\in I}\mathbb E(t_i^2\mathbf1_{t_i\ge b_0/2})\right].
$$
对 $e^{-u}\int_0^u F(v)\,dv$ 求导再积分至一，得到
$$
      \mathbb E\operatorname{Tr} W^2\min(D^2,D)
         \le C\left[\frac X{R^2}+
          \sum_{i\in I}\mathbb E\big[t_i^2\min(1,R^3 t_i^2)\big]\right].
                                                                    \tag{6}
$$
其中三次项已吸收，因为在 $t\le R^{-2}$ 时 $t^3\le t^2/R^2$，在其余位置 $t^3\le C t^2\min(1,R^3 t^2)$。

最后在 $[L/4,3L/4]$ 取长度 $R$ 的线性斜坡，按[分内带的交比估计](witten.md#对交比的限制)遍历有界重数的 $c L/R$ 条带。所需谱余项之和由 (6) 控制，局部四次量也由 (6) 的右侧控制。这就给出 (1) 首式。若 $t<R^{-5/2}$，则 $R^3 t^2\le R^{-2}$，得其次式。这里仍未给出超过该门槛的位移上界。
