# 荷二三点的逐腿反射与两盒乘积的无对数矩界

在 $\mathbb Z^3$ 最近邻零场铁磁 XY 模型中固定 $\beta>0$，取自由边界热力学极限。记 $z_x=e^{\mathrm i\theta_x}$，$C(P)=\langle z^P\rangle$，其中 $P$ 为有限支撑整数荷，点名也代表一单位荷。写

$$
\begin{aligned}
 G_{xy}&=C(x-y)=G(x-y),\qquad K_{xy}=C(2x-2y)=K(x-y),\\
 H_{uv}(x)&=C(2x-u-v),\qquad g(n)=G(ne_1),\qquad k(n)=K(ne_1),\\
 Q_R&=[-R,R]^3\cap\mathbb Z^3,\qquad Y_R=\sum_{x\in Q_R}K(x).
\end{aligned}
$$

所有未标明的距离均为最大范数。证明下列逐点估计，常数为绝对常数。

* 记 $l\ge1$ 为整数。若 $|u-x|_\infty,|v-x|_\infty\ge l$，则
$$
 \boxed{\quad H_{uv}(x)\le C_*\sqrt{k(\lfloor l/8\rfloor)G_{xu}G_{xv}} .\quad} \tag{1}
$$
* 设 $U=x-y,\ A=i-j$，且 $x,y,i,j$ 两两相距至少 $l$。则
$$
 \boxed{\quad C(2U+A)\le C_*' k(\lfloor l/8\rfloor)
 \big(G_{ij}+\sqrt{G_{xj}G_{yi}}\big) .\quad}                         \tag{2}
$$
* 在[荷二增长判据](chargecriterion.md)所用的两个分离小盒中（具体分离条件见末节），记 $r=|x-x'|_\infty,\ s=|y-y'|_\infty$，$x,x'$ 属于第一盒，$y,y'$ 属于第二盒。则
$$
 \boxed{\quad C(2x-2x'+2y-2y')\le C k(\lfloor r/8\rfloor)k(\lfloor s/8\rfloor) .\quad}  \tag{3}
$$

式 (1) 相比[径向三点估计 (2)](radialcharge.md)保留了两个不同距离的普通二点函数。式 (3) 将[荷二增长判据 (9)](chargecriterion.md)的两个球平均换成轴向点值，即使 $Y_R$ 增长任意慢，归一化两盒乘积的二阶矩仍一致有界。以上均不需要临界性、倍增条件或指数存在性。

## 反射和链

平移使 $x=0$，写 $G_p=G(p)$。由[自由态的反射比较](../infrared/scale.md)及其[荷二版本](../switch/visit/macro.md)，可沿坐标减少位移的绝对值，也可把位移中两个非负坐标 $(a+b,0)$ 换成 $(a,b)$，这些操作只会增加二点函数。后者用镜面 $t_1-t_2=a$，原点与 $(a,b)$ 在同一闭半空间。因此 $g,k$ 递减，且
$$
 g(|p|_1)\le G_p\le g(|p|_\infty),\qquad
 k(|p|_1)\le K(p)\le k(|p|_\infty).
$$
坐标半整数面有正 Fourier 核。对穿过顶点的坐标面或整数对角面，给定面上自旋后两侧条件独立。故这些面都有反射正性。先取关于所用面的对称有限自由区域，再穷竭。各有限 Fourier 矩有与穷竭无关的自由极限。下文每次只对固定有限个点使用反射。

对 $p,q$ 在同侧、原点在另一侧的镜面，令 $\vartheta$ 为反射。对 $z_0^2$ 和 $z_p z_q$ 使用反射 Cauchy–Schwarz 及[复 Wick 四点上界](../sector/matching.md)，得
$$
 H_{pq}(0)^2
 \le K(\vartheta 0)\big(G(p-\vartheta p)G(q-\vartheta q)
                         +G(p-\vartheta q)^2\big)
 \le 2K(\vartheta 0)G(p-\vartheta p)G(q-\vartheta q).                 \tag{4}
