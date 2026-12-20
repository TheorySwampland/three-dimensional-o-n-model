# 单个交错符号对任意边角扰动的检测

三维最近邻零场 XY 铁磁，$\beta>0$，全对齐磁化为零。$\eta$ 为任意 Gibbs 态，$\lambda$ 为其[交错二值报告](bit.md)律，$P_y$ 为给定报告后的重建核。每点只读一个符号，偶点读 $X$ 号，奇点读 $Y$ 号，允许逐点独立误报率 $0\le\epsilon_i\le 10^{-10}$。

取任意有限支撑实边表 $b=(b_{x,a})$，每条边按正格轴 $e_a$ 定向一次。定义
$$
          T_b=\sum_{x,a} b_{x,a}\beta\sin(\alpha_{x+e_a}-\alpha_x),
          \qquad U_b(y)=P_y T_b .
$$

**定理。** 有只依赖 $\beta$ 的 $c_\beta>0$，使
$$
 \boxed{\qquad
      c_\beta\|b\|_2^2
       \le\operatorname{Var}_\lambda U_b
       \le\operatorname{Var}_\eta T_b-c_\beta\|b\|_2^2 .
 \qquad}                                                            \tag{1}
$$
这里的 $b$ 可以有非零环量。[梯度测试的证明](bit-energy.md)只用角 Ward 对符号对的直接作用。对于任意边表，普通频率的检测改用[三角波交叉谱](triangle-spectrum.md)，并用一组新的条纹报告处理另一个特殊频率。

