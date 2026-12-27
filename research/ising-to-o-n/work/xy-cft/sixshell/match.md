# 变动实基点的中心递推和所有给定阶的驻定约束

**研究推导，待复核。** 取[厚图](../transport/thick.md)，实零点 $y$ 在[标记子式](mark.md)的假设下。用同一组检测柱 $\mathbf X$。写 $p=q^\#_{Z^\circ(y)}$，$x_*+y=p\mathbf X$。采用[整胞弱矩谱](../extended/weak.md)、[预定高矩谱](../analytic/packetmoment.md)和[移动三次带](../extended/transit.md)，记 $B=b^{3-D}$ 限制在实对称磁三次簇 $E$，其整胞读投影和提升记作 $J_c,U_c$。$B$ 允许分裂。这里 $B$ 与磁表的模板倍率无关。

## 结论

固定正整数 $n$，允许依赖 $n$ 和指定矩把 $y$ 的邻域缩小。以 $\mathcal Q_y,F_y$ 表下面定义在 $p$ 的第 $n$ 阶中心图和柱漂移，自变量是相对 $p\mathbf X$ 的增量。对任意 $a(t)=y+\sum_{i=1}^n t^i u_i$，有
$$
 \boxed{\quad
   h(a)=0\bmod t^{n+1}\quad\Longrightarrow\quad
    \begin{cases}
         F_y(a-y)=0,\\
         \mathcal Q_y(a-y)=q^\#_{Z^\circ(a)}
    \end{cases}
                          \quad\bmod t^{n+1} .
     \quad}                                                       \tag{1}
$$
允许复方向。第二式对全部有限柱同时成立。若 $|u_i|\le1$，右端各阶在 $B_R$ 上相对 $p$ 的密度有任意预定有限矩 $C(1+R)^C$。在这个结论里不要求 $h^{-1}(0)$ 在 $y$ 附近光滑，也不要求每条短弧都有无穷延长。

## 在整条三次簇上取中心