$$
末步是单自旋的反射 Cauchy–Schwarz。另一方面，[背景矩阵不等式 (2)](../switch/background.md)给出 $G_pG_q-H_{pq}(0)$ 半正定。由于 $\beta>0$，有限距离的 $G_p$ 由一条正边路径给出严格正下界。因此可取 Hilbert 空间向量 $v_p$，使
$$
 \frac{H_{pq}(0)}{G_pG_q}
 =1-\langle v_p,v_q\rangle
 =\tfrac12\big(\|v_p-v_q\|^2+1-\|v_p\|^2+1-\|v_q\|^2\big).
$$
由 $H_{pp}(0)\ge0$ 有 $\|v_p\|\le1$。沿任意长为 $n\ge1$ 的链 $p_0=u,\ldots,p_n=v$，对向量差使用 Cauchy–Schwarz，得到
$$
 H_{uv}(0)\le n\sum_{j=1}^n
 \frac{G_uG_v}{G_{p_{j-1}}G_{p_j}} H_{p_{j-1}p_j}(0).                 \tag{5}
$$

## 转向链的几何

置 $h=\lfloor l/8\rfloor$。若 $h=0$，由上面半正定矩阵的逐项非负性（[避点表示](../switch/background.md)）有 $H_{uv}(0)\le G_uG_v$，足够。以下 $h\ge1$。构造长至多十的链，内部点的一范数均至多 $3h$，且每一段 $p,q$ 都能选取 (4) 的镜面满足

$$
 |\vartheta 0|_\infty\ge h,\qquad
 G(p-\vartheta p)\le G_p,\qquad G(q-\vartheta q)\le G_q.             \tag{6}
$$

**从端点走向主轴。** 通过带符号的坐标置换，把端点写成 $p=(D,b,d)$，$D\ge b\ge d\ge0$，$D\ge8h$。目标是 $2h e_1$。

若 $b<h$，直接连接到目标，用 $t_1=h/2$。两点均在远离原点的一侧。两个自点镜像的位移分别为轴向 $2D-h$ 和 $3h$，前者至少为 $D+b+d$，后者至少为 $2h$。故 (6) 成立。

若 $b\ge h$，先接到 $q=(2h,h,0)$，用 $t_1+t_2=h$。两点均在远离原点的一侧，$\vartheta 0=(h,h,0)$。点 $q$ 的镜像位移是 $(2h,2h,0)$，可逐坐标缩至 $q$。再从 $q$ 走到 $2h e_1$，用 $t_1=h/2$，两个镜像位移均为轴向 $3h$。

还需核对 $p$ 的镜像位移 $(a,a,0)$，其中 $a=D+b-h$。若 $d\le D-h$，则 $a\ge D,\ a\ge b+d$，故可先减少两个坐标再拆分第二坐标得到 $p$。若 $d>D-h$，可令 $c=d-(D-h)$。此时 $0<c\le h$ 且 $b\ge d>D-h\ge7h$，故 $a\ge D+c$。先把 $(a,a,0)$ 变成 $(D,a,c)$，再把第二、三坐标 $(a,c)$ 变成 $(b,d)$。后一步用对角面 $t_2-t_3=b-c$，它把 $(a,c)$ 映至 $(b,d)$，且原点与 $(b,d)$ 同侧。两步均只增加二点函数。这就得到 (6)。

**两个带符号坐标轴之间的转向。** 若两轴相同，可直接合并两个轴点。若单位向量 $a,b$ 正交，用三段
$$
 2h a,\qquad 2h a+h b,\qquad h a+2h b,\qquad 2h b .
$$
三面依次为 $a\cdot t=h/2,\ (a+b)\cdot t=h,\ b\cdot t=h/2$。第一及第三段的两点各自镜像位移均为轴向 $3h$，中段均为 $2h(a+b)$，故三段都满足 (6)。若两轴反向，经一根正交的轴作两次转向。

