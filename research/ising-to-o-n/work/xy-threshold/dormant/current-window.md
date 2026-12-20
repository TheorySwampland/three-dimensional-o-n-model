# 一荷与真空的整片外部箭头估计

三维最近邻铁磁 XY 的零场自由立方盒热力学极限。$\mathcal R$ 为无源有向流概率，$\mathcal Q_x$ 为[从 $x$ 出发的普通单源](../../embedding/association/source-tail.md)。底边两个方向的重数全部分别记录。$Q_L=[-L,L]^3$，$D$ 是其中全部内边，$E$ 是其余全部边，$I$ 是 $D$ 的子集。记
$$
 B_\nu(I,E)=\|\nu_{I,E}-\nu_I\otimes\nu_E\|_{\rm TV},
$$
总变差取事件上确界。这里 $I$ 可以有许多边，$E$ 为**无限**边集。以下推导待复核。

## 结论

假设 $\beta_\chi<\beta_m$，则在两阈值间的同一温度满测集上，对每个 $\epsilon>0$ 有 $C=C_{\beta,\epsilon}$，使任意充分大 $L$、$I$ 支在 $Q_{L^{1/10}}$、$m=|I|$ 时，
$$
 \boxed{\begin{aligned}
   B_{\mathcal R}(I,E)&\le C e^{Cm} L^{-1/2+\epsilon},\\
   B_{\mathcal Q_o}(I,E)&\le C e^{Cm} L^{-3/20+\epsilon},\\
   \|(\mathcal Q_x)_E-(\mathcal Q_{x'})_E\|_{\rm TV}
            &\le C |x-x'|_1 L^{-3/20+\epsilon}
                  &&(x,x'\in Q_{L^{1/10}}).
 \end{aligned}}                                                      \tag{1}
$$
因此前两项允许 $c\log L$ 条原边，$c>0$ 充分小。加上窗口内及远外部的局部独立配对也成立，只需预留一层，保证相应顶点的全部入射箭头均在所读范围。并未把一荷和真空本身在整个外部作比较。二者外部的净通量不同。

第二项还给一个局部逼近。在下述证明中有一个 $z$，$|z|_\infty\asymp L^{1/5-\delta}$，$\delta>0$ 依 $\epsilon$ 选得充分小，可将 $(\mathcal Q_o)_I$ 替成 $Q_L$ 自由盒中 $o-z$ 的普通源流在 $I$ 上的边缘，仍有同一误差阶。

## 盒内点积误差

记 $c(U)$ 为任意中性表的整数荷期望，$G(x)=c(o-x)$，$C_d$ 是对应余弦。写 $c_D$ 为只留 $D$ 的读数，定义
$$
     \delta_L=\max_{e\subset Q_{L/2}} [c(e)-c_D(e)] .
$$
此处最大值取近邻底边，$e$ 在荷表中表示选定方向的一单位差。几乎每个正温度参数都有
$$
                         \delta_L=O_\beta(L^{-1}\log^2(2L)).         \tag{2}
$$
事实上由 Ginibre 可将 $D$ 缩到以所读边的一端为中心、半径 $\lfloor L/3\rfloor$ 的盒。取边长 $l=\lfloor L/4\rfloor$ 的自由立方盒，刚才的差值上界又被此小盒中同向任一边的点积亏损控制，因把那条边平移至观察处后，小盒是前一盒的子图。将三方向全部内边的亏损相加，在紧温带上积分，结果为 $O(l^2)$。确实按体积倍数取无限与有限压强之差，在两个端点均为 $O(l^2)$，用小盒平铺大立方体，删去盒间边即可。压强导数给出上述各项和与缺少的边界边，后者也非负；亦可先在大盒对每条边积分再取极限。除以小盒同向边数得到 $O(1/L)$ 的积分界。在二进 $L$ 上用 Markov 与可和性，最后用所述以读出点为中心的子盒夹住相邻半径即得 (2)。

混合两套普通边强 $J\ge J'$ 时，整数荷 $u$ 在同一逐点奇偶类上的矩阵
$$
                c_J((u+v)/2)c_{J'}((u-v)/2)
$$
半正定。证明用[两组供体的 Gram 展开](../donor.md#保留供体差的-gram-矩阵)，把场换作边角差即可。具体地，成对的指数中每条边给
$(J_e+J'_e)\cos\nabla_e\alpha\cos\nabla_e\gamma+
 (J_e-J'_e)\sin\nabla_e\alpha\sin\nabla_e\gamma$，展开后系数非负。对 $c,c_D$ 使用此矩阵，将 $v_{i-j}-v_{j-i}$ 与 $v_{i+j-2z}$ 作内积，得到
$$
 \left|\frac{c_D(i-z)}{G(i-z)}-\frac{c_D(j-z)}{G(j-z)}\right|
      \le\frac{\sqrt{2\delta_L c(i+j-2z)}}{G(i-z)G(j-z)}
      \le\frac{\sqrt{2\delta_L}}{\sqrt{G(i-z)G(j-z)}}                  \tag{3}
$$
对 $i,j$ 相邻且在 $Q_{L/2}$ 成立。末步是[同址比较](midpoint.md#多对补边)。

由[假设温带的下界](../../infrared/inverse.md)，$G(v)\gtrsim(1+|v|_\infty)^{-3/2}$。在 $i=z$ 处比值为一，故任取 $0<\delta<1/20$，
$$
     \sup_{i,z\in Q_{2r}}
        |c_D(i-z)/G(i-z)-1|\le C_\beta r^{5/2}\sqrt{\delta_L}=o(1),
                    \qquad r=\lfloor L^{1/5-\delta}\rfloor.           \tag{4}
$$
也就是说，自由盒点积的这一相对精度只需局部键能亏损及齐次下界。

## 两张图的全部内外重数

先在任一大有限图计算。将边分成 $I,A,E$ 三组，$A=D\setminus I$。下标 $0$ 表示只留 $A$ 的图，各 $Z$ 均用同一顶点集。记 $r_1,n$ 为 $I,E$ 的全部有向重数，$\alpha_1,\omega$ 为它们对余图插入的荷，即相应箭头散度的负值，$w_1,w_n$ 为其两方向阶乘权。在仅留 $A$ 的图上允许出现孤点。取 $I$ 的另一份记录 $r_2$，复用下标 2。原点和辅助点 $z$ 都在 $Q_L$ 内，真实负端 $y$ 可在最外部。

[整数荷行列式](../rank.md#两对任意一荷)给
$$
\begin{aligned}
 &|c_0(o+\alpha_1+\omega-y)c_0(o+\alpha_2-z)
          -c_0(o+\alpha_2+\omega-y)c_0(o+\alpha_1-z)|^2\\
 &\qquad\le 2\operatorname{Cov}_0(C_{\alpha_1-\alpha_2},C_{z+\omega-y})
         \,c_0(2o+\alpha_1+\alpha_2+\omega-y-z).
\end{aligned}                                                        \tag{5}
$$
这一步不对箭头数截尾。乘以 $w_1w_2w_n$ 对左边的绝对值求和，用 Cauchy–Schwarz。写 $+$ 为原图在 $I$ 上将强度加倍，$-$ 为原图在 $I$ 上删边。由于每一整组箭头反向保持其权，右边的两个因子分别求和后恰为
$$
  \frac{Z_+}{Z_0}\left[
        c_+(z-y)-\frac{Z_{0+2I}\,Z_-}{Z_0 Z_+}\,
                             c_-(z-y)\right],
                \qquad
  \frac{Z_+}{Z_0}\,c_+(2o-y-z).                                      \tag{6}
$$
这里 $0+2I$ 表示只留 $A$ 及加倍的 $I$。例如第一项中的联合余弦平均恢复全部三组指数并留下 $C_{z-y}$，两个均值的乘积使两个 $I$ 与 $E$ 在不同图上恢复，因此须保留所写的配分比。

令 $Q$ 为原图 $o-y$ 流，$Q'$ 为 $D$ 图 $o-z$ 流。左边的乘积权总归一因子为
$Z Z_D c(o-y)c_D(o-z)/Z_0^2$。先将 $r_2$ 边缘化再用三角不等式，于是
$$
 \|Q_{I,E}-Q'_I\otimes Q_E\|_{\rm TV}
     \le \frac{Z_+ Z_0}{Z Z_D}
       \frac{\sqrt{[c_+(z-y)-\rho c_-(z-y)]\,c_+(2o-y-z)}}
            {c(o-y)c_D(o-z)},\qquad
             \rho=\frac{Z_{0+2I}\,Z_-}{Z_0 Z_+}.                    \tag{7}
$$
总变差中的 $1/2$ 已吸收常数。对无源图可把 (5) 中 $o,y,z$ 都换成空表，(7) 右端的根式就只剩 $\sqrt{1-\rho}$。

## 配分比与加倍的代价

以下 $0<\eta<1$ 固定，$C_\eta$ 可依赖温度紧区间。大盒先取自由极限。所有只在 $I$ 上局部更改的配分比及荷矩都有极限。对 (7) 的左边先取任意有限个外部坐标再过极限，最后取上确界即可。记
$$
 b_e(z,y)=\frac{\operatorname{Cov}(C_e,C_{z-y})}{G(z-y)} .
$$
有
$$
 \begin{aligned}
  0\le1-\rho &\le C_\eta e^{C_\eta m} m\, \delta_L^{1-\eta},\\
  0\le c_+(z-y)-c_-(z-y)
      &\le C_\eta e^{C_\eta m} G(z-y)
                                \sum_{e\in I} b_e(z,y)^{1-\eta},\\
  c_+(2o-y-z)&\le e^{C m}c(2o-y-z).
 \end{aligned}                                                       \tag{8}
$$
另 $Z_+ Z_0/(Z Z_D)\le e^{C m}$，这是有限条边的逐构形比较。

核对 (8)。将 $I$ 的边强同时置为原强度的 $t$ 倍，$t\ge0$。$-\log\rho$ 是
$$
      \beta\int_0^2 \sum_{e\in I}
              [c_{\rm all,t}(e)-c_{D,t}(e)]\,dt ,
$$
两图分别保留和删去全部外边。第二式的左端是相同积分中把差换成 $\operatorname{Cov}_{\rm all,t}(C_e,C_{z-y})$ 的结果。第一被积项乘以两个配分，第二被积项乘以同图配分平方，各是 $t$ 的非负系数幂级数。前者是 (3) 前双角展开中的差向量平方，后者是同一展开中两余弦协方差的正弦平方公式。因此 $0\le t\le2$ 时，未归一项至多为在 $1$ 和 $T=2^{1/\eta}$ 处的值按 $1-\eta,\eta$ 次幂的乘积，由逐项比较及 Hölder 得到。配分变化至多付 $e^{C_\eta m}$。在 $T$ 处第一项至多二，第二项至多 $C_\eta e^{C_\eta m}G(z-y)$。确实对正荷数至多二的荷表 $P$，$1\le t\le T$ 时
$$
               c_{\rm all,t}(P)\le e^{C_\eta m} c(P).
$$
只需沿 $I$ 逐边积分带荷配分的对数导数，它是相应边平均总重数除以边强，由[固定荷数的边重数界](../../switch/visit/mark.md#余荷固定时的边占用矩)一致控制。导数本身的点积版本亦由同一上界乘 $c_{\rm all,t}(P)$ 控制。这也给 (8) 末式。

## 选辅助点

把 (7) 送 $|y|\to\infty$。有
$$
      G(z-y)/G(y)\to1,\quad b_e(z,y)\to b_e(z),\quad
      c(2o-y-z)/G(y)\to A(z)\le G(z),
$$
分别由[普通一荷极限](../separation.md)、[局部通量](../profile.md)、[普通单臂](../zero.md)得到。仍先对任意有限组外部边取极限。将 (8) 代入 (7)，在 $z\in Q_{2r}$ 用 (4)，得
$$
 \|(\mathcal Q_o)_{I,E}-Q'_I\otimes(\mathcal Q_o)_E\|_{\rm TV}
 \le C_\eta e^{C_\eta m}
      \sqrt{\frac{m\delta_L^{1-\eta}+\sum_{e\in I} b_e(z)^{1-\eta}}{G(z)}} .
                                                                         \tag{9}
$$
由[温度预算 (3)](../profile.md#单位源和温度预算)，在候选温带几乎处处，对每个最近邻方向有
$\sum_{z\in Q_{4r}} b_{o-u}(z)\le C_\beta\log^3(2r)$。平移及 $I$ 的位置限制给出 $r\le |z|_\infty\le2r$ 的一点满足
$$
                    \sum_{e\in I} b_e(z)
                       \le C_\beta m\,r^{-3}\log^3(2r).
$$
代入 (9) 并用 $G(z)\gtrsim r^{-3/2}$，所得上界为
$C_\eta e^{C_\eta m} r^{-3/4+3\eta/2}\log^{3/2}(2r)$，(2) 的项更小。对任意所给 $\epsilon$，先选充分小的 $\delta,\eta$ 即得 (1) 第二项，去掉 $Q'$ 只须将 (9) 再投影至 $I$ 并用三角不等式。无源版本只用 (8) 第一式、(2)，也可去掉 $D$ 内自由律而得第一项。

## 移动源点

对相邻 $x,x'$ 令 $d=x-x'$。这次不用任何内边记录，保留 $D$，对外部全部 $n$ 使用
$$
 \begin{aligned}
 &|c_D(x+\omega-y)c_D(x'-z)
          -c_D(x'+\omega-y)c_D(x-z)|^2\\
 &\qquad\le 2\operatorname{Cov}_D(C_d,C_{z+\omega-y})
                                  c_D(x+x'+\omega-y-z).
 \end{aligned}
$$
用 $w_n$ 求和与 Cauchy–Schwarz，两个带荷因子归一后只差
$$
           \langle C_d C_{z-y}\rangle-c_D(d)G(z-y)
              \le G(z-y)[b_d(z,y)+\delta_L]
$$
和 $c(x+x'-z-y)$。在左边把第二个测度的质量调成第一个的质量，至多再付一次原 $\ell^1$ 差，因为两总质量的差已由它控制。送 $y$ 远去，得
$$
 \|(\mathcal Q_x)_E-(\mathcal Q_{x'})_E\|_{\rm TV}
       \le C\frac{\sqrt{[b_d(z)+\delta_L]a_{x+x'-z}}}{c_D(x'-z)} .
                                                                         \tag{10}
$$
由同号四腿上界，$a_{x+x'-z}\le G(x-z)+G(x'-z)\le C G(x'-z)$。对 $z$ 仍在上述壳中选择，用 (4) 和平移后的 $b_d$ 预算即得每步 $O_{\beta,\epsilon}(L^{-3/20+\epsilon})$。沿盒内最短路相加，证毕。虽然这些界能同时保留所有远边上的方向信息，尚未由此排除假设温带。
