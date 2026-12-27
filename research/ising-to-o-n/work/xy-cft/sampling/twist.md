# 球外单点的二次扭曲

**李代数恒等式，待复核。** 取[真场上的共形群四次原函数](../screening/lie.md)所用的 $G=SO_0(4,1)$。把消去限制到保球子群 $H=SO_0(3,1)$ 是一种尝试。若始终使用球内读数，可将远处标量插入视为球外的标量函数。此时 $H$ 上的二次问题只需一个零阶代数算子。下文同时给出仅用球外标量函数时无法消去所有次数的例子。

## 球外函数

设 $H$ 保持一个固定的球，$\mathfrak g=\mathfrak h\oplus\mathfrak m$ 是对应分解，$\mathfrak m$ 是 $H$ 的四维标准表示，$K=SO(3)\subset H$ 固定球外一点。球外开域同构于 $H/K=\mathbb H^3$。用曲率 $-1$ 度量。球外插入一枚能量三的标量，与局部读数的配对按体积密度变换，见[固定极点](../modulus/finitepole.md#空隙中的点态)。除以球外双曲体积元后，$H$ 只作标量拉回。若用单位球内图表示这张外域、$\rho=(1-|x|^2)/2$，则光滑欧氏体积密度 $F(x)dx$ 的双曲系数为 $\rho^3 F(x)$。

写 $B_i,M_i$ 为三个单位推进和轴转动，李括号为
$$
    [M_i,M_j]=\epsilon_{ijk} M_k,\qquad
    [M_i,B_j]=\epsilon_{ijk} B_k,\qquad
    [B_i,B_j]=-\epsilon_{ijk} M_k .
$$
系数函数的标量作用生成元也用这些字母，取 $g$ 作用为 $(U_g F)(x)=F(g^{-1}x)$。则
$$
                 \boxed{\quad\sum_i B_i M_i F=0 .\quad}           \tag{1}
$$
确实在双曲面模型的空间坐标 $y\in\mathbb R^3$ 上有
$B_i=-\sqrt{1+|y|^2}\,\partial_i$、$M_i=-(e_i\times y)\cdot\partial$。求和后一阶项的系数为零，二阶项由导数交换消失。这是该标量表示上第二个 Casimir 为零。对一般真场读数的酉表示不作此断言。

## 相对二形式

取相对 $(\mathfrak h,\mathfrak k)$ 的微分，系数为球外标量函数再张量 $\Lambda^2\mathfrak m^*$。用 Lorentz 度量认同这枚有限维因子与 $\mathfrak h$ 的伴随表示。取实线性同构
$$
          M_j\mapsto e_j,\qquad B_j\mapsto i e_j
$$
到 $\mathbb C^3$，$i$ 在系数中表虚数单位。由括号，旋转和推进在这枚因子上分别作 $L_j$ 和 $i L_j$，$L_j v=e_j\times v$。相对余链就是沿推进取槽且对 $K$ 等变的张量。对一次和二次分别以第一个指标及其三维对偶编码，有限维因子用第二个指标。记相对微分为 $d_j$，下标表示输入次数。由两个推进的括号只在旋转中，得到
$$
 \begin{aligned}
       (d_1 X)_{ia}
         &=(\operatorname{curl}X)_{ia}
                   + i(\delta_{ia}\operatorname{tr}X-X_{ai}),
       &(\operatorname{curl}X)_{ia}&=\sum_{j,k}\epsilon_{ijk}B_j X_{ka},\\
       (d_2 Y)_a
         &=\sum_i B_iY_{ia}+i\sum_{i,b}\epsilon_{aib}Y_{ib}.
 \end{aligned}                                                     \tag{2}
$$
例如 $d_1$ 的代数项用 $\sum_j\epsilon_{ijk}\epsilon_{ajb}
=\delta_{ia}\delta_{kb}-\delta_{ib}\delta_{ka}$。

给 $K$ 等变的 $v$ 和对称张量 $Q$，有
$$
        \operatorname{curl}v=0,\qquad
         \operatorname{Sym}\operatorname{curl}Q=0 .
$$
事实上在标量作用下 $M_jv=-L_jv$，而 $M_jQ$ 为在两个指标上分别作 $-L_j$ 后相加。用 (1) 逐分量即得。对纯迹张量 $\delta_{ia} f$，其旋度当然也只有反对称部分。

将 $Y$ 的对称部分写成 $I f+Q$，$\operatorname{tr}Q=0$。定义
$$
    X=\frac{1}{2i} I f+iQ,\qquad
     \boxed{\quad
       (Y-d_1 X)_{ia}=\frac{1}{2i}\sum_l\epsilon_{ial}(d_2 Y)_l .
           \quad}                                                   \tag{3}
$$
由 (2) 及旋度的消失，左边是反对称张量，写作 $\epsilon_{ial}v_l$ 求和。其 $d_2$ 像为 $-\operatorname{curl}v+2iv=2iv$，且 $d_2d_1=0$，故得 (3)。两侧构造都只用固定矩阵乘法。特别若输入及闭合误差在 $\rho^3 C^\infty$ 中有界，则原函数及误差在同一个空间有界，有限阶也一样。若在所有推进方向上取微分，(3) 中的 $X$ 也不损失阶数。本式只对相对次数二成立，不处理整个 $\mathfrak g$ 的四个槽。

## 仅用球外插入的障碍

整个球外开域上的标量密度模中存在没有原函数的闭四形式。用任意球外欧氏坐标 $x$，对生成元作用记为 $Y=Y^i(x)\partial_i$，在函数上以该向量场为微分，取相应的向量场括号。若几何群用反向拉回，$Y$ 就是几何运动速度的负值。设
$$
     \ell(Y)=\tfrac13\operatorname{div}Y,\qquad
        a(Y)=d_x\ell(Y) .
$$
散度的括号公式给出 $\ell$ 是函数系数的闭一次余链。因 $d_x$ 与李导数交换，$a$ 是一形式系数的闭一次余链。在有向欧氏图中把最高次微分形式与体积密度认同。

取四次余链
$$
     \Theta(Y_0,\ldots,Y_3)=
        \sum_{j=0}^3(-1)^j\ell(Y_j)\,
            a(Y_0)\wedge\cdots\widehat{a(Y_j)}
                             \cdots\wedge a(Y_3).
$$
这是 $\ell$ 与三份 $a$ 的积除以 $3!$，各积均为模间的等变双线性映射，所以 $d\Theta=0$。只在同一个有界球图中作此构造。各共形向量在闭球上光滑，密度换成双曲系数后都在 $\rho^3 C^\infty$ 中。

在球外域取一点为图的原点，取速度场 $D=x\cdot\partial$ 及 $K_i=(2x_i x-|x|^2e_i)\cdot\partial$。有 $[D,K_i]=K_i$，且 $K_i$ 彼此交换。四枚都在原点消失，在原点的密度微分只剩乘散度，即 $D$ 给三，$K_i$ 给零。故对任何光滑密度系数三余链 $\Gamma$，
$$
    (d\Gamma)(D,K_1,K_2,K_3)(0)
                  =(3-3)\Gamma(K_1,K_2,K_3)(0)=0 .
$$
但 $\ell(D)=1,\ a(K_i)=2\,dx_i$，所以 $\Theta$ 对同一四槽给八倍欧氏体积。这也排除了仅靠外域光滑性及任意阶固定导数上盖把每份闭四形式在零阶一致逼近到精确四形式。这里未把例子实现为带有整个真实概率空间控制的磁报告余链。