两端接主轴各至多两段，主轴间至多六段，故总长至多十。每个内部点的 $G$ 至少为 $g(3h)\ge\max(G_u,G_v)$。把 (4)、(6) 代回 (5)，每个求和项至多
$$
 \sqrt{2k(h)}\,\frac{G_uG_v}{\sqrt{G_{p_{j-1}}G_{p_j}}}
 \le \sqrt{2k(h)G_uG_v}.
$$
这证明 (1)，例如可取 $C_*=100\sqrt2$。

## 两个方向的六点交换

对任意四点，包括重合位置，先在有限自由图中有
$$
 \left|G_{xy}C(2U+A)-K_{xy}C(U+A)\right|
 \le H_{yj}(x)H_{xi}(y).                                             \tag{7}
$$
把两份物理源取为 $2U+A,U$。在[开迹交换 (3)](dipole.md)中，差方向的外腿为 $x+i-y-j$。从 $x$ 出发，若至 $y$，反向后两份源为 $U+A,2U$。若至 $j$，反向后是 $x+i-2y,2x-y-j$。保持和方向不变，按给定端头反向开迹可逆，舍去输出的连接限制即得一个方向。反取两份源为 $2U,U+A$，差方向为 $x+j-y-i$，从 $x$ 出发至 $y$ 或 $i$ 给出另一个方向。重合位置保留有标签的外腿，零长开迹也允许。固定位置取自由极限。

现在四点两两距离至少 $l$，仍置 $h=\lfloor l/8\rfloor$。由 (1) 得
$$
 H_{yj}(x)H_{xi}(y)\le C_*^2 k(h)G_{xy}\sqrt{G_{xj}G_{yi}}.
$$
因 $C(U+A)\le G_{xy}G_{ij}+G_{xj}G_{yi}$，得到
$$
 C(2U+A)\le K_{xy}G_{ij}+\frac{K_{xy}}{G_{xy}}G_{xj}G_{yi}
              +C_*^2 k(h)\sqrt{G_{xj}G_{yi}}.                         \tag{8}
$$
当 $G_{xy}\ge\sqrt{G_{xj}G_{yi}}$ 时，由 $K_{xy}\le k(h)$ 已得 (2)。下面只用这个特例和正向交换消去相反情形中的小分母。

## 利用两个横向辅助点控制荷比

对 $|x-y|_\infty\ge l$，证明
$$
 \boxed{\qquad \frac{K_{xy}}{G_{xy}}\le C\frac{k(h)}{g(l)}.\qquad}  \tag{9}
$$
若 $G_{xy}\ge g(l)/2$ 这已成立。否则，平移和变换坐标使 $x=0$，$y=(D,b,d)$，$D\ge l$，$b\ge0$。在本节专取
$$
 j=x-l e_2,\qquad i=y+l e_2,\qquad A=i-j .
$$
这四点两两相距至少 $l$，$G_{xj}=G_{yi}=g(l)$，且 $G_{xi},G_{yj}\le G_{xy}$。对偶极 $x-j$ 和 $i-y$ 使用 Ginibre 余弦不等式，并对反取第二个偶极的项使用复 Wick 上界，得到
$$
 C(U+A)\ge 2g(l)^2-C(x+y-i-j)
          \ge g(l)^2-G_{xi}G_{yj}\ge \tfrac34 g(l)^2.                 \tag{10}
$$

另一方面，$C(2U+A)$ 是 $z_x^2\bar z_j$ 与 $z_y^2\bar z_i$ 的共轭关联。分别在 $t_1=l/2$ 和 $t_1=D-l/2$ 取反射范数。两函数位于两面的外侧，故关联至多是这两个范数之积。事实上，先用 $t_1=l/2$ 的反射 Cauchy–Schwarz，再用右侧函数的反射范数随镜面远离支撑不增。

具体地，若 $F$ 支撑在 $t_1\le0$，$\vartheta_n$ 表示关于 $t_1=n/2$ 的反射，则 $b_n=\langle F\,\overline{\vartheta_n F}\rangle\ge0$，$b_n\le\|F\|_\infty^2$。对 $n\ge1$，在 $\vartheta_{n-1}$ 的内积中比较 $F$ 和向负轴平移一步的 $F$，得到 $b_n^2\le b_{n-1}b_{n+1}$，故 $b_n$ 不增。将右侧颠倒坐标也适用。这一证明对两面是否为整数面没有要求。

