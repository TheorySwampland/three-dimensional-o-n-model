# 各向同性零磁化线附近的统一红外消失

研究推导，待复核。取[真实活动平面](cone.md)，允许活动场 $t X$、被动场 $h Z$、单点易面 $u$ 同时存在。令 $\nu$ 为任一偶周期体积聚点，取单点坐标 $Y$ 且
$$
     K(x)=\nu(Y_0Y_x),\qquad
     \lambda_Y=\nu\left[(E_\nu(Y_0\mid\mathcal I))^2\right]
$$
其中 $\mathcal I$ 是平移不变事件。$K$ 也可读作活动平面点积，$\lambda_P$ 则取两坐标对应量的和。至此不需要唯一性。

## 先去掉可能存在的常数项

以紧温区中的各向同性点 $\beta$ 作参照，要求 $m_*(\beta)=0$。若
$$
 |\gamma-\beta|+|\kappa-\beta|+|u|+|t|+|h|\to0,\qquad |x|\to\infty ,
$$
则对所有以上聚点与参考参数一致有
$$
                  |x|\,|K(x)-\lambda_Y|\ \longrightarrow\ 0 .        \tag{1}
$$
对活动点积更换下标。无活动场时 $\lambda_P\le \mathcal M(\gamma,\kappa,u,h)^2$。故若取自[小被动场的无序区](torque.md)，无需减去常数项。若不加被动场，仍有
$$
        G_{\gamma,\kappa}(x)\le \mathcal M(\gamma,\kappa,0,0)^2
                                                +o(1/|x|).
$$
在 (1) 中先在每个指定参数取周期无限体积聚点，随后才令参数和位置共同变化。

说明证法。周期模型在坐标整面、半整面和面对角镜面都有反射正性，单点势和齐次场不改变该结论，普通跨面核仍正定。因此对单点二阶核可用[谱锥与整层比较](../../../ising-to-o-n/work/continuity/prediction.md#结论)给
$$
 |K(x)-\lambda_Y|
       \le C\,\frac{l}{|x|_\infty}
                   \left(K(2l e_1)-\lambda_Y\right)
                    \quad(|x|_\infty\ge4l).                         \tag{2}
$$
为说明混合性条件，只对 $K$ 操作。它的平移谱在原点的原子就是 $\lambda_Y$。沿任一坐标轴的转移表示中，能量零由[联合谱锥 (1)](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)只允许零横动量。该文取有界局部词的证明只用各向的镜面与平移，故适用。能量零的质量因而就是 $\lambda_Y$，也可对三坐标取盒平均识别。将这一原子去掉，剩下的核仍有每个轴的正谱表示、同一谱锥和格反射对称。对单点使用整层比较的证明，只须相应二阶核无能量零原子，见[空带边缘的正测度](../../../ising-to-o-n/work/continuity/prediction.md#空带边缘的一个正测度)，于是得到 (2)。没有声称去掉原子后的随机变量依然只依赖一个格点。对 $\lambda_P$，由非零频率红外上界知盒平均平方至多为周期全局平均平方加 $C/l$，再用[零模压强比较 (3)](transfer.md#先在零场积分)，送 $l\to\infty$ 即得。

若 (1) 失败，取参数与位置的反例列，令 $\beta$ 沿子列收敛到 $\beta_0$。其极限的磁化仍为零。所有局部聚点都是该各向同性图的平移不变态，由[同温选态](../../../ising-to-o-n/work/continuity/sphere.md#定理)唯一。因 $\lambda_Y\ge0$，固定 $l$ 在 (2) 取上极限，得到至多 $C l K_{\beta_0}(2l e_1)$。由[零磁化集合上的红外消失](../../../ising-to-o-n/work/non-gaussianity/summable/uniform.md#整个零磁化集合上的红外消失)令 $l\to\infty$ 即得矛盾。

## 转移二点时的平方和

在[无被动场的二点转移 (1)](displace.md#结论)中，若 $t\downarrow0$、$\delta\to0$ 且 $S=S_\beta(t)\to\infty$，可将其右端改为
$$
                            C M_\beta(t)^2+o(\delta\sqrt S).          \tag{3}
$$
确实在该文整个途中，周期横向 $K_L(x)=E[Y_0Y_x]\ge0$，行和至多 $2S$。因此在每个固定中间参数的无限体积聚点都有 $\lambda_Y=0$。先固定 $t,\delta$ 及有限半径 $R=\lfloor\sqrt S\rfloor$。沿途任意中间点的周期子列可再取参数及局部极限，行和上界保留。由 (1)，半径 $R$ 内的核平方和是 $o(R)$，因每个充分远球壳只付任意小常数，固定内域只付常数。周期上半径 $R$ 外以整面反射 Cauchy 及轴向的对数凸、周期反射对称，把最大核上估为距原点约 $R$ 的轴值，乘行和 $2S$。取上极限后由 (1) 同样为 $o(\sqrt S)$。这给整个段上
$$
                \limsup_L\ \sup_{\rm path}\sum_x K_L(x)^2
                                      =o(\sqrt S).
$$
右边的小量按 $t,\delta$ 的共同极限理解。代回[两点对真边的积分](displace.md#两点对任意真边)即证 (3)。
