# 两对对称插入的四点积分只取标量和自旋二

**研究推导，待复核。** 取[形式驻定弧的四点条件](../relative/fourth.md#结论)中的基场和实标记 $A$，记 $a=\|A\|^2$。只要维三全对称标量的三点数满足
$$
                      \mathcal C(A,A,W)=0\quad(W\in\mathcal E_3),   \tag{1}
$$
就有下面的积分公式。不先要求 $A$ 的积分 $\mathcal I(A)$ 为零。内部只要求保留两色的带符号置换，且 $\mathcal E_3$ 包括全部满足同一有限对称性的维三标量。若改为内部全 $O(2)$ 不变，则 $A$ 及 $W$ 一起用此要求。

令 $e$ 为单位方向，$P_l(1)=1$ 为 Legendre 多项式，$z\in\mathbb R^3$，置
$$
 \begin{split}
 K(z)&=\langle A(\infty) A(e) A(z) A(0)\rangle,\\
 K(r n)&=\sum_{\lambda,l}c_{\lambda,l}\,
                         r^{\lambda-6}P_l(e\cdot n),\\
 (4r)^6\langle A(-e) A(e) A(r n) A(-r n)\rangle
     &=\sum_{\lambda,l} b_{\lambda,l}\, r^\lambda P_l(e\cdot n),
                          \qquad 0<r<1 .                            \tag{2}
 \end{split}
$$
两排系数都非负，分别是[一枚内腿在心](../relative/heat.md)与中心对称的一对在径向球上的谱权。确实把内端按伸缩准备，外端恰为反演态，旋转轴稳定的每个自旋 $l$ 分量在旋转中的配对给 $P_l$ 乘本身的范数平方。每个紧子带上的绝对一致收敛可在稍大半径用反射平方取得，点态准备见[有限带的真球代表](fixed.md#有限带在真球上的矩)。第二排只有偶自旋。记
$$
 \begin{aligned}
 U_\lambda(\tau)&=\frac18\left(
     \frac{e^{-(\lambda-3)\tau}}{\lambda-3}
           -\frac{e^{-(\lambda+3)\tau}}{\lambda+3}\right)
       -\frac1{24}\left(\frac{e^{-(\lambda-1)\tau}}{\lambda-1}
           -\frac{e^{-(\lambda+1)\tau}}{\lambda+1}\right),\\
 V_\lambda(\tau)&=\frac1{15}\left(
     \frac{e^{-(\lambda-1)\tau}}{\lambda-1}
           -\frac{e^{-(\lambda+1)\tau}}{\lambda+1}\right),\\
 v&=\tanh^2\tau,\qquad w=v\exp(3v/4-23v^3/96).
 \end{aligned}
$$
取高于三的两族权的有限部
$$
     \mathcal R(A)=\operatorname{fp}_{w\downarrow0}
            \sum_{\lambda>3}\{b_{\lambda,0}U_\lambda(\tau)
                                      -b_{\lambda,2}V_\lambda(\tau)\}.
                                                                    \tag{3}
$$
有限部针对**合在一起的和式**，按 $w$ 展开取常数项。两种权在 $\lambda>3,\ \tau\ge0$ 都严格正。逐项置 $\tau=0$ 后再无限求和未经允许。

则以[应力二点系数](fixed.md) $C_T$ 作定标，有
$$
 \boxed{\quad
    \mathcal R(A)+\frac{27 a^2}{20\pi^2 C_T}
           =\frac{2}{\pi}\mathcal I(A)
               +\sum_{1<\lambda<3}
                 \frac{2\lambda^2\,4^\lambda}
                        {3(9-\lambda^2)(\lambda^2-1)}
                                      c_{\lambda,0}.
       \quad}                                                       \tag{4}
$$
特别，任何[驻定方向](../relative/fourth.md)都必须满足
$$
       \mathcal R(A)+\frac{27 a^2}{20\pi^2 C_T}
                \ \ge\,
               \frac{2d^2\,4^d}{3(9-d^2)(d^2-1)}
                              |\mathcal C(A,A,\varepsilon)|^2 ,
                                                                    \tag{5}
$$
$d$ 为[首中性标量](simple.md)的能量。等号要求 $AA$ 对三以下的其余标量全部为零。这里 $d$ 仅需在 $(1,3)$ 中，若 $d=2$ 也适用。尚未从[首层正核的有限带检验](control.md)推出 $\mathcal C(A,A,\varepsilon)$ 非零。

## 零点、单位点与无穷远

在 $\mathcal I(A)$ 中把三枚固定点换到 $0,e,\infty$，对 $K(z)$ 在前两点和无穷远的反演图用普通球形小孔。此变换下三枚固定维三场的共同标量因子为一，因为原三点等距为一，变换后的有限二点也相距一，见[三点变换](../relative/family.md#一次倍率微分)。积分变量的因子由体积抵消。

核对有限部的约定。三处各在相应图中都有 (2) 第一排的局部展开。能量到三时，除真空外均大于一，见[偶层下界](../stress/fusion.md#只假定共形子列时)及内部同时反号对称。自旋一最低为二，其能量二初级是[唯一真角流](conserved.md)，不在本表的内部不变部分。能量三的标量全是初级，且 $c_{3,0}=0$ 由 (1)。故无球平均对数项。改变球孔到光滑孔不改常数项。改局部共形坐标时，球半径乘以一个光滑正因子。可等价把球孔换为局部半径的 $s$ 次幂，积分后在 $s=0$ 取 Laurent 常数项。逐个径向幂积分即得这个等价。因子改换产生的常数差只可能由 $\lambda+j=3$ 的第 $j$ 个 Taylor 项给出。$\lambda=0,2$ 的项均为标量，所需 $j$ 奇，角平均为零。$\lambda=3$ 时只用位置常数乘角平均，也为零。故三张图中的有限部一致。

应力系数可直接识别。能量三的自旋二只有[真应力](fixed.md#真应力)，由[应力与两枚维三态的 Ward 三点数](angular.md#二次球谐正好检出所有边缘标量)，
$$
          c_{3,2}=\frac{27 a^2}{32\pi^2 C_T}.                        \tag{6}
$$
即把 $-9a/(8\pi)$ 平方，除以 $C_T$，再用 $(e\cdot n)^2-1/3=(2/3)P_2(e\cdot n)$。对中心对称的插入，在低于三的标量及恰好三的自旋二有
$$
       b_{\lambda,0}=4^\lambda c_{\lambda,0}\quad(0\le\lambda<3),
     \qquad b_{3,2}=64 c_{3,2},\qquad b_{3,0}=0 .                   \tag{7}
$$
这些层都是初级，把两内腿从 $0,r n$ 换到 $-r n,r n$ 使每份初级投影的归一系数多出 $2^\lambda$，平方即得。若有能量二的标量，它的一级后裔在第一排还有
$$
                            c_{3,1}=c_{2,0}.                        \tag{8}
$$
确实相同维数的两枚标量融合到能量 $h$ 的标量时一级平移系数为 $1/2$，与另两腿配对再微分 $|e-x|^{-h}$ 给 $h/2$。本式取 $h=2$。自旋一的初级在两相同标量的三点数中因交换奇而不出现。

## 中心对称变量

把 $z$ 在 $e$ 方向及横向半径写为复上半平面点，横向角已积分。取
$$
          \rho=e^{-t+\mathrm i\theta},\quad
          z=\frac{4\rho}{(1+\rho)^2},\quad
          u=\cos\theta,\quad t>0,\quad 0<\theta<\pi .
$$
这是复上半平面中除边界外的一一换元，可由 $\rho=(1-\sqrt{1-z})/(1+\sqrt{1-z})$ 直接检查。取 $n\cdot e=u$，则 $-e^{-t}n,e^{-t}n,e,-e$ 的交比就是 $z$。在其共面圆或平面内作分式线性变换，并用三维共形变换延拓，得
$$
       |z|^6 K(z)=\sum_{\lambda,l} b_{\lambda,l} e^{-t\lambda}P_l(u).
$$
这里用成对距离的六次幂消掉四个点的局部倍率。写 $h=\cosh t$，则
$$
   |z|=\frac2{h+u},\qquad |1-z|=\frac{h-u}{h+u},\qquad
        d^3z\,|z|^{-6}=\frac\pi4\sinh t\,(h^2-u^2)\,dt\,du .         \tag{9}
$$
最后一式可将 $2\pi\operatorname{Im}z$ 乘复换元的 Jacobian 核算。由此在 $t>\tau$ 上积分，$t\to\infty$ 端用有限部，所得恰为
$$
        \frac\pi2\sum_{\lambda,l}
             b_{\lambda,l}
             \{\mathbf1_{l=0}U_\lambda(\tau)
                             -\mathbf1_{l=2}V_\lambda(\tau)\}.       \tag{10}
$$
零系数处不代进可能有极点的分母。确实角平均把 $h^2-u^2$ 变成标量 $h^2-1/3$ 和二次球谐的 $-2/15$，且
$$
       \sinh t\,(\cosh^2t-1/3)=\tfrac14\sinh(3t)-\tfrac1{12}\sinh t.
$$
$t\to\infty$ 用 $e^{-t}$ 作孔，和 $|z|$ 之比在零点是光滑正函数，用前节的奇偶核对即可。固定 $\tau>0$ 时仅有有限项需要该处取有限部，其余有正的径向缓冲。

## 对称截断产生的接触项

先在 $t$ 小处取截断量 $v=\tanh^2 t$，再用 $w=v\exp(3v/4-23v^3/96)$，在零点附近单调。$t$ 趋零时，除远端和 $e$ 两处外只去掉趋零体积的正距部分。映射 $z\mapsto z/(z-1)$ 连同必要的共轭交换这两处、保持 $t$ 和积分密度。故只需计算在 $e$ 处改孔的差，再乘二。

在 $e$ 旁写 $z=e+r n,\ x=e\cdot n$，由 (9) 有
$$
               v=\frac{2r(1-x)}{(1+r)^2},
       \qquad K(e+r n)=\sum c_{\lambda,l} r^{\lambda-6}P_l(-x).
$$
下式只在 $e$ 的小邻域使用。改为 $w$ 的 $s$ 次幂后，新的有限部减普通球孔有限部为
$$
       2\pi
        \sum_{\lambda+j=3}\sum_l c_{\lambda,l}
                \int_{-1}^1 P_l(-x)
                         [r^j]\log(w/r)\,dx .                       \tag{11}
$$
说明此时角端 $x=1$ 允许 $w/r=0$。在小邻域可写 $w=r\,b\,g(r,b)$，$b=2(1-x)$，$g$ 光滑正且 $g(0,b)=1$。对足够大的 $\operatorname{Re}s$ 逐项积分，有限个低项的 $b^s$ 在 $s=0$ 邻域仍角可积，Taylor 余项也一致。把径向积分延到零，只有 $r^{-1+s}$ 的极点能乘上 $s$ 项，给 (11)。这与按 $w>\delta$ 截断后取 $\delta$ 的常数项一致。具体地先在每个 $b$ 以 $r'=r g(r,b)$ 替换，再在 $r'b>\delta$ 上逐个实幂积分。可在固定小 $r'$ 范围展开，$b$ 从 $\delta/r'$ 到 $4$ 的积分只新增正整数幂和其对数。以 $s\int_0^{\delta_0}\delta^{s-1}\mathbf1_{w>\delta}\,d\delta$ 核对常数即得上述等价。高于三的局部余项普通可积，不引入差额。

具体展开有
$$
 \begin{aligned}
 [r^0]\log(w/r)&=\log b,\\
 [r^1]\log(w/r)&=-2+3b/4,\\
 [r^3]\log(w/r)&=-2/3+9b/4-23b^3/96 .
 \end{aligned}
$$
最后一行的角平均为零，因 $b$ 在 $[0,4]$ 均匀。第二行的角积分为 $-1$，正好抵掉 (8) 乘以 $\int_{-1}^1 P_1(-x)\log b\,dx=1$。二次球谐给 $\int_{-1}^1 P_2(-x)\log b\,dx=-1/3$。所以两处合计
$$
     \operatorname{fp}_{w\downarrow0}\text{式 (10)}
                       =\mathcal I(A)-\frac{4\pi}{3}c_{3,2}.       \tag{12}
$$
调整 $w$ 只是为了消掉真空和恰二次标量的修正。直接用 $v$ 截断时，(12) 中还要减 $4\pi(4c_{0,0}/3+3c_{2,0})$。

最后
$$
       U_0(0)=0,\qquad U_\lambda(0)
           =\frac{2\lambda^2}{3(\lambda^2-9)(\lambda^2-1)},\qquad
                           V_3(0)=\frac1{60}.
$$
代入 (7)、(10)、(12) 后，显式应力项为 $(8/3-64/60)c_{3,2}=(8/5)c_{3,2}$，按 (6) 即为 (4)。所有三以下标量系数非负，保留其中的 $\varepsilon$ 系数给 (5)。此计算不假设高带之差的符号。

## 两种径向谱的合式

令
$$
        \mathcal S(A)=\operatorname{fp}_{\epsilon\downarrow0}
                   \sum_{\lambda>3}
                  \frac{c_{\lambda,0}}{\lambda-3}
                             e^{-\epsilon(\lambda-3)} .
$$
将[单轴热窗 (2)](../relative/heat.md#两个公式)与 (4) 配平，得
$$
 \boxed{\begin{aligned}
   \mathcal R(A)+\tfrac{48}5\mathcal S(A)
    &=\tfrac{16}5 a^2+\tfrac{16}{5\pi}\mathcal I(A)\\
    &\quad+\sum_{1<\lambda<3}
      \left\{\frac{2\lambda^2\,4^\lambda}
                      {3(9-\lambda^2)(\lambda^2-1)}
                         +\frac{48}{5(3-\lambda)}\right\}c_{\lambda,0}.
 \end{aligned}}                                                     \tag{13}
$$
因为单轴谱的常数项减 $c_{3,2}/6$ 为 $\mathcal I(A)/(8\pi)$，$48/5$ 倍正好与 (4) 的 $8c_{3,2}/5$ 相消。于是驻定方向上两种高层的合式至少为 $16\|A\|^4/5$。若还探到任何低标量非零，必严格大于此值。两种高层的有限部分别取，(13) 已不含守恒层的定标。