左边范数平方正是 $C(2(x-\vartheta_l x)+\vartheta_l j-j)$。其四点组成边长 $l$ 的正方形，$G(x-\vartheta_l x)=G(j-\vartheta_l j)=G_{xj}=g(l)$。因此前面已证的 (8) 特例给出范数平方至多 $C k(h)g(l)$。右边相同。代入 (7) 的另一个方向并用 (1)，得到
$$
 K_{xy}\,\tfrac34 g(l)^2
 \le G_{xy}C(2U+A)+H_{yj}(x)H_{xi}(y)
 \le C G_{xy} k(h)g(l).
$$
这证明 (9)。回到一般的四个分离点，由 $\sqrt{G_{xj}G_{yi}}\le g(l)$，在 (8) 中使用 (9) 即得 (2)。

## 两盒各自只付轴向点值

设 $D_1,D_2$ 是第一坐标零面两侧的格点立方盒，第一坐标反射记为 $\vartheta$。要求各盒与自身镜像的 $\ell^\infty$ 距离至少为该盒 $\ell^\infty$ 直径的三倍。[荷二增长判据](chargecriterion.md)及[慢增长四阶亏损](chargegrowth.md)所选两盒都满足这个条件。

先在一个盒内取 $x,x'$，令 $r=|x-x'|_\infty$，$B=x-x'-\vartheta x+\vartheta x'$。证明
$$
 C(2B)\le C k(\lfloor r/8\rfloor)^2 .                                 \tag{11}
$$
$r=0$ 时左边为一。若 $r\ge1$，四点互距至少 $r$，且所有普通二点均至多 $G_{xx'}$，因为跨面距离至少为 $3r\ge |x-x'|_1$。在反射内积中与常数一比较得 $C(B)\ge G_{xx'}^2$。

对 $C(2B)C(B)$ 作开迹交换，差方向有荷 $B$。从 $x$ 出发，负端只能是 $x'$ 或 $\vartheta x$。记 $U$ 为从 $x$ 到该负端的偶极，$A=B-U$。每种输出的关联乘积为 $C(2U+A)C(U+2A)$。由 (2)，两个因子各至多 $C k(\lfloor r/8\rfloor)G_{xx'}$。两项求和除以 $C(B)$，即得 (11)。

对两盒中的 $z_x^2\bar z_{x'}^2$ 和 $z_y^2\bar z_{y'}^2$ 用零面反射 Cauchy–Schwarz，两个范数平方都按 (11) 估计，即得 (3)。

若两盒的直径至多 $R$，体积各至少 $c|Q_R|$，则
$$
 b^2=\frac{Y_R}{|Q_R|},\qquad
 W_i=\frac1{b|D_i|}\sum_{x\in D_i}z_x^2
 \quad\Longrightarrow\quad
 \langle |W_1W_2|^2\rangle\le C_c .                                   \tag{12}
$$
事实上将每个位移的三个坐标各除以 $24$ 再向零取整，得到 $w\in Q_R$，且 $|w|_1\le\lfloor |x-x'|_\infty/8\rfloor$。每个 $w$ 至多有 $47^3$ 个原像，故
$$
 \sum_{x'\in D_i} k(\lfloor |x-x'|_\infty/8\rfloor)\le 47^3 Y_R.
$$
在 (3) 中逐盒求和即得 (12)。所以[慢增长估计 (4)](chargegrowth.md)中由乘积二范数产生的 $\log(2R)$ 因子可以去掉。这里的常数与 $Y_R$ 的增长速度无关。估计在每个固定 $R$ 的全空间自由态中成立，再令 $R$ 趋于无穷。

本页没有证明 $Y_R$ 有正增长指数。临界性在后续应用中用于磁场的尺度估计和非高斯重构。仅靠 (1)–(12) 不能排除有序相，也不能推出固定端扭转刚度的上界。
