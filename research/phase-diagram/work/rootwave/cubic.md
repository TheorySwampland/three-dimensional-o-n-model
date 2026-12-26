# 有序区化学势三次余项的系数下界

研究推导，待复核。三维最近邻单位球面，任一有序逆温，固定 $N\ge3$。$g$ 为沿第一格轴的一张内平面的零场化学势体增压，$e=g^*$，$m=m_*(\beta)$，$\rho$ 为体刚度。写 $n=N-2$。

## 结论

有以下带具体常数的下界，
$$
 \boxed{\begin{aligned}
      \liminf_{r\downarrow0}
         \frac{g(2r)-4g(r)}{r^3}&\ge\frac{N-2}{3\pi},\\
      \liminf_{r\downarrow0}
         \frac{g(r)-\rho r^2/2}{r^3}&\ge\frac{N-2}{12\pi},\\
      \liminf_{x\downarrow0}
         \frac{x^2/(2\rho)-e(x)}{x^3}&\ge\frac{N-2}{12\pi\rho^3}.
 \end{aligned}}                                                     \tag{1}
$$
这改进[逐块记录熵](equator.md#结论)。系数等于[正场局部展开 (2)](power.md#结论)中形式上把场置零得到的值，但那里的展开范围本身不容许这一步。本页没有证明反向上界。对 XY 已有[严格高于三次的上界](expense.md#结论)。

## 先保留一个小场

设 $\delta>0$ 为[小同面场的谱](fine.md#结论)所容许的充分小固定数，置 $h=r^{2+\delta}$。先在偶周期盒中，记 $p_j$ 为同面场 $hX$ 和偏移 $jr$ 的每点增压，$j=0,1,2$，$\Lambda_j$ 为全图的平面外记录边缘。给定记录 $z$ 后，令 $G_z(t)$ 为条件圆周图在实场 $h$ 下给定偏移 $t$ 的对数增量。因此
$$
        \log\frac{d\Lambda_j}{d\Lambda_0}
                       =G_z(jr)-V(p_j-p_0).
$$
直接相减有
$$
 \begin{aligned}
    V(p_2-4p_1+3p_0)
        &=3\mathsf D(\Lambda_1\Vert\Lambda_0)
               +\mathsf D(\Lambda_1\Vert\Lambda_2)\\
        &\hspace{8mm}
                +\mathbb E_{\Lambda_1}[G_z(2r)-4G_z(r)] .
 \end{aligned}                                                      \tag{2}
$$
末行由[条件圆周的倍增](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)非负。前两项用[两个不同偏移的记录熵 (1)](compare.md#结论)，先送体积再令 $r\downarrow0$。写 $\mathcal P$ 为同面联合体增压，则
$$
   \liminf_{r\downarrow0}
   \frac{\mathcal P(2r,h)-4\mathcal P(r,h)+3\mathcal P(0,h)}{r^3}
       \ge \frac{n}{24\pi}(3+5)=\frac n{3\pi}.                      \tag{3}
$$

## 撤去小场

对每个固定 $c>0$，
$$
         \boxed{\qquad
               \mathcal P(cr,h)=g(cr)+mh+o(r^3).
                \qquad}                                            \tag{4}
$$
上界来自[同面磁化上界 (1)](dyad.md#结论)，取 $q$ 充分接近三且小于三，对 $[0,h]$ 积分即可。下面证明下界，这一步不要求偏移后的磁化不低于普通零场磁化。

在周期盒从普通零场实自旋律 $\nu_0$ 出发，按给定平面外记录后的**无实场**圆周对数增量 $G_z^0(cr)$ 改权，
$$
        d\widetilde\nu=e^{G_z^0(cr)-Vg_V(cr)}\,d\nu_0 .
$$
这是实概率，角的条件律仍是未偏移圆周。由[无场记录熵 (3)](equator.md#一张真实的记录表)和[近三次余项上界](expense.md#结论)，对任意小固定 $\epsilon>0$，
$$
   \limsup_{V\to\infty}\mathsf D(\widetilde\nu\Vert\nu_0)/V
             \le [g(2cr)-4g(cr)]/3\le C_{\epsilon,c} r^{3-\epsilon}.
$$
取二次幂块宽 $L\asymp r^{-1-\delta/4}$，用完整块铺砌大周期。由[块模长的负矩 (1)](chaplet.md#结论)，取其参数为小常数乘 $L^{-2}$，用熵变分得
$$
  \limsup_{V\to\infty}\frac1V
       \widetilde\nu\sum_B L^3(m-|\bar s_B|)_+
          \le C_{\epsilon,c}\left(L^{-1}+L^2 r^{3-\epsilon}\right).
$$
而[块场方向逐份选择 (4)](expense.md#场方向可以逐块另选)允许给每块独立均匀方向，再与同面真实场比较。取对数并用 Jensen，得
$$
 \mathcal P(cr,h)-g(cr)
     \ge mh-C_{\epsilon,c}h\left(L^{-1}+L^2r^{3-\epsilon}\right)
                           - C L^{-3}\log(2+h L^3).
$$
确实球面角平均的对数至少为 $h L^3|\bar s_B|-C\log(2+hL^3)$。取 $0<\epsilon<\delta/2$，右侧两份误差都是 $o(r^3)$，证明 (4)。这里体积只需沿完整块的倍数趋于无穷，压强极限相同即可。$c=0$ 时 (4) 由普通实场余项 $O(h^{3/2})$ 得出。

将 (4) 放入 (3) 得 (1) 首行。记 $D(r)=g(r)-\rho r^2/2\ge0$。固定任意 $b<n/(3\pi)$，充分小 $r$ 上
$$
          D(r)\ge4D(r/2)+b r^3/8 .
$$
反复折半并求几何和，得第二行。对偶式中，若测试偏移 $t$ 偏离 $x/\rho$ 至少 $\epsilon x/\rho$，则已从二次上界损失 $\epsilon^2 x^2/(2\rho)$。其余处 $|t|\ge(1-\epsilon)x/\rho$，用第二行再送 $\epsilon\to0$，得末行。