上界已经在[条件方差 (5)](bit-current.md#二阶响应)证明。下界同样只需证明恒定误报率 $\epsilon=10^{-10}$，因为可从更低误报率的通道再作独立误报。以下沿用[单点改变的 Fourier 系数](bit-energy.md#单点改变的-fourier-系数)的记号
$$
    s(x)=(-1)^{x_1+x_2+x_3},\qquad p_*=(\pi,\pi,\pi),\qquad
    K_a(y)=P_y[\beta\sin(\alpha_{e_a}-\alpha_0)].
$$
由平移时交换两轴的规则，
$$
    U_b(y)=\sum_{x,a}s(x)b_{x,a}K_a(\tau_x y).
$$

## 三个方向的响应

对指数局部 $F$，记
$$
 M_F(q,y)=\sum_x e^{\mathrm i q\cdot x}
                      \Delta_0(F\circ\tau_x)(y),
$$
其中 $\Delta_0$ 是原点设为正、设为负的两次读数之差。将证存在有限多份确定的报告 $y^1,\ldots,y^m$ 与 $c>0$，使对所有 $q\in\mathbb T^3,v\in\mathbb C^3$ 有
$$
         \sum_{\ell=1}^m
           \left|\sum_a v_a M_{K_a}(q,y^\ell)\right|^2
                        \ge c|v|^2 .                                \tag{2}
$$
由 $M_F$ 的连续性、环面与单位球的紧性，只需证明若 $F=\sum_a v_a K_a$ 在某一点 $q$ 满足 $M_F(q,\cdot)\equiv0$，就有 $v=0$。

取 $q\ne0,p_*$。选自由参考态 $\nu$ 和其报告律 $\lambda_0$，取 $G_j(y)=y_0y_{e_j}$。由[公共零点与平移差](bit-energy.md#公共零点与平移差)及同文 (6)–(7)，若 $M_F(q,\cdot)\equiv0$，那么 $F$ 与三个 $G_j$ 的交叉谱在 $q$ 附近都几乎处处以 $C|p-q|$ 控制。

然而，共同转动真实自旋，得到
$$
 \begin{aligned}
 \lambda_0[(K_a\circ\tau_x)G_j]
    &=s(x)\,\beta(1-\epsilon)^2\,\frac8{\pi^2}
          \nu\left[\sin(\alpha_{x+e_a}-\alpha_x)
                              h(\alpha_{e_j}-\alpha_0)\right],\\
 h(t)&=\frac\pi4\arcsin(\sin t).
 \end{aligned}                                                       \tag{3}
$$
确实两次独立误报给出 $(1-\epsilon)^2$。共同转角均匀平均下，
$\operatorname{sgn}\cos\alpha_0\,\operatorname{sgn}\sin\alpha_{e_j}$
的均值为 $2\arcsin(\sin(\alpha_{e_j}-\alpha_0))/\pi$，第一因子的边流不变。两边的单一读数均值都是零。

右侧的 $3\times3$ 交叉谱矩阵，除正常数与动量平移外，其 Hermitian 部至少为 $0.030(1-\sqrt{0.9})I$。这是将[三角波比较 (1)–(2)](triangle-spectrum.md)用于任意有限支撑复边表，再用三角多项式的稠密性转到几乎每个频率。两类边场均有谱密度，例如用[反对称边谱](bond-spectrum.md)。选择相反的 Fourier 符号或转置矩阵不影响这个下界。故每个单位行向量与交叉谱矩阵相乘后，其长度几乎处处严格离零，与上段的衰减矛盾。

## 特殊频率与条纹报告

当 $q=p_*$，用[螺旋报告](bit-helix.md)和[两个特殊频率](bit-energy.md#两个特殊频率)中关于 $p_*$ 的论证，直接得到 $v=0$。当 $q=0$，[平移差的周期求和 (5)](bit-energy.md#公共零点与平移差)给出 $F$ 在任意四周期报告上的空间平均等于 $F(+)$。同时翻转全部偶点报告将每条 $K_a$ 的读数变号，因为对偶数步平移相当于反射 $X$，对奇数步平移相当于反射 $Y$。故平均恒为零。全正报告的 $K_a$ 值相同且严格正，见[全正报告](bit-energy.md#两个特殊频率)，所以 $\sum v_a=0$。

还需一份三个方向的流平均不全相等的四周期报告。令
$$
 y_x=(-1)^{x_1}\chi(x_2),\qquad
       \chi(0)=\chi(1)=1,\qquad \chi(2)=\chi(3)=-1
$$
并把 $\chi$ 四周期延拓。记 $t_{xz}=y_xy_z$。沿三个正方向的 $t$ 依次为 $-1,(-1)^{x_2},1$。每点接触三条正边与三条负边。用局部坐标
$$
     s_x=y_x(C_x,L_x)\quad(x\text{ 偶}),\qquad
     s_x=y_x(L_x,C_x)\quad(x\text{ 奇}),
$$
则报告后的先验各点相同，偏向 $C_x\ge0$ 的半圆，边指数为
$\beta t_{xz}(C_x L_z+L_x C_z)$。

保持 $t$ 的格变换在点上可迁，即任意两个点都可互相移到。具体可沿第一、第三轴任选平移，第二轴平移偶数步及反射 $x_2\mapsto1-x_2$。交换第一、第三轴再沿第二轴平移一步使全部 $t$ 反号，同时改 $L\mapsto-L$ 保持权不变。由后验唯一性，$P_y L_x=0$，$P_y C_x=m$ 与点无关。给定邻点时，第一坐标场为 $\beta\sum_{z\sim x}t_{xz}L_z$，均值零且模长至多 $3.12$。第二坐标场 $\beta\sum_{z\sim x}t_{xz}C_z$ 在邻点均落于其报告半圆时模长至多 $1.56$。由[半圆场下界及误报估计](bit-helix.md#半圆场的一次下界)得 $m>0.518$。同文的边缘最大相关 (2) 因而给出
$$
           P_y(C_x C_z-L_x L_z)
                  \ge m^2-0.36(1-m^2)>0.004\quad(x\sim z).
$$
对 $z=x+e_a$，$K_a(\tau_x y)=\beta t_{xz}P_y(C_x C_z-L_x L_z)$。所以第一方向的平均严格负，第三方向严格正。将三轴任意置换，用每个平均向量都与 $v$ 配对得零，可见 $v_1=v_2=v_3$。结合分量和为零得 $v=0$，证毕 (2)。

## 回到给定的 Gibbs 态

由 Plancherel，将 (2) 用于 $x\mapsto s(x)b_{x,a}$ 的 Fourier 变换。置
$$
      L_{z,\ell}=\sum_{x,a} s(x)b_{x,a}\,
                         \Delta_0(K_a\circ\tau_{x-z})(y^\ell),
       \qquad \sum_{z,\ell}|L_{z,\ell}|^2\ge c\|b\|_2^2 .             \tag{4}
$$
这是在报告 $\tau_{-z}y^\ell$ 上读到的 $\Delta_z U_b$。固定大半径 $R$。在 $z+Q_R$ 内强制该图案，中心分别改成正、负，取两个图案的指示函数分别除以给定块外的条件概率，再相减，所得读数记为 $H_{z,\ell}$。由[从确定报告到任意态](bit-energy.md#从确定报告到任意-gibbs-态)的逐点条件消去和 Gram 矩阵估计，
$$
 \begin{aligned}
    \sum_{z,\ell}|\lambda(H_{z,\ell}U_b)|^2
          &\le C_R\operatorname{Var}_\lambda U_b,\\
    |\lambda(H_{z,\ell}U_b)-L_{z,\ell}|
          &\le C e^{-c'R}\sum_{x,a} e^{-c'|x-z|}|b_{x,a}|.
 \end{aligned}
$$
第二式只用单边 $J$ 的指数局部性，常数不依赖 $R$。由卷积不等式可固定 $R$ 使总误差二范数至多为 $\sqrt c\|b\|_2/2$，结合 (4) 即得 (1)。

特别地，对于自由态，$\operatorname{Var}_\nu T_b\le\beta\|b\|_2^2$。确实在有限自由盒把各边角差改为 $\alpha_x-\alpha_{x+e_a}+t b_{x,a}$，整配分在零扭转处最大，由逐边非负 Fourier 展开取模即得。二阶微分后传到极限即可。因此在这一态，任意边角方向上的 Fisher 信息都由二值报告保留固定正比例，也都丢失固定正比例。对任意 Gibbs 态的梯度方向也有同一结论。对于一般态的非梯度方向，(1) 只给出按 $\|b\|_2^2$ 度量的两个绝对下界。
