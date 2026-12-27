# 把场置于较强块，得到任意实键扰动下的磁化窗口

研究推导，待复核。三、四分量。取[零场夹逼](sandwich.md)的 $l,u,\Delta,v,J^0$，也允许给定非负实场表 $h_x$ 沿 $X$。比较图里较强块 $A$ 含 $X$，$|A|=N-2$，较弱块 $B=(W,Z)$ 没有场。以下的 $S,L_*$ 在初始各向同性图、同一份场读出。此处的正场位置与[原相界](width.md)不同。

## 两次切口

写 $m_i=E X_i$、$K_B(x,y)=E W_x W_y$、$P(x,y)=E X_x X_y$，均用比较图。令 $K_A^\circ$ 为两点间按强键计价的单实色指定路，不许接到真场腿。重写
$$
       T^0_{xy}=\sum_a v_a E_0[W_x W_a Z_a Z_y],
$$
初始各向同性图和比较图都保留同一场。则逐项有
$$
 \boxed{\begin{aligned}
    K_A^\circ h&=m,\qquad
                  K_B\le K_A^\circ\le P\le K_A^\circ+m m^{\mathsf T},\\
    0\le m-K_B h&\le C T^0 h+C T^0\Delta m,\\
    0\le K_A^\circ-K_B&\le C T^0+C T^0\Delta P .
       \end{aligned}}                                                \tag{1}
$$
对任意 $l\le J\le u$ 的同场各向同性图，若 $m^J$ 为对应磁化，有 $K_B h\le m^J\le m$。

确实去掉指定场腿给第一式。$P\ge K_A^\circ$ 由实配对正性，另一侧用[实向量协方差的标记路界 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。$K_B$ 只是把这条路按弱键计价。同场各向同性图上两根空轴的行乘 $h$ 就是磁化。提高含场块的键、降低无场块的键，按两块表序，第一块实际磁化增加，第二块普通二点下降。第一块条件图是实号或同向实场圆周，两者都有所需的单调性。

将[精确切口 (2)](sandwich.md#有限图)反向，至多两根弱色段，剩下的至多一根强色段在**右端**。没有强色段的部分是只选一步，给 $C T^0$。至少选两步时只在弱侧作近邻移动，把两枚弱标签并在一起。这里若用第一行后半确定的路径配对限制，移动时必须先决定强段的处理方式。

* 要估计最后一行，可直接允许强段两枚 $X$ 标签不互接，这给真实纵向 $P$ 对应的两根标签。保留它们和弱侧的四根标签一起作移动。
* 要估计第二行，先给强段的远端求和乘 $h$，该段就变成从断口接到真实场腿。在移动时只留一根 $X$ 标签。

这两种情形都只移动一枚空轴标签。给定所有绝对值后用独立实号展开，局部度数与[六枚实标号的证明](triangle.md#沿路长度的二阶矩)相同。移动后按两块半径条件化，$A$ 块的一点 $X$ 或两点 $XX$ 条件均值随本块半径不减，$B$ 块的带一访角荷条件均值反向。分为乘积，再将弱块一访换到初始图上估，分别得到 $C T^0\Delta P$ 和 $C T^0\Delta m$。对有界度图，$v$ 吸收在同一处的删边权重。这证明 (1)。特别第二行没有先对 $P$ 求行和。

## 齐次起点，终点可以逐边改变

三维最近邻偶立方周期，$J^0=\beta$，$h_i=t\in(0,1]$，取 $|\beta-l_e|+|u_e-\beta|\le\delta$。在起点记 $M=M_\beta(t)$、$S=M/t$、$L_*$ 为两端自由的无场轴开路平均步数。若
$$
                        \delta\sqrt{S L_*}\le c ,
$$
则有
$$
 \boxed{\begin{aligned}
   \max_i m_i&\le 2 M,\\
   \max_i[m_i-(K_B h)_i]&\le C M(\delta L_*+\delta^2 S L_*),\\
   \max_{x,y}[P(x,y)-K_B(x,y)]&\le C\big[
                 M^2+(\delta+\delta^2 S)(\sqrt S+S^2/V)\big] .
 \end{aligned}}                                                      \tag{2}
$$
$V$ 是体积。特别任意中间同场各向同性键表的磁化与初始值之差满足第二行。核与磁化允许在有限图上任意取上确界。

事实上 $K_B$ 的行和至多 $S$，$T^0$ 行和至多 $C\delta S L_*$，后一条在各向同性图用两枚空轴切口合点。并有
$$
                \sup_{x,y} T^0_{xy}
                     \lesssim \delta(\sqrt S+S^2/V).
$$
确实两枚同点标签的指定收缩至多两倍对应两点之积，见[一访矩阵](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#一访的矩阵)，亦见[带场两路 (6)](entropy.md#换色随后截断步数)。求和用 Cauchy 和[红外平方和](shell.md#从壳和到平方)。因此在 (1) 第二行用 $\ell^\infty$ 范数，小常数吸收 $C\delta^2 S L_*$，并用 $L_*\lesssim S$，即得 (2) 前两式。于是 $K_A^\circ$ 行和至多 $2S$。在 (1) 最后一行用
$$
    (T^0\Delta P)_{xy}
      \le (T^0\Delta K_A^\circ)_{xy}+(T^0\Delta m)_x m_y
      \lesssim \delta^2 S(\sqrt S+S^2/V)+\delta^2 S L_* M^2 .
$$
第一项用 $T^0$ 的逐点界，第二项用其行和。合并即得末式。

所用宽度等价于 $\delta\sqrt{A_\beta(t)}\lesssim t$ 取小常数，其中 $A_\beta(t)=E_0[X_0^2-W_0^2]$，见[平均步数 (1)](../disorder/duration.md#确定一次矩)。与只按 $\delta M/t$ 选温差相比，这在 $A/M^2\to0$ 时有幂次增益。
