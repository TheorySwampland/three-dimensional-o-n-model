# 中间层给出的半空间导数

**研究推导，待复核。** 用[两张切面的记号](plane.md)。令 $a=e_1$ 于 $D$ 型，$a=e_2$ 于 $F$ 型。$\theta$ 表法向 $\nu$ 过零的反射，$\Pi$ 为其中间整格层。令 $b=\beta_\chi$，在 $\Pi$ 上记整层自旋为 $Y$。对 $j\in\mathbb Z$，
$$
  \phi_j=s^1_{R\nu+jw},\qquad f_j=E[\phi_j\mid Y],\qquad
  k_{x,j}=\operatorname{Cov}(s_{x+a},\phi_j\mid Y),\qquad x\in\Pi .
$$
这里的条件化一律在关于 $\theta$ 对称的有限自由盒内作。下文 (2) 及以后的标量式中，含 $f_j$ 的期望及范数均指在固定 $R$、固定有限片下先送自由耗尽所得的极限。若差在期望内，先合并成差。由下述 (3) 和两点反射式，这些极限只涉及无条件局部磁矩。特别地，不须在全格斜面上假设整层 Markov 性。

## 层上的两种线性变化

在有限盒内，把给定层 $Y_x$ 取为任意实二维向量，未来半图只保留原先跨向该层的点积。对远离盒边缘的 $x$，
$$
 \nabla_{Y_x} f_j =
  \begin{cases}
     b(k_{x,j}+k_{x-w,j})& D,\\
     b k_{x,j}& F.
  \end{cases}                                                       \tag{1}
$$
这是普通有限维实导数，包括径向部分。定义
$$
    d_x f_j =
    \begin{cases}
       Y_x\cdot(k_{x,j}-k_{x-w,j}) & D,\\
       Y_x\cdot k_{x+w,j}-Y_{x+w}\cdot k_{x,j} & F.
    \end{cases}
$$
两者都是在正向切面耦合的指数内加 $t C_x$ 后，未来条件均值在零点的导数。$D$ 型一端对着未来的两枚最近邻，故用和与差两种读数。$F$ 型在整片内部为
$b^{-1}(Y_{x-w}-Y_{x+w})\cdot\nabla_{Y_x}$ 的求和，有限片须保留边缘项。

取 $E_m\subset\Pi$ 为沿 $w,e_3$ 的递增矩形，穷尽整层。写 $d_m=\sum_{x\in E_m}d_x$。有
$$
 \boxed{\begin{aligned}
 B_R&=\lim_{m\to\infty}
        E[f_0 d_m f_1-f_1 d_m f_0],\\
 H_R&=E[f_0(f_0-f_2)-f_1(f_{-1}-f_1)]
           =\|(f_{-1}-f_1)\|_2^2,\\
                 \lim_{R\to\infty}\frac{B_R}{H_R}
                                &=\tfrac12 L_X .
 \end{aligned}}                                                      \tag{2}
$$
$H_R$ 是直接平移整层得到的严格正量，$B_R$ 用一条切向格步的局部耦合导数。若 $L_X=0$，比值为 $O(R^{-\eta})$。这些陈述的全格版用 W，[切面的公式 (1)](plane.md)给出的 $\eta$ 可共用。

## 条件化及尺度

在有限盒，给定 $Y$，过去和未来独立且镜像同律。因为
$d_x f_j=E[\phi_j C_x\mid Y]-f_j E[C_x\mid Y]$，严格有
$$
      E[f_0 d_x f_1-f_1 d_x f_0]
                  =E[(\theta\phi_0)\phi_1(C_x-\theta C_x)] .       \tag{3}
$$
两项中对 $E[C_x\mid Y]$ 的乘积抵消。右端先送自由耗尽，在 $\Pi$ 求和。$D$ 型 $\tfrac12(C_x-\theta C_x)=J(x)$，$F$ 型求和后为四面平均的整和。由[居中与绝对收敛](plane.md#先居中再求和)得
$$
         B_R=2g_1 P_\tau(R),\qquad
         g_j=E[(\theta\phi_0)\phi_j]
             =\tfrac12G(-R\nu,R\nu+jw).
$$
另一边由同层平移，$E[f_i f_j]=g_{j-i}$，故 $H_R=2(g_0-g_2)$。对固定 $R$ 的严格性可用有限支撑检验。若 $H_R=0$，则由同一两点反射式，每个固定 $j$ 都有 $\lim\|f_j-f_{j+2}\|_2=0$。有限次三角不等式给 $g_{2j}=g_0$ 对所有 $j$ 成立。普通二点趋零而 $g_0>0$，矛盾。

由[分离磁点的二次差分](../ward/flux/chart.md)和 $g_2=g_{-2}$，
$$
  R^2\frac{g_0-g_2}{g_1}\ \longrightarrow\
   -2\left.\frac{d^2}{ds^2}
          \left(\frac{|2\nu+sw|}{|2\nu|}\right)^{-2\Delta}
         \right|_{s=0}
       =\Delta .
$$
这里 $|w|=|\nu|$。与[整面极限](plane.md)相除即为 (2)。

还可在 $D$ 型使矩形关于 $x\mapsto w+g x$ 对称，在 $F$ 型使其关于 $x\mapsto g x$ 对称，$g$ 为沿 $w$ 反射的线性部分。对称自由盒可取中心 $w/2$，对 $\theta$ 和仿射反射 $x\mapsto w+g x$ 都不变。两型的 $C_x$ 在后者下都换成指定矩形内的负读数，$f_0,f_1$ 互换。故此时 $B_R=-2\lim_m E[f_1 d_m f_0]$，相应的 $H_R=-2E[f_1(f_{-1}-f_1)]$。没有在 $m\to\infty$ 时要求 $d_m f_j$ 自身二阶收敛。