用 $C_p f=f-pf$ 及[后验势变换](reverse.md#结论)。逐阶构造
$$
  W(z)=U_cz+O(z^2),\quad pW=0,\quad J_c W=z,\qquad
  T(z)=Bz+O(z^2),\qquad Q(z)=p+O(z),\quad Q(z)1=1
$$
满足
$$
       C_p\mathcal T(W(z))=W(T(z)),\qquad
       Q(z)=Q(T(z))\mathscr L(W(z)).                              \tag{2}
$$
只读到 $n$ 次。对势和各个连续多线性式使用[层权](../relative/graded.md#按阶的空间)，对所需任意有限组权及矩取得一致常数。下文称任意阶矩时都是这个量词次序。

第一式在 $j\ge2$ 阶给
$$
             W_j(Bz)-\mathcal P W_j(z)+U_c T_j(z)=R_j(z)
$$
其中 $R_j$ 已知且居中。先用 $J_c$，得到 $T_j=J_c R_j$。在严格低于三的各非真空低带以几何级数向反向解，因其本征值大于 $1+\delta$，$\|B\|^j$ 可小于 $1+\delta/2$。在高带用
$$
                  \sum_{l\ge0}\mathcal P^l
                          R_{j,\rm high}(B^{-1-l}z).
$$
由[整胞高矩 (1)](../analytic/packetmoment.md)可将 $\|B^{-1}\|^j$ 控在其衰减余量中。带层权的同一估计可先对局部输入逐层扣去有限柱右逆，再用[一次给出整个终端的 (4)](../extended/weak.md#一次给出整个终端)的截幅证明，在半宽 $C(r+l+1)$ 以外按空间指数估计，里面用高矩时间估计。故只索取更高固定矩及层权。所有几何级数在二阶中唯一，高矩解是同一份。有限次乘法和混合导数按[分阶估计 (5)](../relative/graded.md#有限阶混合算子)连续。

第二式在 $j\ge1$ 阶给
$$
              Q_j(z)-Q_j(Bz)\mathcal L=S_j(z),\qquad S_j(z)1=0 ,
$$
由 $S_j$ 及其迭代求解。这里 $\mathcal L=\mathscr L(0)$。对任意固定 $1<v_0<v<\infty$ 及层权 $d$ 有
$$
   \|\mathcal L^l f-pf\|_{v_0,d}
                \le C e^{-cl}\|f\|_{v,d'}                           \tag{3}
$$
于某个 $d'$。确实对半宽 $r$ 的局部输入先按 $v$ 阶归一，在 $e^{\epsilon l}$ 截幅，以[实反向 (4)](../extended/transit.md#反向的一步和固定检测柱)及 $v_0$ 阶概率收缩分别处理截幅内外，在无层权时得到时间指数。半宽 $s>C_b(1+r)$ 的空间尾可单独按 $e^{\epsilon s}$ 截幅及完整报告带估计。这是[终端截幅](../extended/weak.md#一次给出整个终端)中只留一个输入的版本。再于 $s=C'(1+r+l)$ 分段即可。以 $v_0$ 略小于 $v$ 使用 (3)，缩小 $y$ 邻域使 $\|B\|^j$ 在其余量内，得到 $Q_j$ 对任意 $v>1$ 下充分高层权连续。每次施混合导数和更早的 $Q_i$ 时，可在一与 $v$ 之间预留有限个严格间距，给各个势插入索取充分高矩。限制到半宽 $R$ 的柱即得 $Q_j$ 在任意预定对偶矩下的密度多项式界。

由[反向协方差式 (3)](../extended/transit.md#反向的一步和固定检测柱)及第二式的一次项，
$$
                Q_1(z)f=\mathscr D_{y,z} f,\qquad
           z\longmapsto Q_1(z)\mathbf X\text{ 有一致有界逆}.
$$
因此以 $\Phi(z)=(Q(z)-p)\mathbf X$ 换元，置
$$
         F_y(v)=\Phi(T(\Phi^{-1}v))-v,\qquad
                \mathcal Q_y(v)=Q(\Phi^{-1}v).
$$
取逆仍只指固定阶。

## 根梯度商上的线性式

设 $Z$ 为居中不变势，在 $3/2$ 阶有充分高固定层权。给 $v\in E$，若
$$
              \partial(1-\mathcal P)Z=\partial U_c v ,
$$
则
$$
           \partial Z=\partial U_c w,\qquad
                  v=(1-B)w,\qquad w=J_c Z .                        \tag{4}
$$
先说明任一满足 $\partial D=0$ 的居中不变势，其整低带投影 $JD=0$。对每个固定 $l$，$\partial\mathcal P^l D=0$。这是[改一枚输出时的两个根补法](../weakform/upgrade.md#三次方权的势和根)，只用正底和真实报告环。细节上可在每个固定 $l$ 次计算时逐次略降矩以保持三次方层权，给 $l$ 一致的估计另用实谱。由[弱矩谱 (1)](../extended/weak.md#结论)及[低层根左逆](../analytic/frameinverse.md#低层有共同左逆)得
$$
                            |D_b^l JD|\le C_D e^{-cl},
$$
其中 $D_b$ 为全部低带的 $b^{3-D}$，三次簇的逆增长取得小于 $e^{c/2}$。这证明所称消去。应用于 $D=(1-\mathcal P)Z-U_c v$ 时，一次 $\mathcal P$ 所需多项式层权与稍低矩已预留。因此 $Z$ 的严格低层投影消失，且 $v=(1-B)J_c Z$。余下 $Z-U_cw$ 只有高层，在根梯度下与自身的任意次整胞转移相同。再用弱矩谱送次数到无穷得 (4)。

## 比较最高阶

记 $\nu=q^\#_{Z^\circ(a)}$，$z(t)=\Phi^{-1}(a-y)$。按 $m=1,\ldots,n$ 归纳
$$
      \nu=Q(z),\qquad T(z)=z,\qquad
             \partial H_j=\partial[t^j]W(z)\quad(1\le j\le m)
                   \pmod {t^{m+1}},                                \tag{5}
$$
其中 $H_j$ 来自[一枚标记的极限](interior.md#从一枚标记到局部势)。低于 $m$ 阶时由 $Q$ 的高矩给该文的 (1)。零阶用实驻定律。按该文 (5) 和[驻定后验 (1)](reverse.md#结论)，把低阶换为 $W(z)$，最高阶保留 $H_m$，所得势 $W^*$ 满足
$$
                \partial W^*=\partial\mathcal T(W^*),\qquad
                   \nu=\nu\mathscr L(W^*)\quad\bmod t^{m+1}.
$$
令
$$
    Z=C_p[t^m](W^*-W(z)),\quad v=[t^m](T(z)-z),\quad
                        \Lambda=[t^m](\nu-Q(z)).
$$
减去 (2) 的第一式即得 $\partial(1-\mathcal P)Z=\partial U_c v$。用 (4)，$Z$ 的根梯度等于 $U_c w$ 的，且 $v=(1-B)w$。减去第二式给
$$
       \Lambda(1-\mathcal L)f
               =\mathcal B_p(f,U_c w)-Q_1(v)\mathcal L f .
$$
这里 $\mathcal B_p$ 为一阶后验协方差的实平均。将 $Z$ 换为 $U_c w$ 只用[单个弱矩下的零根消去](../weakform/upgrade.md#一次给定的分阶弱势)，且只在一阶作用于固定有界柱。用 (2) 的一次项，右边恰为 $Q_1(w)(1-\mathcal L)f$。两泛函都杀常数，在二阶充分高层权上连续，故按 (3) 或先对有界柱用[反向实估计](../extended/transit.md#反向的一步和固定检测柱)得 $\Lambda=Q_1(w)$。再取 $f=\mathbf X$，按[检测式](fiber.md#结论)及 $z$ 的定义有 $\Lambda\mathbf X=0$，故 $w=0$，$v=0$。这证明 (5)，并将 $\nu_m$ 的可用矩升到下一步所需的高矩。

最后各项都是 $u_i$ 的权齐次读数，伸缩 $t$ 解除方向大小的限制，得到 (1)。本页只从 $h$ 的有限阶消失推出在新中心的消失，未证明反向或与 $|h|$ 相比的首项下界。
