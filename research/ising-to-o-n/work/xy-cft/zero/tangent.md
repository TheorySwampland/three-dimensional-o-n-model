# 由原图一次热响应估计删图后的全部有限零点

**研究推导，待复核。** 沿用[删边估计](cost.md)的有限图序列，允许图、窗和削弱量随序列变化。写 $X_f=\sum_i f_i X_i$。定义
$$
 \begin{aligned}
 R_{ij}&=\Delta_{ij}/2\quad(i\ne j),\qquad R_{ii}=0,\\
 E&=\sum_{ij}R_{ij}s_i\cdot s_j-
       \left\langle\sum_{ij}R_{ij}s_i\cdot s_j\right\rangle_J,\qquad
 G_{ij}=\langle s_i\cdot s_j\rangle_J .
 \end{aligned}
$$
只假设
$$
                \operatorname{tr}(R G R G)=O(1).                       \tag{1}
$$
例如 $R$ 的最大行和为 $O(\|G\|_{\rm HS}^{-1})$ 即可，右侧的 $G$ 只须限制到发生削弱的位置。允许 $G_{ij}$ 在削弱的边上有固定正下界。列上 $\sum_{i<j}\Delta_{ij}$ 可以发散。

## 结论

取有限组非负窗，假定原图的这些读数联合收敛到中心高斯向量。以下用 $g$ 表示这些窗的任意实线性组合，$f$ 表示其任意非负线性组合。可只取一个窗。抽取共同子列使下式各矩阵元及弱图各读数的弱极限存在，写
$$
 C(f,g)=\lim\langle X_f X_g\rangle_J,\qquad
 D(f,g)=\lim\langle E X_f X_g\rangle_J,\qquad
 V'(f)=\lim\langle X_f^2\rangle_{J'} .
