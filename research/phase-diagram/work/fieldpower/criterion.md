# 被动块球谐下界所需的指数

研究推导，待复核。在[每条角边的两个高斯点](subdivide.md)中，利用原点相接的有限条边，可以先把局部得分费用去掉。再利用半径平方根坐标，可以直接得到真实压力的有限图上界。$N\ge3$，$d=N-2$，保留 $a_i,b_i,x_i,y_i,\widehat X_i,\widehat Y_i,F,q_i$ 的定义。

## 得分带上角荷

记 $L_i$ 为[后验对数导数](subdivide.md#条件得分只有近邻项)，$I_i=1+\mathbb E[L_i^2\mid\mathcal R]$。$\widehat A_i$ 是活动块单位角二次谐波，$A_i$ 含有原半径。则
$$
 \boxed{\quad
   \mathbb E[I_i\widehat A_i]\le C M^2,\qquad
   \mathbb E[I_i\widehat A_i\widehat Y_i]\le C M^3 .
           \quad}                                                     \tag{1}
$$
有 $d\ge2$ 时还可在第二式左边把 $I_i$ 换成
$$
            J_i=\mathbb E\big[(1+L_i^2)/(a_i b_i)\mid\mathcal R\big].
$$

取 $T=\widehat A_i$ 或 $\widehat A_i\widehat Y_i$。先证明
$$
                  \mathbb E[(1+L_i^2)T\mid a]\le C\mathbb E[T\mid a].
                                                                    \tag{2}
$$
按[得分的逐边公式](subdivide.md#条件得分只有近邻项)，固定充分小 $\delta>0$，$1+L_i^2$ 由常数乘
$$
            \prod_{e\ni i}\exp\big[\delta D_e(r_e^2+s_e^2)/2\big]
$$
控制。对两块的相邻边使用这一上界，$T$ 在补上辅助角前为非负。乘上这份权后，逐边回到高斯积分，将精度矩阵的两对角元由 $D$ 改为 $D'=(1-\delta)D$，非对角不动。由 $K$ 的统一上界，$D'$ 仍一致大于一。消去高斯点后，该边的角强度换成
$$
                    K'=1/((D')^2-1),\qquad K\le K'\le C K ,
