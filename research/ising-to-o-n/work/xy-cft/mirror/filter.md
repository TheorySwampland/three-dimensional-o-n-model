# 一次谱滤波撤去两边原图，固定改柱后的传播速度

**格点推导，待复核。** 在[改柱背景实时间锥](passage.md)的三维临界自由 XY 上。以下不需按目标精度缩小支撑和时间。并允许每步改变量 $M$ 达到 $R^\eta$ 的小固定倍数。

## 结论

固定 $u>0$ 及 $0<\alpha<1/2$，在[四元谱逼近](passage.md#一枚多项式的额外变量)中取
$$
                   \max(2\eta,1/2+\alpha)<\nu<1 .
$$
存在 $\epsilon,\delta,c_0,c>0$。在 $Q_{\epsilon R}$ 的空间方窗中任意改弱横边及竖边，每步绝对强度变化和 $M\le c_0 R^\eta$。在同一小窗取任意量子收缩 $W$，在空间 $Q_R^c$ 及任意辅助上取联合量子收缩 $Y$。对改动背景的真实正转移 $C$，$Q_v=\mathbf1_{C\ge e^{-v}}$ 和 $D_C=h(-\log C)$ 按该文取值。则
$$
  \boxed{\qquad
    \sup_{|t|\le\delta R}
    \|Q_{u/R}[e^{itD_C} W e^{-itD_C},Y]Q_{u/R}\|
                         \le K e^{-c R^\alpha}.
          \qquad}                                                  \tag{1}
$$
允许任意固定阶时间导数。$W$ 可另有独立辅助，维数至多 $e^{c' R}$，$c'$ 足够小。$\epsilon,\delta$ 可独立于 $u$，$c_0$ 可依赖 $u$。特别是 $M=o(R^\eta)$ 时，这些传播常数对所有固定物理能带有效。没有从这里推出整个正谱的传播。

## 在两端任添改柱步

记 $b=L-N$，$Z(t)=[e^{itD_C}Y e^{-itD_C},W]$。由[四份外能量和一份中间能量](passage.md#四份外能量与一份中间能量)，对 $0\le k,l\le m$ 整数，都有
$$
       \|A^b C^{N+k} Z(t) C^{N+l} A^b\|
                                     \le K e^{-c R^\nu}.           \tag{2}
$$
确实在[整段消去](quantum.md#参数与消去)的两段中分别增 $k,l$，在最外面另补 $A^k,A^l$。在额外变量的正幂中继续增同类留白即可。负实部余白估计只会改善；在几何中只需将常数 $B$ 再放大固定数。两侧虚时间在 $A$ 的正谱上撤去。

设 $c_* =\langle\Omega_A,\Omega_C\rangle$，$J=c_*^{-1} C^N A^b$。由[相对交织 (2)](relative.md#结论)与[酉下的热时间](transport.md#结论)有
$$
        \|J-C^{N+b} U\|\le K M R^{-\eta} e^{K M^2 R^{-2\eta}},
        \qquad \|J\|\le K .
$$
(2) 除以 $c_*^2$ 后的误差仍为伸缩指数 $\nu$，因 $c_*^{-2}\le e^{K M^2}$ 且 $2\eta<\nu$。对 $v=u+1$ 固定，记 $Q=Q_{v/R}$。$Q J$ 映到 $Q\mathcal H$ 上有一致有界右逆。因为 $Q C^{N+b}U$ 已有右逆 $U^* C^{-N-b}Q$，范数至多 $e^{v L/R}$，选 $c_0$ 充分小即由逆元级数得到。这个比较没有把 $Q$ 和 $A$ 对换。

## 多项式分开两条能带

存在一元实多项式 $g$，次数 $O(R^{1/2+\alpha})$，幂基系数和至多 $e^{K R^{1/2+\alpha}}$，$0\le g\le1$ 于 $[0,1]$，并且
$$
    \begin{split}
       1-g(x)&\le K e^{-c R^\alpha} &&(e^{-u/R}\le x\le1),\\
          g(x)&\le K e^{-c R^\alpha} &&(0\le x\le e^{-v/R}).
    \end{split}                                                     \tag{3}
$$
取 $x=\cos\theta$，在周期圆上两端角为 $a=\arccos(e^{-u/R})$ 和 $a'=\arccos(e^{-v/R})$，差至少 $c_u/\sqrt R$。将区间 $|\theta|\le(a+a')/2$ 的指标与下式归一到积分一的核卷积，
$$
   \left|\frac{\sin(D\theta/2)}{D\sin(\theta/2)}\right|^{2k},
      \qquad D=\lceil K_u\sqrt R\rceil,\qquad k=\lceil R^\alpha\rceil .
$$
$K_u$ 取大使 $|\theta|\ge(a'-a)/2$ 时括号绝对值不超过 $1/2$。在 $|\theta|\le1/(D\sqrt k)$ 时核有固定正下界。故归一化尾为 $O(e^{-c k})$。偶卷积是次数至多 $k(D-1)$ 的余弦和，改写成 Chebyshev 多项式即给 (3) 及系数和。

## 从右逆读出低带

记 $G=g(C)$。由 (2) 的加步版本，$\|J^* G Z(t) G J\|\le K e^{-c R^\nu}$。这里次数 $o(m)$，系数代价 $e^{o(R^\nu)}$。因 $\|(1-Q)G\|\le K e^{-cR^\alpha}$ 而 $\|Z(t)\|\le2$，可在两份 $G$ 的外侧补上 $Q$，得
$$
             \|(QJ)^* G Z(t) G (QJ)\|\le K e^{-c R^\alpha}.
$$
两边乘有界右逆和伴随，得同样精度的 $Q G Z(t) G Q$ 界。压到 $Q_{u/R}$ 后，(3) 的另一端允许换去 $G$。由于 $Q_{u/R}$ 与 $e^{itD_C}$ 可交换，变换时间符号后即得 (1)。

对第 $j$ 阶时间导数可保留一半时间窗，以 $e^{-c R^\alpha/(2j+2)}$ 为步长作 $j$ 阶差分，节点误差仍为伸缩指数，差分余项由 $D_C$ 一致有界亦为伸缩指数。此法不要求 $c_0,\delta$ 随所求精度减少。
