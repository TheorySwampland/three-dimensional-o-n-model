# 三荷转移的正交两端迫使三点成比例

**条件定理，研究推导待复核。** 沿用[三荷比与反向磁腿](third.md)的 $C,k_j$。把总荷四的两份图分成 $22$ 以及 $31,13$ 的对称和。若两者的和与差分别能由带正权的折叠字产生，且在两端正交，则在三维磁场维数 $\Delta>1/2$ 时，$2\leftrightarrow3$ 的归一化三点必须与 $1\leftrightarrow2$ 的三点相差一个**不依赖普通腿位置**的倍数。这里缺少从三荷比很慢的衰减推出上述带权正性的一步。下面的对角比较在格点本身即成立。

## 背景差只付两条转移腿

固定连通零场 XY 图、两点 $x,y$，置 $P=x-y$。写 $g>0$ 为任意普通二点单位，$Z_z=z_z/\sqrt g$，其中右边的 $z_z$ 表位置 $z$ 的单位圆自旋。定义
$$
 \begin{aligned}
    F_j(z,w)&=\frac{C(jP+z-w)}{g k_j},\qquad p(z,w)=F_0(z,w),\\
    h_j(z)&=\frac{C((j-1)x+z-jy)}{\sqrt{g k_{j-1}k_j}},\qquad
    l_j(z)=\frac{C(jx-z-(j-1)y)}{\sqrt{g k_{j-1}k_j}},\\
    A(z,w)&=\frac{C(3x-y-z-w)}{g\sqrt{k_1 k_3}},\qquad
    B(z,w)=\frac{C(x+z+w-3y)}{g\sqrt{k_1 k_3}} .
 \end{aligned}
$$
则
$$
 \begin{aligned}
  |F_j(z,w)-F_{j-1}(z,w)|&\le h_j(z) l_j(w)\qquad (j\ge1),\\
  A(z,w)&\le l_2(z) l_3(w)+l_2(w)l_3(z),\\
  B(z,w)&\le h_2(z) h_3(w)+h_2(w)h_3(z).
 \end{aligned}                                                       \tag{1}
