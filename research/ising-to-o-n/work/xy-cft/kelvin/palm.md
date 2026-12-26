# 过标记的双臂与任意两远端

**研究推导，待复核。** 在任意有限零场铁磁 XY 图上，记 $C(P)$ 为归一化角荷积分，$G_{ab}=C(a-b)$。沿用[两份流的开迹](../../ising-i/trace.md)，$\alpha$ 取物理箭头的和方向，$\eta$ 只反向第二份。在 $\alpha$ 方向作均匀入出配对。每份物理流除以一次无源配分，故两份物理源为 $P,Q$ 时总质量为 $C(P)C(Q)$。用 $M_{xy}$ 记源 $x-y,0$ 的测度。这里把[两份同荷重配](../../large-charge/pairedmoment.md)改到两个任意远端，并保留一枚处在开迹中的标记。

## 两枚起点都可以移动

若源为 $a-x,b-y$，则两条 $\alpha$ 开迹中至少一条碰到集合 $W$ 的质量至多为
$$
 \boxed{\quad 2G_{by}M_{ax}(\mathrm{hit}\ W)
                   +2G_{ax}M_{by}(\mathrm{hit}\ W).\quad}           \tag{1}
$$
外腿可重合，按标号取。只须证明四端均在 $W$ 之外。两条开迹均避开 $W$ 时，按[真空删环](../../ising-i/trace.md#真空删环)披露全部碰 $W$ 的 $\alpha$ 闭圈。用同一披露测度的记号，
$$
     e=F_0,\qquad f=p_a p_x F_{a-x},
                      \qquad h=p_b p_y F_{y-b}.
$$
避开质量正是 $(f,h)$，因为两份余荷依次为 $q+a-x,-q+b-y$。有
$$
 \|e\|=1,\quad \|f\|\le G_{ax},\quad
 G_{ax}-(e,f)=M_{ax}(\mathrm{hit}\ W),
$$
$h$ 有同样结论。因此
$\|f-G_{ax}e\|^2\le 2G_{ax} M_{ax}(\mathrm{hit}\ W)$。展开 $(f,h)$，对两个余项用 Cauchy 及算术几何平均即得 (1)。这里不要求已知两条开迹的外腿连接类型。特别 $W=\{u\}$ 时 $M_{ax}(\mathrm{hit}\ W)=G_{au}G_{xu}$。

## 从单条开迹切到双臂

在每个点，将各次配对和一个空位配以参数全一的独立单纯形份额。写 $L_u$ 为 $u$ 处开迹取得的份额之和，单条或两条开迹均采用此记号。用 $\mu_u$ 记源 $u-x,u-y$ 的测度。若 $u$ 不同于 $x,y$，$F$ 为只依赖 $u$ 以外各点开迹总份额的有界函数，则
$$
       \boxed{\quad M_{xy}(L_u F)=\tfrac12\mu_u(F).\quad}            \tag{2}
$$
首先在 $u$ 加一对正负标签，作为一个带号自环，要求其在唯一开迹上。按[标号插入](../../sector/residue/fold-moment.md#标号插入)这就是乘 $L_u$。沿从 $x$ 到标记的前段反转 $\alpha$，保留 $\eta$，外腿为两正 $u$ 及两负 $x,y$。还原物理源为 $u-y,u-x$，再交换两份即可。两条臂均从 $u$ 出发，指定其中一枚正腿到 $x$ 的质量是全部的一半。逆向从这枚腿恢复指定段，配对数和边权不变。注意 (2) 使用标记位置，访问指示的系数会不同。

## 两处份额

以下取 $u,x,y,z,w$ 互异，置 $D=z-w$，
$$
 \begin{gathered}
    T_{i,\pm}=C(u-i\pm D),\quad
    H_i=C(u+i-z-w),\quad i=x,y,\\
    g=G_{zw},\qquad
    B_{zw}=\mu_u(L_z L_w).
 \end{gathered}
$$
则有
$$
 \boxed{\quad 4 B_{zw}\ \ge
     |T_{x,+}T_{y,+}-T_{x,-}T_{y,-}|-H_x H_y .\quad}                  \tag{3}
$$
另设 $A,h>0$ 且
$$
 G_{ij}\le A\quad(i=x,y,\ j=u,z,w),\qquad G_{uz},G_{uw}\le h .
$$
那么绝对常数 $C$ 给出
$$
                B_{zw}\le C A^2 h (g+h).                            \tag{4}
$$

为证 (3)，取物理源 $u-x+D,u-y+D$，则 $\eta=y-x$。按 $\alpha$ 的 $z\to w$ 开迹数分组。在两条时同时反向，得到负号实验对应的同一质量 $U$。在一条时只反向这条，把 $z,w$ 的两对异号外腿接成标记，得到同一臂上先 $w$ 后 $z$ 的份额，系数为四，来自每处两枚标签的指定。在零条时，从 $z$ 分别到 $x,y$ 的两条同时反向，物理源为 $u+y-z-w,u+x-z-w$。负号实验同理，分别落在这个实验的两个不交连接类型。剩下的类型在 $z,w$ 分别有一条来自 $u$ 和一条来自 $x$ 或 $y$，正是标记分处两臂的四倍。故若两种同臂次序的质量为 $B_+,B_-$，分臂质量为 $B_*$，则
$$
 \begin{aligned}
  T_{x,\pm}T_{y,\pm}&=U+V_\pm+4B_\pm,\\
  H_xH_y&=V_++V_-+4B_*,\qquad B_{zw}=B_++B_-+B_* .
 \end{aligned}
$$
这里 $V_\pm$ 是上述零条的质量。立得 (3)。

## 直连质量的下界

披露 $\mu_u$ 的两条 $\alpha$ 臂及其 $\eta$ 方向。用通常的配对阶乘积分，在余图取两个相反荷 $q,-q$，写 $e=Z_p(q), X=Z_p(q+D),Y=Z_p(q-D)$，$p_*=p_zp_w$。该披露正测度记作 $\nu$。如[直连项的计算](../../large-charge/pairedmoment.md#直连项下界)，逐对外腿还原物理源给
$$
 \int e^2\,d\nu=G_{ux}G_{uy}=M,\qquad
 U=\int p_*^2 XY\,d\nu,\qquad
 \int X^2\,d\nu=T_{x,+}T_{y,-},\quad
 \int Y^2\,d\nu=T_{x,-}T_{y,+}.
$$
特别地，尽管两臂的远端不同，两个平方仍共用一份披露。$M=0$ 时 (4) 平凡，以下取 $M>0$。

$\int p_* e X\,d\nu$ 是源 $u-x+D,u-y$ 中 $z$ 直接连 $w$ 的质量。若未直连，则有 $z$ 到 $x$ 或 $y$，另由 $u$ 到剩下的远端及 $w$。反向其中的 $u\to w$，将 $u$ 接成一枚标记，得到物理源 $z-x,w-y$，且某条开迹经过 $u$。指定原来 $u$ 的两个标签至多给因子二。由 (1) 这部分质量至多为
$$
        4(G_{wy}G_{zu}G_{xu}+G_{zx}G_{wu}G_{yu})
                    \le 8 A^2 h .
$$
交换 $z,w$ 同样处理 $Y$。又由 Ginibre 和复 Wick，
$$
        T_{i,+}+T_{i,-}\ge2G_{ui}g,\qquad
        |T_{i,\pm}-G_{ui}g|\le A h .
$$
于是
$$
 \begin{aligned}
   \int p_* e(X+Y)/2\,d\nu&\ge Mg-8 A^2 h,\\
   U &\ge 2(Mg-8 A^2h)_+^2/M
            -\tfrac12\big(T_{x,+}T_{y,-}+T_{x,-}T_{y,+}\big)\\
     &\ge Mg^2-C A^2 h(g+h).
 \end{aligned}
$$
次行用 Cauchy 保留 $p_*(X+Y)/2$ 的平方，负项中放掉 $p_*^2$。最后用 $H_i\le2Ah$ 代回 (3) 证明中的分解，得到 (4)。
