# 定层任意趋零振幅的长波压强

**研究推导，待复核。** 在[定层恒源的参数](origin.md#结论)中取无磁源右侧真空。$F$ 为任意固定实紧支光滑向量窗，$F_L$ 取各边中点的 $F(x/L)$。令 $s_L\ne0$ 趋零。则
$$
    \boxed{\qquad
       \lim_{L\to\infty}\frac1{s_L^2 L^3}
                        \log\mathbb E \exp\{s_L(F_L,X)\}
                  =\frac12 c U_{t+}\|\Pi_T F\|_2^2.
    \qquad}                                                         \tag{1}
$$
对任意零磁源周期聚点，右边是上界，换成左侧真空的系数则是下界。$U_{t-}=U_{t+}$ 时均为等号。这里先取无限体积真空，未称原环面中边长级的读数也满足 (1)。

## 整数增幅

对任意有限实表 $v$ 写 $M(v)=\log\mathbb E\exp(v,X)$。在[双副本 (3)](../gauge/duplicate.md#扇区与源)取 $q=r=0$，全部虚源为零，就有
$$
      M(u+v)+M(u-v)-2M(u)\ge2M(v),\qquad
                      M(kv)\ge k^2M(v)\quad(k\in\mathbb N).
                                                                    \tag{2}
$$
后式由前式的整数二阶差分得到。这两式在有限环面、无限体积及连续真空都成立。由反号对称，$M$ 偶且凸，故沿任一射线不减。于是每个 $r>0$，$0<|s|<r$ 都有
$$
      \frac{M(sv)}{s^2}
            \le \left(\frac{r}{|s|\lfloor r/|s|\rfloor}\right)^2
                                               \frac{M(rv)}{r^2}.   \tag{3}
$$
只需固定 $r$ 后送 $s\to0$。这个比较允许 $v$、底下的真空和体积随 $s$ 同时变动。

## 证明和中偏差

对 $v=F_L$ 用 (3)，以[定层长波压强 (2)](../insertion/induction.md#结论)控制固定振幅 $r$，便得
$$
 \limsup_L\frac{M(s_L F_L)}{s_L^2 L^3}
        \le \frac1{r^2}\inf_{\phi\in C_c^\infty}
                    \int_{\mathbb R^3} p_t(r(F+\nabla\phi)) .
$$
先固定 $\phi$，用[零点二次式 (1)](origin.md#结论)送 $r\downarrow0$，再取梯度闭包即得上界。反向在右侧真空直接用[方差下界 (4)](../gauge/duplicate.md#扇区与源)和[长波二点](../current/zone.md#结论)。对任意周期聚点，在每个固定 $L$ 用[质量序](../gauge/order.md#有限环面)从较小质量逼近到左侧真空，再送 $L\to\infty$。

若 $s_L^2 L^3\to\infty$，在 (1) 成立时对任何固定有限组窗，将
$((F_{j,L},X)/(s_L L^3))_j$
按速度 $s_L^2 L^3$ 读取，得高斯型大偏差，率函数是
$\frac12 c U_{t+}\|\Pi_T\sum_j v_j F_j\|_2^2$
作为 $v$ 的函数的凸共轭。确实对数矩母函数由 (1) 给出，对每个 $v$ 有限可微，指数紧性由 Maxwell 界。也可用实倾斜到给定均值再由双向差商集中，退化方向由任意实倍指数 Markov 处理。