$$
第一式在[四外腿定向式 (1)–(2)](../../switch/identity.md#四个外腿)中取两表 $jP+z-w$ 和 $(j-1)P$。差向恰为 $x+z-y-w$，另两种配对给 $F_{j-1}$ 和 $h_j l_j$ 的分子。第二式取 $3x-y-z-w$ 和 $2P$，差向为 $x+y-z-w$。第三式交换两端即可。

## 正交字的两个读数

取独立的第二份自旋，添撇表示。置
$$
 \begin{aligned}
  D_\pm(v)&=\frac{z_v^2(z'_v)^2}{k_2}
       \ \pm\ \frac{z_v^3z'_v+z_v(z'_v)^3}{\sqrt{2 k_1 k_3}},
       \qquad L(F)=\langle D_+(x)\overline{D_-(y)} F\rangle,\\
  U_v&=(Z_v+Z'_v)/\sqrt2,\qquad V_v=(Z_v-Z'_v)/(\mathrm i\sqrt2),
       \qquad Q_v=Z_v\bar Z'_v+\bar Z_v Z'_v .
 \end{aligned}
$$
令 $F^t(z,w)=F(w,z)$，以下核的乘积逐点取。在每份图分别配平后，$L(1)=0$，且
$$
 \begin{aligned}
  S(z,w)&:=L(U_z\bar U_w+V_z\bar V_w)=2F_2-F_1-F_3,\\
  D(z,w)&:=L(U_z\bar U_w-V_z\bar V_w)
                 =\sqrt2\,[h_2(z)l_3(w)-h_3(z)l_2(w)],\\
  T(z,w)&:=L(Q_z Q_w)
      =2F_2 F_2^t-F_1 F_3^t-F_3 F_1^t-AB .
 \end{aligned}                                                       \tag{2}
$$
例如最后一式的 $AB$ 来自两枚重叠都从同一份图移向另一份，将 $31$ 接到 $13$ 或反过来。它有负号。

若 $z,w$ 上全部 $h_j,l_j$（$1\le j\le3$）至多为 $M$，则有数值常数 $C$ 使
$$
      \left|T-p(S+S^t)\right|\le C M^4 .                             \tag{3}
$$
确实由 (1)，每个 $F_j$ 与 $p$ 之差至多 $3M^2$，而 $A,B$ 各至多 $2M^2$。在 (2) 展开时 $p^2$ 项恰消去。没有要求 $p$ 有统一上界。在相同两点，若 $S\ge |D|-\eta$ 及 $S^t\ge-\eta$，$\eta\ge0$，则
$$
   \boxed{\qquad
   \sqrt2\, |h_2(z)l_3(w)-h_3(z)l_2(w)|
          \le 2\eta+\frac{|T(z,w)|+C M^4}{p(z,w)} .
   \qquad}                                                          \tag{4}
$$

## 连续极限

现在取三维零场最近邻自由态 $\beta_\chi$，$x=0,y=Re_1,g=G(y)$，位置按 $R$ 缩放。取一列半径及一连通开集 $\Omega\subset\mathbb R^3\setminus\{0,e_1\}$。要求 $p,h_j,l_j,F_j,A,B$ 在分离点有极限，符号保留，$h_j,l_j$ 局部有界，$h_2,l_2$ 在紧集有严格正下界。并设在紧集的近对角上
$$
                 p(z,w)\ge c |z-w|^{-q},\qquad q>1 .
$$
若前三荷在该列上有固定倍率可比及普通、二荷的[合格半径](../../embedding/association/harmonic-bridge.md#结论)，则 $h_2,l_2$ 的两面界由该文 (1) 得到。$h_3,l_3$ 的上界可用[分离多荷读数](../../embedding/association/harmonic-array.md)，亦可只在一个点被单独隔开的区域用[镜后添腿 (5)](../../embedding/association/harmonic-chart.md#反射后多放一个标签)。$p$ 的条件在非零全格距收敛时由[严格磁维数](../../large-charge/magneticpower.md)满足。

关键的额外输入是以下两式对 $\Omega$ 内全部分离点成立，
$$
             S(z,w)\ge |D(z,w)|,\qquad T(z,w)=0.                    \tag{5}
$$
第一项只需折叠字 $U_z\bar U_w,V_z\bar V_w$ 在 $L$ 下分别非负。第二项的一种充分条件是有[带权正性](../kelvin/exclusion.md#带权的两端转移)，即对支撑互离的两枚重叠窗 $f,h$ 和所有实 $t$，极限读数满足 $L((1+t Q(f)Q(h))^2)\ge0$，各项有限，且 $T$ 在分离点连续。因 $L(1)=0$，线性项必为零，再缩窗即得。格点的 $D_\pm$ 本身只给出代数上的正交，并未证明 (5)。

在这些假设下，有常数 $\lambda\ge0$ 满足
$$
        \boxed{\qquad h_3(z)=\lambda h_2(z),\qquad
                           l_3(z)=\lambda l_2(z)
                         \qquad (z\in\Omega).\qquad}                \tag{6}
$$
事实上 (4) 除以 $h_2(z)l_2(w)$，给
$$
       \left|\frac{h_3(z)}{h_2(z)}-\frac{l_3(w)}{l_2(w)}\right|
                                      \le C |z-w|^q .
$$
先取两个近点 $z,z'$，选异于两点的共同 $w$，两距离都至多 $2|z-z'|$，则第一个比值关于 $z$ 的振荡是 $O(|z-z'|^q)$。在每个闭球内把线段等分成 $n$ 份相加，代价 $O(n^{1-q})\to0$，故该比值常数。连通性和原式给 (6)。不需要预先假设转移三点有导数。相同推导只要求 $1/p=o(|z-w|)$ 局部一致。

若 $\Omega$ 还含有近 $x$ 的一枚固定横向位置，按[反向磁腿 (3)](third.md#只有一枚反号标签留在内端)取相应二进几何，则 $\lambda>0$。确实
$$
    l_3(z)=J_2(z)\sqrt{\frac{k_2}{g k_3}}
       \gtrsim \frac{\gamma_{2,R}\sqrt{k_{2,R}}}{\sqrt{k_{3,R}}}
                  \sqrt{\frac{k_{2,R}}{g}}=1 .
$$
这里只用了固定半径比的普通、二荷比较。结论 (6) 未把三点的比例性变成矛盾，也未证明从 $\gamma_{2,R}$ 的次幂下界能构造 (5)。
