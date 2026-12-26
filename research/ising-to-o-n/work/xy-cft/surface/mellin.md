# 法向增量经平面磁迹预测的精确频谱

**研究推导，待复核。** 取[双曲分解](hyperbolic.md)的非高斯尺度协变自由 XY 极限，假设[球面单腿取等](schur.md#两个单腿对角项)。只用这一种额外输入，不需要柱曲率或其它磁词的伸缩谱。与[单个增量的正比例](../locality/fraction.md)相比，这里求得不同法向高度之间的全部二阶极限，且能把[全阶递推](plane.md)所需的无损条件换成一个局部增量的等号。

## 结论

记 $a=2-2\Delta$，$X_t(f)$ 为法向高度 $t$ 处以实平面光滑紧支窗 $f$ 涂抹的第一分量真磁迹，$Y_t(f)=X_t(f)-X_0(f)$。$P_j$ 是到平面次数至多 $j$ 磁迹词的投影，$j=3,\infty$，$P_\infty$ 即给定完整平面磁迹的条件期望。用[双曲谱 (1)](hyperbolic.md#三个子空间)的 $w,b_j$。对任意 $b,c>0$，
$$
 \boxed{\quad
 \begin{aligned}
 &\lim_{t\downarrow0} t^{-a}
       E[(P_jY_{bt}(f))(P_jY_{ct}(g))] \\
 &\qquad =2\pi (bc)^{a/2}\langle f,g\rangle_{L^2(\mathbb R^2)}
       \int_0^\infty \frac{b_j(\lambda)w(\lambda)}{\lambda^2}
                    \cos(\lambda\log(b/c))\,d\lambda .
 \end{aligned}\quad}                                                  \tag{1}
$$
换成两端分别置于相反方向的真实增量 $E[Y_{-bt}(f)Y_{ct}(g)]$，右边把 $b_j$ 换成一。因此沿对数高度作余弦反演可测得全部预测率 $b_j$。特别在 $b=c=1$ 时
$$
             0<2\pi\int \frac{b_3w}{\lambda^2}
               \le 2\pi\int\frac{b_\infty w}{\lambda^2}
               \le \frac{2\pi}{a}(2-2^a).
$$
最后的等号等价于平面预测数 $\delta=0$。全部比较均对应反射内积，不能把上界当成增量在真概率空间中的自身方差。

更一般地，任取互异正数 $c_l$ 及不全为零的实窗 $f_l$，令
$$
             Z_t=\sum_l Y_{c_l t}(f_l),\qquad
             Z_t^- =\sum_l Y_{-c_l t}(f_l).
$$
三次平面磁迹总能预测到正比例。若对其中**任一**这样的固定组合，
$$
            \liminf_{t\downarrow0} t^{-a}
               \big(E[Z_t^- Z_t]-E[(P_\infty Z_t)^2]\big)=0 ,          \tag{2}
$$
则得全磁场共形协变。可以限制 $f_l$ 全部落在一片任意小的固定开集内。若只给该片的磁迹仍能达到 (2)，也足够，因为扩大记录只会减小非负亏损。

## 从双曲面转回法向高度

在平面反射正空间中，$P_j[X_t(f)]$ 即普通真场中的平面多项式预测，因与平面读数的配对不变。一次投影给出的 $\|P_1Y_t(f)\|_2=O_f(t^a)$，见[线性卷积](../locality/fraction.md#上界和线性部分)。剩下的单点部分为
$$
          (bt)^{-\Delta} P_j r_{(bt,x)}.
$$
先在每个固定正 $t$ 上用球函数公式，写 $z=y-x$，得到余量在 (1) 左侧的配对为
$$
 t^{-a}(bc t^2)^{-\Delta}\int_{\mathbb R^2}\!
     \left(\int f(x)g(x+z)\,d^2x\right)
     \left(\int \varphi_\lambda(d) b_j(\lambda)w(\lambda)\,d\lambda\right)d^2z ,
 \qquad \cosh d=\frac{b^2+c^2+|z/t|^2}{2bc}.
$$
令 $u=|z|/(t\sqrt{bc})$，$d_0=|\log(b/c)|$，则 $u\,du=\sinh d\,dd$。记 $A(v)$ 为 $\int f(x)g(x+v e)\,d^2x$ 对单位圆方向 $e$ 的平均。上式化为
$$
 2\pi(bc)^{a/2}\int_{d_0}^\infty A(t\sqrt{bc}\,u(d))\,
               \left(\int\sin(\lambda d)
                         \frac{b_j(\lambda)w(\lambda)}{\lambda}\,d\lambda\right)dd .
$$
此处不能仅按球函数的绝对值估计无限区间。括号从 $d_0$ 积到 $D$ 的原函数为
$$
      \int(\cos(\lambda d_0)-\cos(\lambda D))
                      \frac{b_j(\lambda)w(\lambda)}{\lambda^2}\,d\lambda .
$$
因 $w/\lambda^2$ 可积，原函数一致有界，且按 Riemann–Lebesgue 引理有极限。先分部积分，再以 $v=t\sqrt{bc}\,u$ 换元，对 $-A'(v)$ 用支配收敛，所得极限就是原函数在无穷的值乘 $A(0)$。这证明 (1)。对反射配对使用同样证明，或直接用[法向二点主项](../locality/normal.md#一对点的积分)，后者给出
$$
           \frac{2\pi}a\big(b^a+c^a-(b+c)^a\big)
                          \langle f,g\rangle .
$$

## 只检测一个有限组合

(2) 的极限为
$$
           2\pi\int_0^\infty \frac{(1-b_\infty(\lambda))w(\lambda)}{\lambda^2}
          \left\|\sum_l c_l^{a/2+i\lambda} f_l\right\|_2^2\,d\lambda .
$$
最后一项除离散集外严格正。可与某一非零 $f_j$ 配对，用互异频率的指数函数线性无关和整函数唯一性。故 (2) 迫使 $b_\infty=1$ 几乎处处，由[双曲谱亏损公式](hyperbolic.md#三个子空间)即得 $\delta=0$。对三次预测的极限，以 $b_3$ 代 $1-b_\infty$，由[三次词的频率可见性](hyperbolic.md#一枚三次词排除任何正测度盲区)严格为正。最后用[单腿分隔与逐腿递推](plane.md#沿一张平面逐腿增加)即可。

此处只求了预测的二阶极限，不断言给定平面后的法向增量有条件高斯律。
