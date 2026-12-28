# 正剂量无质量时的三半次幂下盖

**研究推导，待复核。** 在[任一临界聚点的实际升温](../dose/whole.md#共同极限)取 $t>0$，设[质量系数](../dose/mass.md#结论) $M_Q=0$。磁场、流及热单位采用[短距消去](transfer.md#结论)的约定。

## 结论

对每个 $\epsilon>0$ 有
$$
           \boxed{\qquad
              G_t(R)\ge c_{\epsilon,t}R^{-3/2-\epsilon}
                                     \qquad (R\ge1).
           \qquad}                                                  \tag{1}
$$
对固定 $Q$ 可在任意正紧剂量段共用常数。[局部中性词 (1)](local.md#结论)对全部 $R$ 成立，且适用于任意有限外腿。若 $G_t(c_1R)/G_t(c_2R)$ 有固定上界，$[c_1,c_2]$ 含一及外形状的所有互距，则由[外词分母 (5)](budget.md#固定外词的分母)还可直接写为
$$
          0\le\frac{\operatorname{Cov}_t(A_R,F_X)}{G_t(R)^{k/2}}
                \le C R^{-3+\epsilon}\prod_i d_i^{-\Delta},
                    \qquad \min_i d_i\ge R^{-D}.                    \tag{2}
$$
$k$ 为外腿数。这里不假定下一次放大得到唯一磁场。

## 从两个偶极到实际角流

用[两远腿的定向数不等式 (2)](../../../../particle-vortex-duality/work/crossover/half.md#两枚远腿对任一中性局部词的正弦)，这里只取四个互异点。写 $G=G_t$，$C_{x-y}$、$S_{x-y}$ 为 $Z_t(x)\bar Z_t(y)$ 的实部和虚部。则
$$
 \begin{aligned}
     E&=\operatorname{Cov}_t(C_{x-y},C_{u-v}),&
     I&=U_t(S_{x-y}S_{u-v}),\\
     H&=G(x-u)G(y-v)+G(x-v)G(y-u),&
                        4|I|^3&\le E H^2 .                        \tag{3}
 \end{aligned}
$$
所引证明只用有限图双定向数及 Hölder，两侧在每个标号上次数相同，故把每腿按临界单位除后，取同一 $Q$ 上的当温分离极限即可。

取 $x=0,\ y=Re_1$，$R/3\le |z|\le R/2$。在 $z$ 处按[实际流的磁替换 (4)](transfer.md#结论)，令 $h=R^{-a}$，$0<a<1$。所用每对局部腿 $u,v$ 互距至少 $c_A h$，到各远端的距离至少 $R/4$。由[局部中性词 (1)](local.md#结论)取 $D=2$，再用二点单调性，对任意 $\delta>0$，
$$
       E\le C G(R)R^{-3+\delta}h^{-2\Delta},\qquad
       H\le 2G(R/4)^2 .
$$
在 (3) 中代入，按流包的总变差 $C_Ah^{2\Delta-2}$ 积分。实际流在内部反射下为奇，故只用上述正弦。替换误差对所有这些 $R,z$ 统一，得
$$
 \left|U_t(S_{x-y}j_i(z))\right|
       \le C G(R)^{1/3}G(R/4)^{4/3}
                    R^{-1+\delta/3}h^{-2+4\Delta/3}+ C_A h^A .    \tag{4}
$$
系数 $A$ 先指要求的精度，在给定 $\delta,a$ 后可任意提高。

取光滑截断 $\chi(z/R)$，在内球为一，外球外为零，梯度支在所论球壳。按[实际单位荷 Ward](../dose/whole.md#共同极限)，
$$
       \left|\int U_t(S_{x-y}j(z))\cdot\nabla_z\chi(z/R)\,d^3z\right|
                    =G(R).
$$
这也由有限格在 $x,y$ 两端角换元再取互离极限得到。将 (4) 积分，余项至多 $C_A R^{2-aA}$。选 $aA>5$，按[质量下盖](../dose/mass.md#结论) $G(R)\gtrsim R^{-2}$ 吸收。

## 无需挑选倍率的递推

保留积分中的 $G(R/4)$，把得到的不等式取四分之三次幂，即
$$
      G(R/4)\ \ge\ c R^{-b}G(R)^{1/2},
              \qquad b=\tfrac34+\tfrac\delta4+a(3/2-\Delta).
$$
对每个足够大的 $r$，依次用 $R=4^j r$，$j=1,\ldots,N$。得
$$
       G(r)\ \ge\
       \prod_{j=1}^N \big[c(4^j r)^{-b}\big]^{2^{1-j}}\,
                                G(4^N r)^{2^{-N}} .
$$
末项由二次幂下盖和临界上盖趋于一。两几何和 $\sum_j 2^{1-j}=2$、$\sum_j j2^{1-j}=4$，故 $G(r)\ge c' r^{-2b}$。先取 $\delta,a$ 充分小便得 (1)。有界段用二点严格正和连续性。正紧段的一致性也可直接由[齐次伸缩](../dose/whole.md#缩放和临界处的区分)换算。
