# 可测光面切口的交并与几何内区

**研究推导，待复核。** 三维自由 XY，$\beta_\chi$，任一方差单位磁场聚点。下面前半只用[外楔光面群](../action/horizon.md)及[共同谱的二阶矩](../action/moment.md)，后半加用[纯抛物线的几何认同](../aperture/quadratic.md)。用[磁外网](../pulserow/join.md#时空中的同一代数) $\mathcal N$。不使用 W。

## 可测剖面

沿用 $u=x+t,\ v=x-t$。在共同谱上写 $\lambda(dy)$ 为[光面正测度](../action/moment.md#无穷远不留权)，总量 $p=P_1$，真空线上取零。对任一 Borel 实函数 $h$ 满足 $|h(y)|\le C_h(1+y^2)$，置
$$
 P_h=\int h(y)\,\lambda(dy),\qquad U_h(s)=e^{-isP_h},\qquad
 \mathcal A_h=U_h(1)M(W_0)U_h(-1),\qquad W_0=\{u>0,v>0\}.
$$
则
$$
 \boxed{\begin{gathered}
   \mathcal A_{f\vee g}=\mathcal A_f\cap\mathcal A_g,\qquad
   \mathcal A_{f\wedge g}=\mathcal A_f\vee\mathcal A_g,\\
   J_0\mathcal A_h J_0=\mathcal A_{-h}',\qquad
   V_h(t):=\Delta_{\mathcal A_h}^{-it/(2\pi)}
                      =U_h(1-e^{-t})V_0(t).
 \end{gathered}}                                                    \tag{1}
$$
这里 $J_0$ 是平楔的模共轭。第一行还能对任意族取本质上确界及本质下确界，只要相应本质界仍有上述二次增长。

先核对无关零集及序。去掉 $p=0$，用总量为一的测度 $\nu=\lambda/p$。由横向平移搬动仿射楔，有限折线的 $P_h$ 协变，故 $\nu$ 在横向平移下协变，用紧支折线的积分确定测度即可。对每个 Lebesgue 零集 $Z$，$\langle\xi,\nu(Z+b)\xi\rangle$ 对 $b$ 连续且由 Fubini 几乎处处为零，故 $\nu(Z)=0$。这里说的是算子值测度，即每个**固定**零集在共同谱中几乎处处无质量。没有要求每个谱点的测度对 Lebesgue 测度绝对连续。反过来，若 $p>0$ 的空间非零，对任一正 Lebesgue 测度集 $E$，有 $\nu(E)\ne0$。否则全部平移也取零，在任一单位向量上作平移积分，按 Tonelli 应得 $|E|$，矛盾。

若 $h_n\to h$ 几乎处处，且有共同的二次增长上界，则对固定 $s$，$U_{h_n}(s)$ 及伴随强趋于 $U_h(s)$ 及伴随。确实用上述零集结论和谱点上有限的二阶矩即可。用非负连续函数几乎处处逼近任一非负 Borel 函数并保留增长上界，例如对除以 $1+y^2$ 以后的函数在递增紧段上用 Lusin 定理，例外集取可和，再作保持范围的连续延拓。故 $h\ge0$ 时 $\mathcal A_h\subset M(W_0)$ 仍成立。由群线性及保真空共轭，
$$
    g\ge h\ \text{几乎处处}\quad\Longrightarrow\quad
                   \mathcal A_g\subset\mathcal A_h.
$$
同一逼近从[连续光面群的作用](../action/moment.md#趋于抛物线的凸函数)和[反射](../action/horizon.md#取交与取并)给出 (1) 第二行。

## 从较大的两个改动退回

先看非负 $a,b$，它们的正集不交。若有支撑不交的非负紧支折线 $c\ge a,d\ge b$，则对 $X\in\mathcal A_a\cap\mathcal A_b$，
$$
       U_{c-a+d-b}(1)XU_{c-a+d-b}(-1)
         \in\mathcal A_{c+d-b}\cap\mathcal A_{c+d-a}
         \subset\mathcal A_c\cap\mathcal A_d=\mathcal A_{c+d}.
$$
最后一步只用[有限折线的交](../action/horizon.md#取交与取并)。撤回即得 $X\in\mathcal A_{a+b}$，反向由序。特别上述论证适用于 $a,b$ 的正集分别在两只不交紧集内，因为可以各用若干折线平台上盖。

一般情形在两正集内分别取递增紧集 $K_n,L_n$，使其并各自覆盖对应正集至零集为止。可先在递增有界区间内用 Lebesgue 内正则性，再取有限并。于是
$$
           \mathcal A_a\cap\mathcal A_b\subset
                 \mathcal A_{a\mathbf1_{K_n}+b\mathbf1_{L_n}} .
$$
将左侧固定元素用右侧剖面的逆酉共轭回 $M(W_0)$，强取极限即得 $\mathcal A_a\cap\mathcal A_b=\mathcal A_{a+b}$。对 $a=f-(f\wedge g),\ b=g-(f\wedge g)$ 用此式，再按 $f\wedge g$ 共轭，得 (1) 的交公式。并公式用 $J_0$。

可数族先取有限最大值，再递增取极限。上方用给定的本质上界，下方用第一项，故按同样的逆共轭法得到可数交的公式。一般族可选取有相同本质上确界的可数子族。具体地，取等价于 Lebesgue 测度的有限概率，逐个有理高度取超水平集的有限并测度上确界，选可数个有限并达到极限。它们的并模零集包含该高度上每一张原始超水平集，再对全部有理高度合并即可。其余成员不再改变代数的交，由序即知。并的情形用反射。

## 开几何内区

现在令 $h$ 为任意逐点满足 $|h(y)|\le C_h(1+y^2)$ 的实函数。这一节不必假定 $h$ 可测。写
$$
 \begin{aligned}
 h^*(y)&=\lim_{r\downarrow0}\sup_{|z-y|<r} h(z),&
 h_*(y)&=\lim_{r\downarrow0}\inf_{|z-y|<r} h(z),\\
 W_h&=\operatorname{int}\{u>0,\quad
                   v+(y-z)^2/u\ge h(z)\text{ 对所有 }z\},\\
 W'_h&=\operatorname{int}\{u<0,\quad
                   v-(y-z)^2/|u|\le h(z)\text{ 对所有 }z\}.
 \end{aligned}
$$
两个正则化按逐点取值，都是 Borel 函数，增长界不变。取内区的约定与[光面几何](../pulserow/frame.md#两种切口都在这一区间内)一致。则
$$
        \boxed{\qquad \mathcal N(W_h)=\mathcal A_{h^*},\qquad
                 \mathcal N(W'_h)=\mathcal A_{h_*}' .\qquad}          \tag{2}
$$
若 $p>0$ 的空间非零，两个开区代数彼此对偶当且仅当 $h$ 在 Lebesgue 几乎处处连续。这里的连续性涉及最初给出的逐点代表。

先看上半连续函数 $g=h^*$，有 $W_h=W_g$，因为约束左侧对 $z$ 连续。可取可数多条开口向上的抛物线 $q_j$ 使 $g=\inf_j q_j$。事实上在 $y_0$ 处用
$$
                  q(y)=g(y_0)+\epsilon+A(y-y_0)^2 .
$$
由上半连续性和二次上界，$A$ 足够大时 $q\ge g$ 于全轴。开集 $\{(y,t):t>q(y)\}$ 因而给出 $\{(y,t):t>g(y)\}$ 的开覆盖，取可数子覆盖即可。由[纯抛物线的结论](../aperture/quadratic.md)，加上横向及 $v$ 平移，$\mathcal N(W_{q_j})=\mathcal A_{q_j}$。故
$$
                     \mathcal A_g=\bigvee_j\mathcal A_{q_j}
                                \subset\mathcal N(W_g)
$$
由 (1) 的可数版成立。此处只用任意半径的纯抛物线，未使用一般连续剖面的认同。

对任意下半连续 $r$，上一段可用于 $-r$。由平楔模共轭的几何反射 $(u,v,y)\mapsto(-u,-v,y)$ 针对楔交及其生成的开集代数也成立，故
$$
                 \mathcal N(W'_r)\supset J_0\mathcal A_{-r}J_0
                                                  =\mathcal A_r'.
$$
又 $W_r,W'_r$ 严格类空分离。事实上由两侧在每个 $z$ 处的严格不等式相减，再对两份平方距离和取最小值即得。故 $\mathcal N(W_r)\subset\mathcal A_r$。

反向取任一闭双锥 $K\Subset W_g$，选紧邻域 $K_1\Subset W_g$ 且 $K\subset\operatorname{int}K_1$。令
$$
                 r(z)=\min_{(u,v,y)\in K_1}\big(v+(y-z)^2/u\big).
$$
这是连续函数，$r\ge g$，有二次增长界。$K_1$ 的每一点都满足定义 $W_r$ 时取内区之前的所有约束，所以 $K\subset W_r$。上一段给
$$
                  \widehat M(K)\subset\mathcal N(W_r)
                                      \subset\mathcal A_r\subset\mathcal A_g .
$$
取全部 $K$ 即有 $\mathcal N(W_g)\subset\mathcal A_g$，得到 (2) 首式。以 $-h$ 取代 $h$ 并作平楔反射得次式。

若两正规化几乎处处相等，则由 (2) 对偶成立。反向若对偶成立，$\mathcal A_{h^*}=\mathcal A_{h_*}$，两个模群相同。由 (1) 及群线性，$U_{h^*-h_*}(s)=1$ 对零附近所有 $s$ 成立，故 $P_{h^*-h_*}=0$。在 $p>0$ 的空间非零时，正测度集的非零性给 $h^*=h_*$ 几乎处处。这一等式在一点成立恰是原函数在该点连续，证毕。

例如，$h$ 仅在单点取一、其余恒零，两个开区仍给互为对偶的平楔代数。若在全部有理点取一、其余恒零，按 (2) 正侧给高度一的楔，反侧给高度零的反楔。虽然两份函数作为 Lebesgue 等价类都为零，它们的开几何内区所给的代数可能不同。这里没有把任意不连续函数的原格采样极限认成 (2)。
