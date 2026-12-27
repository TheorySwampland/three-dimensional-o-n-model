# 有限圆盘上的临界 Hardy 估计与条件高斯的例外概率

**研究推导，待复核。** 量化[真面条件高斯](../positive/mirror.md)中识别单个投影的步骤。只假定差的矩母函数在给定半径内接近高斯，未要求给定资料后的单份均值很小。用于[首达当前图的标量密度](likelihood.md)时，允许同点费用比常数多一个趋于无穷的因子。

## 差的假设

给定随机概率律 $\pi$，$U,U'$ 为其两份条件独立样本，$D=U-U'$。设 $U$ 有界，界可随试验变化。取 $T\ge 4$，$0\le C\le C_0$，并假设
$$
      0\le E e^{\mathrm i tD}\le C_1 e^{-C t^2},\qquad
      E e^{tD}\le C_1 e^{C t^2}\qquad(|t|\le T,\ t\in\mathbb R).
                                                                    \tag{1}
$$
令 $J=\log T$，$\pi^\circ$ 为将 $\pi$ 减去其均值的律，$d_{\rm BL}$ 用模和 Lipschitz 常数均不超过一的函数测试。对任意固定 $\epsilon>0$ 和整数 $m\ge1$，有
$$
 \boxed{\quad
 \Pr\left\{ d_{\rm BL}(\pi^\circ,\mathcal N(0,C))
       +\sum_{j=1}^m
       \left|\pi^\circ(x^j)-\mathcal N(0,C)(x^j)\right|>\epsilon\right\}
                  \lesssim_{\epsilon,m,C_0,C_1} J^{-2}.
        \quad}                                                       \tag{2}
$$
下面不从一阶近似的误差取平方，只用四次及更高次系数的绝对一次矩。

## 扇形的逐档估计

先给一个复分析事实。设 $H$ 偶整，在 $|z|\le T$ 有
$$
      |H(z)|\le C_1 e^{C_0(\Re z)^2},
                \qquad |H(t)|\le C_1\quad(-T\le t\le T).
$$
则存在仅依赖 $C_0$ 的 $C_2<\infty$，使
$$
               \sup_{|z|\le \sqrt J}|H(z)|\le C_2 C_1 .            \tag{3}
$$
写 $w=z^2$，$u(w)=\log|H(\sqrt w)/C_1|$ 是次调和函数。在上半圆盘 $|w|\le L=T^2$，取 $\vartheta=\arg w$，有
$$
            u\le \tfrac12 C_0 |w|(1+\cos\vartheta),\qquad
                      u|_{\mathbb R}\le0 .
$$
首先在 $|w|\le L/2$ 有 $u\le k_0\Im w$，可取 $k_0\ge1$。这是因为外圆弧的调和测度在半径 $L/2$ 内至多为 $C(\Im w)/L$。缩至单位半圆盘后，对边界值一的弧用正弦级数
$\frac4\pi\sum_{n\ {\rm 奇}}\rho^n\sin(n\vartheta)/n$，以 $|\sin(n\vartheta)|\le n\sin\vartheta$ 即得。

若已有 $u\le k\Im w$ 于半径 $L_*$，$k\le k_0$，则有
$$
              u\le (k/2)\Im w\qquad
                    (|w|\le L_* e^{-A/k})                         \tag{4}
$$
其中 $A$ 固定充分大。事实上取 $\delta=c k\le\pi/4$，$c>0$ 固定充分小。靠负实轴的角宽 $\delta$ 内，原始界已给 $u\le(k/4)\Im w$。在余下扇形 $0\le\vartheta\le\pi-\delta$ 中减去 $(k/4)\Im w$，只须在外弧付 $kL_*$。将 $w/L_*$ 作 $\alpha=\pi/(\pi-\delta)$ 次幂后用同一调和测度界，半径不超过 $L_*/2$ 时费用至多
$$
         C k L_*(|w|/L_*)^\alpha \sin(\alpha\vartheta)
                  \le C' k (|w|/L_*)^{\alpha-1}\Im w .
$$
末步由 $\sin(\alpha\vartheta)\le\alpha\sin\vartheta$。因 $\alpha-1\gtrsim k$，取 $A$ 足够大就再付 $(k/4)\Im w$，证明 (4)。

依次取 $k_j=2^{-j}k_0$，半径为
$(L/2)\exp[-A(1/k_j-1/k_0)]$。在 $T$ 充分大时可停于 $k_j\asymp 1/J$ 且剩余半径至少 $T$，只须令 $1/k_j$ 在 $J/(4A)$ 至 $J/(2A)$ 之间。故在 $|w|\le J$ 内有 $u\lesssim1$。下半平面同理，余下有界 $T$ 直接用原始界。这证明 (3)。

## 高于二次的系数

