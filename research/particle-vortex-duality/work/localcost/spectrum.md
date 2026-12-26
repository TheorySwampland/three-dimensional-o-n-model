# 大荷点词的质量、能量与横动量

**条件定理，研究推导待复核。** 用[镜像的距离差与偶步谱](mirror.md#点状极限和远端)，这里只取一枚真点，且规范侧在每个固定荷先去格距。这样可用[整数点单极的全旋转](../radial/rotation.md#结论)读联合谱。临界谱率和横向中心极限也见[所有曲线聚点](../dilution/power.md)。本页用同一实横向指数的精确式取任意正间隔、复矩和全部中偏差，不需要小源三次律的定量余项。

## 两套谱实验

取 $n/k\to b\ne0$，$n$ 为整数，$k=L^2\to\infty$，$s=L^3$。$S_n(r)$ 为真荷 $n,-n$ 的分离两点，$r$ 为欧氏距离。取
$$
            \alpha=\frac{2a_*}{\sqrt{4\pi}}|b|^{3/2},
                   \qquad a_*=\frac2{3\sqrt{3c_*}} .
$$

* GG 取[整数点单极全旋转](../radial/rotation.md#结论)的可微点或连续单侧实现，假设共同的 $G(t,H)\sim c_* |H|^3$。每个 $n,L,T$ 先取相应的连续分离点核，随后在固定 $T$ 送 $L\to\infty$，最后 $T\to\infty$。令距离单位 $D=TL$。
* XY 用[真谐波三项条件](../current/harmonic.md)，$\beta_\chi$ 的真实高荷单位二点 $S_n(r)=r^{-2L_{|n|}}$。各荷先去格距，再送 $L\to\infty$。取 $D=1$，$c_*$ 是相应真实恒源系数。

写时间和两个空间方向的平移谱为 $(E,p)$，$p\in\mathbb R^2$。取 $d>0$，在该荷点词的联合正谱上乘 $e^{-dDE}$，再除以 $S_n(dD)$ 得概率 $\mathbb P_d$，即镜面两侧各留时间 $dD/2$ 的单位向量的谱概率。用
$$
            Y=\frac{D E}{s},\qquad P=\frac{D p}{s},\qquad
                 M=\sqrt{Y^2-|P|^2} .
$$
$M$ 是按同一单位读出的不变质量。本页只读正时间核，不在两插入重合处延拓分布。

## 结论

在任一实 $u\in\mathbb R,\ \xi\in\mathbb R^2$ 满足 $d-u>|\xi|$ 时，
$$
   \boxed{\quad
    \lim s^{-1}\log\mathbb E_d e^{s(uY+\xi\cdot P)}
            =\alpha\log\frac{d}{\sqrt{(d-u)^2-|\xi|^2}} .
    \quad}                                                         \tag{1}
$$
$(Y,P)$ 的速度 $s$ 好大偏差率为
$$
 \boxed{\quad
         I_d(y,p')=d y-\alpha
             -\alpha\log\!\left(\frac d\alpha
                                  \sqrt{y^2-|p'|^2}\right)
                              \qquad(y>|p'|).
    \quad}                                                         \tag{2}
$$
其余取正无穷。$Y$ 和 $M$ 各自都有[一维率 (4)](mirror.md#点状极限和远端)。更精确地，
$$
                  \sqrt s\, P\ \Rightarrow\
                             \mathcal N(0,\alpha d^{-2} I_2).
                                                                    \tag{3}
$$
(3) 的全部联合矩和复矩母函数也收敛，后者在复紧集上一致。任取 $a_s\to\infty$、$a_s/\sqrt s\to0$，则 $\sqrt s\,P/a_s$ 在速度 $a_s^2$ 有二次率 $d^2|p'|^2/(2\alpha)$。规范侧各次极限允许 $a_s$ 只与 $s$ 有关，或在上述次序满足这两项极限。没有据此给出中心化质量或能量的同阶高斯极限。

## 正谱和实横向指数

由分离点的反射正性与旋转，按[标量二点谱](../critical/half.md#二点谱)，存在正测度 $\nu_n$ 满足
$$
    S_n\!\left(\sqrt{t^2+|x|^2}\right)
             =\int e^{-tE+ip\cdot x}d\nu_n(E,p),
               \qquad t>0,\qquad E\ge |p| .
$$
点上若有零能量投影可一并保留。所引谱论证只用固定正时间的指数权有限、强连续时间转移和全旋转。前两项在 GG 由[点词反射空间](../current/visible.md#点词与谱底)，在 XY 也可直接由已知二点幂核得到。对任意单位方向 $e$，将 $x=r e$ 沿一复参数延拓，$|\operatorname{Im}r|<t$ 时两边全纯。左边的根取正实部，$S_n$ 在右半平面按其零横位移谱延拓。右边由前锥支撑可作相同延拓。代入纯虚横向值，有精确等式
$$
   \mathbb E_d e^{s(uY+\xi\cdot P)}
           =\frac{S_n(D\sqrt{(d-u)^2-|\xi|^2})}{S_n(Dd)} .
                                                                    \tag{4}
$$
GG 端用[单团的同模距离比](ratio.md#一个主表和若干镜像对)，XY 端用[高荷主项](../current/stereo.md) $2L_{|n|}/s\to\alpha$。两侧都有
$$
              \lim s^{-1}\log\frac{S_n(D r)}{S_n(D d)}
                                       =\alpha\log(d/r),\quad r>0 .
                                                                    \tag{5}
$$
这得 (1)。

## 率和实倾斜

(1) 在原点邻域有限，给强指数紧性。令 $q=d-u$，在 $q>|\xi|$ 上作 Legendre 变换。对 $y>|p'|$，驻点唯一，
$$
             q=\frac{\alpha y}{y^2-|p'|^2},\qquad
             \xi=\frac{\alpha p'}{y^2-|p'|^2}.
$$
代回为 (2)。在边界 $y=|p'|$ 上令 $q\to\infty$，取 $|\xi|=q-1$ 与 $p'$ 同向，线性损失有界而对数趋于无穷，外部更直接。于是有限率点均由开域中的实倾斜达到。对任一此点按相应参数倾斜，以小增量在各坐标作双向 Markov 得指数集中，撤去倾斜给开集下界。闭集上界由有限覆盖和紧性。$Y$ 的收缩取 $p'=0$ 即得一维率，$M$ 的收缩也取 $p'=0$，因在固定 $M>0$ 时 $y\ge M$。$M=0$ 对应无穷率，包含一切可能的零能原子。

另一种精确读法是去掉零能量原子后，按质量 $m$ 分解 $\nu_n$。在每份非零壳上是 $d^2p/E$ 乘只依赖 $m$ 的因子，允许 $m=0$ 的光锥去原点。因 $|p|\,d|p|=E\,dE$，加 $e^{-dDE}$ 归一后，
$$
             s d(Y-M)\ \text{为均值一的指数变量，}
$$
且与 $M$、均匀的横向方向独立。XY 的 $M$ 此时为形状 $2L_{|n|}-1$、率 $s d$ 的 Gamma 变量，由 $S_n(r)=r^{-2L_{|n|}}$ 的标量谱即得。GG 未要求质量谱本身有密度。

## 比大偏差更细的横动量

函数
$$
          f_s(r)=s^{-1}\log\frac{S_n(D r)}{S_n(D d)}
$$
在正轴上凸，因为是正 Laplace 变换的对数。(5) 的极限可微，故任意两条同时趋向 $d$ 的不同正间隔的割线斜率均趋于 $-\alpha/d$。具体只须用 $d\pm\delta$ 外两端的固定差商夹住，按原次序取极限，再令 $\delta\downarrow0$。在 (4) 取 $u=0$、横向参数 $a_s\xi/\sqrt s$，得到
$$
 \begin{aligned}
      a_s^{-2}\log\mathbb E_d
                 \exp\{a_s\sqrt s\,\xi\cdot P\}
          &=\frac{s}{a_s^2} f_s(\sqrt{d^2-a_s^2|\xi|^2/s})\\
          &\longrightarrow\frac{\alpha}{2d^2}|\xi|^2 .
 \end{aligned}
$$
允许 $a_s=1$，此时就是高斯矩母函数的收敛，任意固定倍实剂量的界也给复紧集收敛。取发散的 $a_s$ 后，用上一节同一实倾斜和有限覆盖论证给二次率。原欧氏位置的相应结论为
$$
      \frac{S_n\!\left(D\sqrt{d^2+|x|^2/s}\right)}
           {S_n(Dd)}
                    \longrightarrow e^{-\alpha |x|^2/(2d^2)} .
$$
这是一份未除以速度的精确比值。它用到了横向位移的剂量先以平方进入欧氏距离，因而只需一阶距离斜率。格距与点荷任意联动时仍有[镜像距离公式](mirror.md)，本页的全旋转步骤则只在去格距后的真点核上使用。