$$
并多乘 $(K'/K)^{k/2}\exp(D'K'-DK)\le C$。未插荷角配分比有统一上界。活动角的带荷分子只更改有限条边，按[固定荷局部度数 (6)](../disorder/charge.md#有限荷下的局部度数)至多乘常数。被动角的一枚实荷可先给定所有坐标绝对值再作符号求和。第一根轴的鬼点边和普通边的 $\cosh$ 比值及 $\tanh$ 比值在这些改动下均有统一上界，其余各轴的真空同样如此。因此得到 (2)。

由 (2) 和[高斯角平均 (2)–(3)](subdivide.md#一份能同时读出所有角矩的局部记录)即得 (1)。改用 $J_i$ 后，需要估计
$$
          \mathbb E\left[\frac{A_i}{a_i^2}\cdot
                                 \frac{y_i}{b_i^{3/2}}\right].
$$
记星号为单独把该块在 $i$ 处的半径置一。给定其它半径后，$A_i\asymp a_i^2 A_i^*$，$y_i\asymp b_i y_i^*$，由固定荷的本点展开及局部度数，见[真实半径处的比较](refresh.md#重抽时高响应的保留概率)。单点 $b_i$ 条件密度与 $b_i^{d/2-1}$ 一致可比，$d\ge2$ 时 $b_i^{-1/2}$ 可积。故上式至多为 $C\mathbb E[A_i y_i]\le C M^3$。

特别，不再需要[大响应下界 (9)](subdivide.md#大响应处的被动单位角)中的对数。对 $H=\{\widehat X_i\ge cu\}$，有
$$
       \mathbb E[I_i\mathbf1_H]\lesssim u^6,\qquad
       \mathbb E[I_i\mathbf1_H\widehat Y_i]\lesssim u^{11}.
$$
按该处证明分别取 $T=\mathbf1_H$ 和 $T=\mathbf1_H\widehat Y_i\mathbf1_{\widehat Y_i\le w}$，即得
$$
           \Pr(I)\lesssim u^7,\qquad
           \mathbb E[\mathbf1_I\widehat Y_i\mathbf1_H
                            \mathbf1_{\widehat Y_i\ge c u^3}]
                                     \gtrsim u^{11}.                 \tag{3}
$$
这两项也适用于 $d=1$，因为未用 $J_i$。

## 两重截断

以下 $d\ge2$。设 $0<v,w\le1$，齐次偶周期图的 $M'=\partial_h M$。有无条件估计
$$
 \boxed{\begin{aligned}
       h(M-hM')\le C\Big[
          v M^3+\sqrt{hM}\frac{\sqrt{w M^3}}{v}
         +\mathbb E\big[
               x_i A_i^* \sqrt{b_i}\,
              \mathbb E[\widehat Y_i\mathbf1_{\widehat Y_i>w}\mid a]
                       \big]\Big].
 \end{aligned}}                                                     \tag{4}
$$
最后一项仍含高被动角均值。在 $i$ 用 $\sqrt{a_i b_i}\partial_{a_i}$ 代替 $a_i b_i\partial_{a_i}$，对应的分部得分变为
$$
                L_i'=\frac{L_i-(b_i-a_i)/2}{\sqrt{a_i b_i}} .
$$
给定 $\mathcal R$ 后同奇偶类的异点得分仍正交，两个边界的通量仍为零。$J_i$ 对每个几乎处处的记录有限，由给定记录时单点的场边因子即可。于是[条件 Bessel 估计 (7)](subdivide.md#条件得分只有近邻项)给出
$$
         |\mathbb E[T\sqrt{a_i b_i}\partial_{a_i} F]|
                       \le C\sqrt{hM}\,(\mathbb E[J_i T^2])^{1/2}
$$
对右边有限的记录测试成立。可先按 $J_i$ 截断，再用 Cauchy。

由[共同转动](refresh.md#重抽时高响应的保留概率)及两个块的条件独立，
$$
     h(M-hM')\le C\mathbb E[x_i y_i\partial_{a_i} F]
       = C\mathbb E[\widehat X_i\widehat Y_i
                              \sqrt{a_i b_i}\partial_{a_i} F] .
$$
在 $\widehat X_i\ge v$ 且 $\widehat Y_i\le w$ 时，使用上式 Bessel 估计，因
$T^2\le(w/v^2)\widehat A_i\widehat Y_i$，得 (4) 的第二项。余下两处用 $0\le\partial_{a_i} F\le C A_i^*$。$\widehat X_i<v$ 时先付 $v$ 再对被动角取平均得到第一项，$\widehat Y_i>w$ 时对主动角取平均即第三项。

## 额外的球谐条件

假定对按[逐边高斯积分 (1)](subdivide.md#一份能同时读出所有角矩的局部记录)得到的被动角图，其原顶点 $i$ 到场点的前两次归一球谐为 $\widehat Y_i,\widehat B_i$，有某个 $2\le p<8/3$、$c>0$ 一致满足
$$
                    \widehat B_i\ge c\widehat Y_i^p .               \tag{5}
$$
只需在本构造下几乎处处成立。则
$$
    \boxed{\qquad
      \beta\in\mathcal D_N\quad\Longrightarrow\quad
          M_\infty(h)\gtrsim h^{1/(2+\delta)},\qquad
             \delta=\frac{6}{5(3p-2)}>\frac15 .
           \qquad}                                                   \tag{6}
$$

确实，令被动块有半径的二次谐波为 $B_i$。它是沿场方向的实坐标加上正交虚坐标后平方取均值。按 (5)，
$$
       \mathbb E[\widehat Y_i\mathbf1_{\widehat Y_i>w}\mid a]
                     \le C w^{1-p} B_i/b_i .
$$
活动三次谐波记为 $D_i$，则 $x_i^* A_i^*\le(A_i^*)^{4/5}(D_i^*)^{1/5}$。用两块同号荷的真正原图界，和 (1) 的本点半径处理，得到
$$
        \mathbb E[x_i A_i^* B_i/\sqrt{b_i}]
           \le C(\mathbb E A_i B_i)^{4/5}
                       (\mathbb E D_i B_i)^{1/5}
           \le C M^{21/5}.
$$
这里 $B_i\asymp b_i^2 B_i^*$ 由[固定荷局部度数](../disorder/charge.md#有限荷下的局部度数)或将被动角图先投影到含场平面。同号荷配对时两组复向量各自的模平方为零，双线性内积也为零，所以每条外腿都接到场端。

在 (4) 取 $v=M^\delta,w=M^{3\delta}$，得
$$
                  h(M-hM')\le C M^{3+\delta}
                                 +C\sqrt{hM}\, M^{(3+\delta)/2}.
$$
用 Young 可将混合项换成任意小的 $\varepsilon hM$ 与 $C_\varepsilon M^{3+\delta}$。取 $\varepsilon=1/8$，若 $M(h)^{2+\delta}/h$ 充分小，则 $h M'(h)/M(h)>3/4$。向小场积分时该比值 $M(h)^{2+\delta}/h$ 只会继续下降。因此同一次积分先给出 $M(t)\le M(h)(t/h)^{3/4}$，$0<t\le h$。再代入含平方根的估计，
$$
  0\le \log\frac{M(t)/t}{M(h)/h}
       \le C\int_t^h
        \left[\frac{M(s)^{2+\delta}}s+
                    \sqrt{\frac{M(s)^{2+\delta}}s}\right]\frac{ds}s
       \le C' .
$$
首个符号由 Lee–Yang 比值单调。故零场磁化率一致有界。选择磁化率发散的周期子列，再取[正场极限](../disorder/charge.md#从周期磁化率到下界)即得 (6)。没有对发散温度的集合形状作假设。

目前一般角图有[四次幂下界](../inequality/harmonic.md#结论)。[球面热核指数](../inequality/casimir.md#结论) $2d/(d-1)$ 在该文的图类上已知，$d\ge5$ 时可过 (5) 的指数门槛，但本构造的图一般不在该类中。本页未证明 (5)。
