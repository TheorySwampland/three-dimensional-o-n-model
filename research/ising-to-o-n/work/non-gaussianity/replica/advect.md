# 删圈时同时增加终端权

**有限图推导，待复核。** 取任一有限连通零场铁磁 XY 图，实际平方半径为正。用[一访映射](../slow/circuit.md#非线性映射)
$$
      V_q(f,g)=\langle z_f\bar z_g\rangle_q,\qquad
      P_i(f)=V_q(i,f),\quad
      B_i(f,g)=\tfrac12\langle z_i^2\bar z_f\bar z_g\rangle_q,
      \quad T_i(f)=B_i(f,f)/P_i(f).
$$
后三个量随当前图 $q$ 改变。所有端权均非负。给定有界非负逐点速率 $v_i(t)$，分段连续即可。按[实际时间的删圈](../traceaxis/active.md#时间衰减)从 $a$ 出发，在当前图以强度 $v_i(t)\,d\mu^q_{ii}$ 抽取根闭迹，将 $q$ 换成 $q-T^\gamma$。每次只扣实际时间，跳间 $q$ 不变。

## 随当前图运动的窗

给定 $f_0\ne0$，在两次跳跃之间解方程，跳处保持 $f_t$ 连续，
$$
                  \dot f_{t,i}=\tfrac12 v_i(t) T_i(f_t).
                                                                    \tag{1}
$$
方程只依赖当前图及当前窗。有限时间中总强度有确定上界，每次扣量后全体半径几乎必然仍正。由[一访型的矩阵上界](../traceaxis/active.md#一访的矩阵)，有 $0\le T_i(f)\le P_i(f)$，而 $P_i(f)$ 随 $q$ 减小不增。故解在任意有界时间段有确定性上界，存在且唯一。保持初值之间的逐点偏序，因为各 $T_i$ 序保持。

若另有一枚非零初窗 $g_0$，在同一图轨迹上解出 $g_t$。则

* $V_{q_t}(f_t,f_t)$ 为鞅。
* $V_{q_t}(f_t,g_t)$ 及 $V_{q_t}(f_t,w)$ 为上鞅，$w$ 可为任意固定非负窗。
* $X_i=\sqrt2\Re z_i$。对任意整数 $k\ge1$，$\langle X_{f_t}^{2k}\rangle_{q_t}$ 为次鞅。故 $\langle e^{uX_{f_t}}\rangle_{q_t}$ 对每个固定实 $u$ 也是次鞅。

这里的鞅都是对删圈记录而言。窗的高度在各图之间可以很不均匀，第一项给的是磁二次型的平均守恒。

## 二点的漂移

对不动的窗 $f,g$，删圈漂移为 $-\sum_i v_i B_i(f,g)$。这由[一访和删圈等式](../traceaxis/active.md#时间衰减)直接得出。两个窗同时按 (1) 运动时，漂移改为
$$
   \tfrac12\sum_i v_i P_i(f)P_i(g)\,
       B_i\left(\frac{f}{P_i(f)}-\frac{g}{P_i(g)},
                 \frac{f}{P_i(f)}-\frac{g}{P_i(g)}\right)\le0 .
                                                                    \tag{2}
$$
括号内的向量在 $\ker P_i$ 上，其上的一访型半负。两窗相同就有零漂移。固定一窗 $w$ 时，可将另一窗的漂移写为
$$
             -\tfrac12\sum_i v_i P_i(f)\,(DT(f)w)_i\le0,           \tag{3}
$$
因为 $(DT(f)w)_i=2 B_i(f,w)/P_i(f)-T_i(f)P_i(w)/P_i(f)$ 非负。所有过程在有界时间段有界。

## 高阶矩的次鞅

记 $Z_q(s;f)=\langle e^{s(z_f+\bar z_f)}\rangle_q$，以下均取当前的 $q,f$。在当前图上定义
$$
 \begin{aligned}
    U_i(s)&=\int Z_{q-T^\gamma}(s;f)\,d\mu^q_{i,f}(\gamma)
                      =s^{-1}\langle z_i e^{s(z_f+\bar z_f)}\rangle_q,\\
    W_i(s)&=\int T_i^\gamma Z_{q-T^\gamma}(s;f)\,d\mu^q_{f,f}(\gamma)
                      =s^{-2}\langle z_i^2 e^{s(z_f+\bar z_f)}\rangle_q.
 \end{aligned}                                                       \tag{4}
$$
第一行按 $z_i$ 所连的普通桥展开。第二行在 $i$ 切成两条同根普通桥，右边两枚 $z_i$ 同号，各接一枚负窗端，次数因子与指数展开的阶乘抵消。取 $s=0$ 时按连续延拓，恰有 $U_i(0)=P_i(f)$、$W_i(0)=B_i(f,f)$。

在 $Z_q$ 的第 $s^{2j}$ 项有 $j$ 条同端窗桥并带 $1/j!$。以删圈生成元作用，就是选一条桥乘 $-\sum_i v_i T_i^\gamma$，故删圈漂移为 $-s^2\sum_i v_i W_i(s)$。另有 $\partial_{f_i}Z_q=2s^2 U_i(s)$，所以 (1) 下总漂移为
$$
                 s^2\sum_i v_i\big[T_i(f)U_i(s)-W_i(s)\big].
                                                                    \tag{5}
$$
由[相邻同号插入的交错](../../large-charge/uniformtilt.md#保留两侧的交错)，对每个 $j\ge0$，
$$
             [s^{2j}]\,\frac{W_i(s)}{W_i(0)}
                \le [s^{2j}]\,\frac{U_i(s)}{U_i(0)} .
$$
具体在稳定多项式逼近上，从一枚 $z_i$ 再添一枚 $z_i$。去掉原点幂并在零归一后，第二份多项式中 $(1+\lambda_l s^2)$ 的参数按降序逐个不超过第一份的参数，故逐阶系数也不超过。实际半径吸收到边和窗即可，固定插入的显式半径在归一时消去。放开逼近得该不等式。于是 (5) 的各阶系数非负，$s^2$ 系数为零。以 $s=u/\sqrt2$ 读出所述实色结论。

## 与固定势的比较

令 $U_i=\int_0^t v_i(l)\,dl$。由 (3) 和删圈公式，
$$
   \boxed{\quad
      \int e^{-T^\gamma(U)}\,d\mu^a_{w,f_0}(\gamma)
                    +\mathbb E V_{q_t}(w,f_t-f_0)
                             \le V_a(w,f_0).
        \quad}                                                       \tag{6}
$$
因此即使 $V_a(w,f_0)$ 很小，也可用实际新增的终端权下控势的损失。若 $f$ 本身是整张初图上的一访本征向量，仍不能据此把运动中的 $T_i(f_t)$ 直接换成初始本征值乘 $f_{t,i}$。此外 (1) 只在本次加势的地方增加权，未给出低侧真终点的直接放大。