$$
$D$ 是沿 $J-s\Delta$ 在 $s=0$ 的协方差导数取负、再取极限。记弱图 $X_f$ 的极限矩母函数为
$$
       \exp(\sigma'^2(f)t^2/2)
                   \prod_{k\ge1}(1+y_k t^2),\qquad
       y_k\ge0,\quad V'(f)=\sigma'^2(f)+2\sum_k y_k.                 \tag{2}
$$
这里仅用整函数因子的含义，不假定余下乘积本身也是矩母函数。按 $y_k$ 递减排列、补零，$y_1$ 为弱图首根逆平方的极限。

则
$$
 \boxed{\qquad
  V'(f)-2\sum_k y_k
   \ \ge\
       \sup_g\{2C(f,g)-C(g,g)-D(g,g)\}.
 \qquad}                                                           \tag{3}
$$
右端取遍上述实线性组合。在 $C$ 的零空间取商后，$C+D$ 正定，故右端为 $[C(C+D)^{-1}C](f,f)$。尤其单窗时若 $V=C(f,f)>0$，则
$$
      2\sum_k y_k\le V'(f)-\frac{V^2}{V+D(f,f)},
                 \qquad V'(f)\le V .                               \tag{4}
$$
如果原图一次响应 $D(f,f)=0$，弱图保持方差且仍为高斯。若有 $V'(f)\le V^2/(V+D(f,f))$，也得到高斯，允许方差有非零损失。在多窗版本可只检验弱图方差至多为 (3) 的右端。取 $V=0$ 时直接由 $V'(f)\le V$ 处理。

## 原图的热响应

由[中心化能量的指数矩](../../lee/energy.md#指数矩)，(1) 给 $\sup\langle e^{c|E|}\rangle_J<\infty$，其中 $c>0$ 可小。对数归一化 $K=\log\langle e^{-E}\rangle_J$ 也一致有界，即使 $c<1$，这是由[相对熵估计](cost.md#改用相对熵)及 (1) 得到的。原图非负窗有一致次高斯上界，有限个窗的任意固定组合用 Hölder 即可。弱图由 Ginibre 亦然。故可先取原图 $(E,X_f)$ 关于所有基窗的联合弱极限，记作 $(E_*,L_f)$，并有各固定混合矩收敛。

关键等式是
$$
       \frac{\mathbb E E_* e^{tL_g}}{\mathbb E e^{tL_g}}
                   =\frac{t^2}2 D(g,g)\qquad(t\in\mathbb R).        \tag{5}
$$
在[反号荷累积量](../../lee/energy.md#反号荷扰动下高阶累积量的首个可能阶数)的窗条件下这是其中 $k=1$ 的情形。这里仅为一次插入给出不需要行平方和、窗系数上下界或同号荷传播的证明。

先令 $g$ 为非负组合。写
$$
 P_s(t)=\log\mathbb E e^{t L_g-s E_*}-\log\mathbb E e^{-s E_*}.
$$
在原点附近联合解析。对充分小的 $s\ge0$，它正是 $J-s\Delta$ 上磁窗对数矩母函数的极限，由指数矩和 Hölder 可传递每个固定阶矩。设 $d(s)=-\partial_t^4 P_s(0)$。在这些 $s$ 有 $d(s)\ge0$，且 $d(0)=0$，于是 $d(s)=O(s)$。由零点乘积，对 $l\ge3$，
$$
       |\partial_t^{2l}P_s(0)|\le
             (2l-1)!\left(\frac{d(s)}6\right)^{l/2}=o(s).
$$
奇阶为零，所以 (5) 左端即 $-\partial_s P_s(t)|_{s=0}$ 是至多四次的偶多项式，先在原点邻域成立，再沿实轴解析延拓。在以 $e^{tL_g}$ 倾斜的极限律中，用熵不等式得
$$
 c\,\mathbb E_t |E_*|\le
       \log\mathbb E e^{c|E_*|} + t^2 C(g,g)/2 .
$$
末项是高斯边缘倾斜的相对熵。因而四次项必为零。由前两阶系数得到 (5)。在每个固定阶，等式是关于基窗组合系数的多项式恒等式，从正开集传给任意实系数，再作解析延拓便得到所需的有符号版本。

## 补偿磁窗

在原图用 $tg$ 作实场，记此时的期望为 $\langle\cdot\rangle_{J,tg}$。直接换测度并用 Jensen，
$$
 \log\langle e^{tX_f}\rangle_{J'}
 \ \ge\
 \log\langle e^{tX_g}\rangle_J+
 t\langle X_{f-g}\rangle_{J,tg}-\langle E\rangle_{J,tg}-K .
$$
固定 $t$ 传到极限。右侧前三项由联合高斯性和 (5) 给出
$$
              \frac{t^2}2\{2C(f,g)-C(g,g)-D(g,g)\}.
$$
$K$ 一致有界，只需在最后送 $t\to+\infty$ 时消去。

解释左侧的 (2)。沿子列先对每个有序逆平方取极限，和受弱图方差控制。排在第 $M$ 项之后的各项至多 $O(1/M)$，故在实轴紧区间，尾部的对数与其二次项之差为 $O_t(1/M)$。这样得到 (2)，首根倒数也按极限矩母函数的零点唯一确定。将对数除以 $t^2/2$ 后令 $t\to+\infty$，由 $\sum y_k<\infty$ 和支配收敛得极限 $\sigma'^2(f)$。这证明 (3)。

若 $C(g,g)=0$，则 $L_g=0$，从而 $D(g,\cdot)=0$。在商空间，取 $f=0$ 知 $C+D$ 半正定。若仍有非零零向量 $g$，可选一基窗 $f$ 使 $C(f,g)\ne0$，用 $g$ 的实倍数令右端发散，矛盾。对右端完成平方即可。

以上仅用一个原图的可积实场比较。在任意强删图时 (1) 可以失效，即使有 (1)，也还需方差上界或一次响应消失才能由本页排除所有有限零点。
