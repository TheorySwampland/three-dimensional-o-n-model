# 保球相对二次的真实逆

**固定共形聚点上的推导，待复核。** 用[球外扭曲的记号](twist.md#相对二形式)和[保球推进的径向逆](radialkernel.md)。这里直接在真实读数上消去二次项，允许任意 $1<p<\infty$。普通保球导数只需多留固定阶就有多项式上盖。还会区分无散度无迹部分的横向问题和球外点态，未将全部二次项上的一阶横向微分放入普通强矩。

## 相对方程

取[保球分解 (3)](../rayleigh/cartan.md#保球子群的四个分量)的 $(2,2)$ 槽。只解 $d_H$，即系数为真场上的 $L^p$ 张量 $\Lambda^2\mathfrak m^*$，只沿三维双曲推进取相对微分。按[标量后继的编码](scalar.md#二次右逆的这一部分)以复矩阵 $Y$ 表此槽，写
$$
       \operatorname{Sym}Y=I f+Q,\qquad \operatorname{tr}Q=0 .
$$
在尺度截断前，若 $Y$ 光滑，有相对一次的 $X$ 满足
$$
 \boxed{\qquad
    \|X\|_{m,p}\le C_{m,p}\|Y\|_{m+b,p},\qquad
    \|Y-d_H X\|_{m,p}\le C_{m,p}\|d_H Y\|_{m+b,p}
       \qquad}                                                      \tag{1}
$$
某一固定 $b$，只测保球导数。所有构造都可取光滑径向截断，最大距离不超过 $C T$，两式右边分别另付
$C_{m,p} e^{-c_p T}\|Y\|_{m+b,p}$ 即可。输入有明确的一阶或高阶横向导数时，有限截断的相应导数总有 $e^{C_m T}$ 倍的粗界。这里只用一定次数的截断，若要继续在下一级使用，则须另配费用。

## 两种对称项

用[旋度和对称梯度](scalar.md#约定与一个代数式) $C,S,G$，Casimir 为 $\mathcal C$。对等变向量，
$$
        \operatorname{div} G v
              =\tfrac12(\mathcal C-4)v+\tfrac16\nabla\operatorname{div}v.
$$
确实 $\sum_j[B_j,B_i]v_j=-2v_i$，而旋转平方和为 $-2$。置 $w=\operatorname{div}Q$，定义
$$
       v=-2R_4^1 w-\tfrac12\nabla R_4^0 R_3^0\operatorname{div}w,
                   \qquad Q_0=Q-Gv .
$$
则 $\operatorname{div}v=-3R_3^0\operatorname{div}w/2$，代回得 $\operatorname{div}Q_0=0$。这里散度与 Casimir 交换，故也有
$\operatorname{div} R_4^1=R_4^0\operatorname{div}$。同理
$$
        S G=\tfrac12 G C,\qquad
        \operatorname{div}S Q=\tfrac12 C\operatorname{div}Q ,
$$
因为 $2S$ 与 $C$ 在各自的槽上是同一个中心元。

对 $\operatorname{div}Q_0=0$，有
$$
                  (S^2+1)Q_0=(4-\mathcal C) Q_0 .
$$
确实此时 $\operatorname{curl}Q_0$ 为对称无迹，仍无散度。前一性质由用 $\epsilon_{iab}$ 对偶反对称部分只给散度得到。作两次旋度时，直接交换导数，
$$
    (\operatorname{curl}^2 Q_0)_{ia}
       =\sum_j [B_j,B_i]\,(Q_0)_{ja}
                          -\sum_j B_j^2 (Q_0)_{ia}.
$$
交换子在两个转动指标上分别给 $-2(Q_0)_{ia}$、$-(Q_0)_{ia}$，旋转平方和为 $-6$，如所需。

## 逆的公式

令
$$
 \begin{aligned}
          v_* &=i v+(2C-iC^2)R_4^1 v,\\
      \boxed{\ X\ }&=\frac{1}{2i} I f+G v_*+(S+i) R_4^2 Q_0 .       \tag{2}
 \end{aligned}
$$
由 $C^2 v=\nabla\operatorname{div}v-\mathcal C v$，$\operatorname{div}Cv=0$，有
$(C/2-i)v_*=v$。第三项是 $S-i$ 在无散度部分的右逆。于是按[相对微分 (2)](twist.md#相对二形式)
$$
                  \operatorname{Sym}(Y-d_H X)=0.
$$
把剩余量写为 $\sum_j\epsilon_{iaj} z_j$。同一相对微分给 $(2i-C)z=d_H Y$，而
$$
     (2i-C)^{-1}=-(C+2i)
             (1-\tfrac14\nabla\operatorname{div})R_4^1 .
$$
这是因为 $(C^2+4)(1-\nabla\operatorname{div}/4)=4-\mathcal C$。用[径向逆 (4)–(6)](radialkernel.md#两个积分式)的有限阶估计即可得 (1)。

在截断时，先将公式中的每个积分改写为[具有有限角次数的核 (1)](radialkernel.md#系数和核)。特别 $R_4^2$ 必须先用无散度的 (6) 变换，再截断。这个变换后的表达式在任意光滑对称无迹输入上也收敛且有界，并不要求截断后给出的 $Q_0$ 仍精确无散度。逐项换成有限截断，对 (2) 用三角不等式，得所述的指数余项。任一固定阶所需的额外输入导数可有共同的阶数上界，因为对积分求保球导数，远核可任意多次转到角及径向系数上，近核任意次微分可同阶转到输入上。

## 只测球外

对任意支在单位闭球内的等变张量 $A$，若 $\operatorname{div} A=0$ 且 $A$ 对称无迹，则其[球外单点 (4)](../rayleigh/cartan.md#球外点态的记号) $T A$ 在整个开外球为零。用双曲面空间坐标 $y$，$K$ 等变迫使
$$
          (T A)_{ij}(y)=g(|y|)(n_i n_j-\delta_{ij}/3),
                           \qquad n=y/|y| .
$$
因 $B_i=-\sqrt{1+|y|^2}\partial_i$ 在 $T$ 上作用，普通散度为零给 $g'=-3g/|y|$。在原点光滑，故 $g=0$。这说明 (2) 末项在整个开外球没有读数。用有限截断时，该结论变为任一外球紧集上的指数小量。确实截断后的误差在球内保球作用的 $L^p$ 近似中指数小，点与单位闭球有固定余隙时，点态代表及其任意固定阶导数都可取有限对偶矩。再将横向导数转给球外点态即可。这个估计不要求截断的误差在靠近赤道时有同样的常数。

在真实读数上，(2) 第一项与第二项只含标量、向量的快速核。第三项的尾连体积至多为常数。一枚横向导数穿过 $U_{ka_r}$ 时要付 $e^r$，因此 (1) 本身不保证这部分还有一致 $L^p$ 界。上述球外消去也未排除在最后次数零出现一个球外常数。对[标量后继中的特殊输入](scalar.md#二次右逆的这一部分)可以单用该处公式代替 (2) 中解对称部分的一步，反对称余项仍统一用本节之前的 $(2i-C)^{-1}$。
