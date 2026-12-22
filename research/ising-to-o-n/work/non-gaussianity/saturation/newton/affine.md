# 读横坐标后的仿射磁源不等式

**研究推导，待复核。** 以下是有限图公式。它在同一张带报告的图上同时比较带号的普通磁腿和依赖未见自旋的仿射磁腿。取任意有限 $N\ge3$、零场铁磁单位球面图。记
$$
     (X_i,Z_i,Y_i)=\sqrt2\,s_i,\qquad
       X_i,Z_i\in\mathbb R,\quad Y_i\in\mathbb R^{N-2}.
$$
固定非负非零窗 $f$，$M=X_f$，$V_0=\mathbb E M^2$，
$\delta=V_0^2-\mathbb E M^4/3$。给定全部 $Y$ 后，余下的 $X,Z$ 是零场圆周图，平方半径为 $1-|Y_i|^2/2$，读数仍含 $\sqrt2$。定义
$$
     R_i=\mathbb E[X_i M\mid Y],\qquad
     Q_{ij}=\mathbb E[X_i M Z_j Z_f\mid Y],\qquad
     V=R^\top f,\quad I_i=Q_{ii}.
$$
在给定 $Y$ 的圆周图上，$I_i$ 是质量 $V$ 的普通 $f,f$ 桥在 $i$ 处的实际时间积分。确实，两种指定颜色切开一枚停留，按[绝对时间 (5)](../../traceaxis/active.md#普通链的绝对时间)合回去即得。$Q$ 逐项非负，并有
$$
            RR^\top-Q\succeq0,\qquad
                  \mathbb E f^\top Q f= V_0^2-\delta .
$$
第一式见[条件平面差](../../insert/excess.md#差矩阵)，第二式用原图旋转。$Q$ 本身不要求半正定。

## 后验的约束

任给一份报告，使得读完后对自旋的似然比正比于
$$
     \exp\!\left(\sum_i o_i\cdot Y_i-\frac12\sum_i Y_i^\top S_iY_i\right),
                  \qquad S_i\succeq0 .
$$
帽子表示该后验均值。参数给定报告后固定。允许 $S_i=0$ 或奇异。对任意实 $a_i$ 及 $b_i\in\operatorname{ran}S_i$ 令 $h_i=a_i+b_i\cdot Y_i$，$S_i^+$ 表示在像上的逆、核上为零。有
$$
  \boxed{\qquad
     \mathcal D(h)=
       \left(\widehat{R^\top h}\right)^2
        -\widehat{h^\top Q h}
        +\sum_i \widehat I_i\, b_i^\top S_i^+ b_i\ \ge0 .
              \qquad}                                             \tag{1}
$$
这是 $(a,b)$ 的一个半正定二次型。可以看完整个报告后再任意选系数，但 $a,b$ 不能继续读报告以外的 $Y$。特别，$b=0$ 时有
$\widehat R\widehat R^\top-\widehat Q\succeq0$，这比对条件平面差取均值少掉了 $R$ 的后验协方差。

**证明。** 在带报告图再乘
$$
      \exp\!\left(u\sum_i h_i X_i
                    -\frac{u^2}2\sum_i c_i X_i^2\right),
                       \qquad c_i=b_i^\top S_i^+b_i .
$$
单点二次代价正好是
$(Y_i-u S_i^+b_i X_i)^\top S_i(Y_i-u S_i^+b_i X_i)/2$。它和全部线性场仍不看 $Z$ 轴。故[实向量 Wick 比较 (1)](../../../continuity/real-wick.md#被标记的一条路)在这张图上给出
$$
             \langle Z_f^2\rangle_u-
                         \operatorname{Var}_u M\ge0 .
$$
这里用 $f\ge0$，对 $a_i,b_i$ 的符号没有限制。在 $u=0$ 两项相等。取二次系数时分母项抵消。由 $X,Z$ 的共同转角，
$$
   \frac12\mathbb E[(M^2-Z_f^2)X_iX_j\mid Y]=Q_{ij}.
$$
确实 $M,M,X_i,X_j$ 的四阶矩由三个正交配对系数相加，减去第一种配对后余下两项相等。给定 $Y$ 时可以另乘 $h_i h_j$。因此二次系数恰是 (1)。

## 两种直接形式

给定同一份报告，任取实数表 $d$，有
$$
  \left|\widehat{R^\top h}\ d^\top\widehat R-
                       d^\top\widehat{Q h}\right|^2
       \le\mathcal D(h)
                   \left[(d^\top\widehat R)^2-d^\top\widehat Qd\right].
                                                                    \tag{2}
$$
这是 (1) 对 $h,d$ 的 Cauchy 不等式。若 $d\ge0$，第二因子至多为 $(d^\top\widehat R)^2$，特别可以逐点选 $d$。因此对每一个报告，$R$ 分量正的全部位置同时有
$$
     \sup_i\left|\widehat{R^\top h}
               -\frac{\widehat{(Q h)_i}}{\widehat R_i}\right|
                          \le \sqrt{\mathcal D(h)}.                 \tag{3}
$$
当 $\widehat R_i=0$，该行 $\widehat Q$ 为零，从上确界中略去。没有因磁腿很弱而多付费用。下一页给出一组完全在[零场横向报告](flow.md)上构造的 $h$，使 $\widehat{R^\top h}=V_0$，而 $\mathbb E\mathcal D(h)\le\delta$，任意精度均适用。