在给定 $\pi$ 后展开
$$
       H_\pi(z)=e^{Cz^2}\iint e^{\mathrm i z(x-x')}\,
                         d\pi(x)d\pi(x')=1+\sum_{j\ge1}b_j z^{2j}.
$$
对任意由 $\pi$ 确定的事件 $E$，$H(z)=\mathbb E[\mathbf1_E H_\pi(z)]$ 满足 (3) 的假设。确实实轴是条件特征函数的模平方乘非负因子，用 (1) 第一项即可。复圆盘内先取绝对值，用 (1) 第二项。对 $b_j$ 的正负部分分别选事件后，以 Cauchy 估计得
$$
                 \boxed{\qquad \mathbb E|b_j|\le 2 C_2 C_1 J^{-j}
                                              \qquad(j\ge1).\qquad} \tag{5}
$$
系数是实数。

说明为何只须 $j\ge2$。给定任一串确定的律与 $0\le C\le C_0$，若所有固定 $j\ge2$ 的系数趋零，则 (2) 事件内的差必趋零。事实上写 $v=\pi^\circ(x^2)$，有
$$
         b_1=C-v,\qquad
         b_2=\frac1{24}(\pi*\check\pi)(x^4)-Cv+C^2/2 ,
$$
$\check\pi$ 是反号律。因四阶矩至少为 $4v^2$，故 $v$ 有界。沿子列使 $C,b_1$ 及中心律收敛。由系数逐阶读取，差律的所有偶矩有界，用条件 Jensen 得中心律的所有偶矩有界，所以极限保留每一阶矩。差的极限特征函数为
$$
                         e^{-C t^2}(1+b_1 t^2).
$$
这也可由偶矩 Taylor 余项看出，余项用下一偶矩除以相应阶乘，按上式在每个固定 $t$ 都趋零。为免混淆，这里 $C,b_1$ 取相应极限值。若 $C=0$，有界性给 $b_1=0$。若 $C>0$，特征函数是模平方，故 $b_1\ge0$；反演到实轴所得密度是 $\mathcal N(0,2C)$ 的密度乘
$$
               1+\frac{b_1}{2C}-\frac{b_1 x^2}{4C^2}.
$$
其非负性迫使 $b_1=0$。于是两份独立样本之差为高斯，按[高斯差的分解](../positive/mirror.md#一对条件独立样本)，单份中心律就是 $\mathcal N(0,C)$。

所以对给定的 $\epsilon,m,C_0$ 存在固定的 $k\ge2,\delta>0$，(2) 的事件蕴含 $\max_{2\le j\le k}|b_j|\ge\delta$，否则可造出上一段的反例列。对 (5) 用有限并集即证 (2)。

## 端点真面上的使用

回到[真面条件律](../positive/mirror.md#给定截至一张平面的真自旋)的三维最近邻零场球面，固定有限 $N\ge3$，偶周期磁化率端点的周期热力学极限。设 $U=X_R(f)$ 在开正侧，取一根颜色的固定实光滑紧支窗，$\pi$ 是给出真面自旋后的条件律，$U'$ 用反射窗。以包含两窗的固定盒中[主磁窗](../forecast/spaced.md#结论)的四阶亏损记为 $\eta^4$，令 $J_R=\log(1/\eta)$。假设 W 并取宽纪录，故 $\eta\to0$。

[有号累积量界 (1)](../continuation/response/ising.md#单层与实场)用于 $D=U-U'$，给
$$
       \log\mathbb E e^{zD}=C_R z^2+O(1)\qquad(|z|\le c/\eta),
            \qquad C_R=G_R(f,f)-G_R(f,\theta f).
$$
确实主特征向量逐项与 $R^{-3/2}$ 可比，故 $D$ 的标记模比有界，四阶起按几何级数求和，奇阶为零。幂级数先在零附近成立，其指数通过解析唯一性给出所用圆盘内的配分。这样 (1) 可用 $T=c/\eta$，(2) 的费用为 $O_\epsilon(J_R^{-2})$。取有限个方向、有限个固定频率的条件特征函数，各项相对均值及 $C_R$ 的高斯值的固定误差也有相同的例外概率。

因此[首根的反射能量 (1)](likelihood.md#两个方向的首达)中的 $\gamma_R\le C$ 可放宽为
$$
                        \gamma_R\le o(J_R^2)                       \tag{6}
$$
右侧为任意预定的小量倍数。对一个固定条件误差门槛，用[首尾同点 (3)](likelihood.md#当前图的标量密度)和 Cauchy 将原图上的例外概率转到所限报告的当前图混合边缘，费用至多为 $o(J_R)\,O_\epsilon(1/J_R)=o(1)$。在剩余部分用门槛本身，再令门槛趋零，便能按原证明撤去真面后的高斯噪声。这里先用真实的 $C_R$，最后才取其极限，不要求二点收敛有指定速度。
