# 一枚远端给出的逐点二点下界

**研究推导，待复核。** 用[带权浅层比较](mask.md)的三维临界自由 XY、$G,g,X_R$，令
$$
 A(y)=\lim_{|v|\to\infty}\frac{H_{0v}(y)}{G(v)},\qquad
 T_R=\sum_{y\in Q_R}A(y),\qquad Y_R=\sum_{y\in Q_R}K(y).
$$
这里 $K$ 为真二荷二点，$A$ 是[无限臂一访](../drift/cone.md)。有固定 $\delta>0$ 使
$$
 \boxed{\qquad
       1\lesssim g(R)\,[\,R^{3/2-\delta}+T_R\,],
        \qquad R^{3/2} g(R)\sqrt{Y_R}\gtrsim1 .
       \qquad}                                                      \tag{1}
$$
特别是若 $Y_R=R^{o(1)}$，则在**每个半径**都有 $G(x)\ge |x|^{-3/2-o(1)}$。这些不等式没有把轴值与盒平均直接等同。

## 远端与同一张浅层表

固定大 $R$，记 $b=g(\lfloor R/64\rfloor)$，取 $v$ 趋向无穷。由[固定平移比](../../large-charge/densityfree.md#任意方向的单端与双端)，对任意充分远的 $v$，在 $Q_{3R}$ 上 $G(v-y)\le2G(v)$。考虑任意有限诱导图中 $0\to v$ 的普通桥，对 $Q_R$ 做[六面首停](mask.md#在全部有限诱导图之前给出停止表)，此处按 $G(v)$ 归一。

对每面 $P$ 及二进宽度 $1\le d\le R/16$，仍有与诱导图无关的确定表 $\rho_{Pd}$ 支于原先的 $E_d$，满足
$$
              m_{Pd}=\sum_y\rho_{Pd}(y)
                   \lesssim R b\, d^{2-\kappa}g(d).
                                                                    \tag{2}
$$
具体地，在[浅层表 (2)](hole.md#统一的浅层表)的第一式用 $b d/R$，第二式用 $2G(v)$，各处分别替代原先的 $B_d$ 和 $C a_R$。第一式的折叠差分只依赖起点和止点，法距至少 $R/2$ 的轴差分用 $C b/R$ 即可。第二式及其在回返、短壳中的全部邻近位移都在上述固定平移范围内。故该文 (1) 给层和上界 $C R b\,G(v)d^{2-\kappa}$，再乘致停概率上界 $C g(d)$ 和归一因子即可。面上只付 $C R b$。表可依赖 $v$，先固定 $v$ 再取辅助盒的共同子列。

对深层保留普通一访，记 $T_R(v)=\sum_{y\in Q_R} H_{0v}(y)/G(v)$。因此对每个有限 $D$，
$$
    \frac{G^D(0,v)}{G(v)}
        \lesssim R^{5/4} b+b T_R(v)
            +\sum_{P,\ d\ge R^{1/4}}\rho_{Pd}(D).
                                                                    \tag{3}
$$
这里先对 $d<R^{1/4}$ 用 $g(d)\lesssim d^{-1}$。其余深度至少为 $R/16$ 时，致停份的命中概率至多 $C b$。$D$ 不含端点时仍成立。

## 负源仅铺在浅层

对 (3) 最后一项用[带权分区](../kelvin/weighted.md#分区和总代价)，每块 $E_d$ 增厚 $d$ 后仍在 $Q_{2R}\setminus Q_{R/2}$ 内。正源改成
$$
       w=\mathbf1_{\{0\}}+\frac b{G(v)}\mathbf1_{\{v\}} .
$$
在负源 $h$ 的全部可能支撑上 $G(w,x)\lesssim b$，故该文证明对 $\sum h=\varepsilon$ 有 $G(w,h)\lesssim\varepsilon b$。使初始自由盒充分大，让有号读数的截断误差至多 $\varepsilon b$。取同一个分区 $D,E$，总损失有
$$
   [G(w,w)-G^D(w,w)]+[G(h,h)-G^E(h,h)]\lesssim\varepsilon b.
$$
前一项至少为 $2b[1-G^D(0,v)/G(v)]$，后一项按原文用 $p_j$ 与增厚均匀窗的混合原样下界。于是
$$
  1-G^D(0,v)/G(v)\lesssim\varepsilon,\qquad
  \sum\rho_{Pd}(D)\lesssim\frac b\varepsilon
    \left(\sum\sqrt{m_{Pd}|E_d+Q_d|/X_d}\right)^2
       \lesssim\frac{R^3 b^2}\varepsilon R^{-\kappa/4},
$$
其中和只取 $d\ge R^{1/4}$，末步由 (2) 和 $d^3 g(d)\lesssim X_d$。固定充分小的正常数 $\varepsilon$，合并 (3) 并送远端得
$$
      1\lesssim R^{5/4} b+b T_R+R^{3-\kappa/4} b^2 .
$$
取 $\delta=\min(1/4,\kappa/8)$。由 $a+c^2\gtrsim1$ 对非负数蕴含 $a+c\gtrsim1$，将 $R$ 换成 $64R$，再由[无限臂的坐标单调](../../xy-threshold/dormant/cone.md#一个位移极限的向内锥)所得 $T_{64R}\lesssim T_R$，即证 (1) 首式。由[一访平方和与二荷盒和](../../xy-threshold/dormant/residence.md#结论)，$T_R\lesssim R^{3/2}\sqrt{Y_R}$，且 $Y_R\ge1$，故第二式也成立。

还可只用近期的二荷。固定 $0<\zeta<1/2$，在二进 $R$ 处记
$$
    M_R=\max_{l=1,2,4,\ldots,R}
           (l/R)^\zeta l^{3/2}\sqrt{K(l e_1)} .
$$
由[无限臂三次矩 (6)](../../xy-threshold/dormant/residence.md#厚壳总时间的三次矩)和 $\mathbb E T_x=A(x)/2$，每个倍壳的一访和至多为 $C l^{3/2}M_l$。用 $M_l\le(R/l)^\zeta M_R$ 求和，得
$$
      \boxed{\qquad
            R^{3/2}g(R)\,[M_R+R^{-\delta}]\gtrsim1 .
      \qquad}                                                       \tag{4}
$$
单点 $0$ 的费用可由 $R^{3/2}M_R$ 吸收。特别地，若 $R^{3/2}g(R)$ 在某列有界，则沿该列的二荷近期包络有严格正下界。
