# 由一份互信息取等传递全部内层联合试验

**研究推导，待复核。** 本页是模型无关的比较。适用于[正离曲边区域](arc.md)的内部，也适用于已知极限互信息的其它一对量子系统。只需上层的取等和强实现。内层可有中心，两个内层同时改变，不需要为它们重新作核分解。

## 上层

在空间 $\mathcal H_i$ 上有对易代数 $L_i,R_i$ 和单位向量 $\Omega_i$。联合态 $f_i$ 正规地定义在 $L_i\bar\otimes R_i$ 上，即
$$
        f_i(a\otimes b)=\langle\Omega_i,ab\Omega_i\rangle .
$$
$g_i$ 是两边的边缘乘积。无下标的字母表示极限的同类对象。在某一自由超滤下，有保真空等距 $\mathcal H\to\prod_{\mathscr U}\mathcal H_i$。假设下列两项。

* $L,R$ 各有一族生成酉可由相应 $L_i,R_i$ 的收缩在任一有限向量表上同时强星实现到任意精度。也可直接给出所有有限张量词及其后缀在所用有限表上的实现。
* $D(f_i\Vert g_i)$ 沿此超滤收敛到 $D(f\Vert g)<\infty$。

对有界 $Z_i\in L_i\bar\otimes R_i$，记 $\widehat Z$ 为[两份独立压缩](../action/information.md#双侧联合测试)。即在 $\prod_{\mathscr U}(\mathcal H_i\otimes\mathcal H_i)$ 中压回 $\mathcal H\otimes\mathcal H$。则有
$$
 \boxed{\qquad
   \widehat Z\in L\bar\otimes R
     \quad\Longrightarrow\quad
   \lim_{\mathscr U} f_i(Z_i)=f(\widehat Z).
       \qquad}                                                       \tag{1}
$$
前提可以逐项检验。例如两侧的单次压缩都在 $L,R$ 中时，对任一固定的第二侧向量对取矩阵元，再在第一侧压回去，得到的算子在 $L$ 内。交换两侧即得张量积归属。$g_i(Z_i)$ 的极限由独立真空直接给出。

## 大参数的一阶变分

用[Kosaki 公式 (3)](../action/information.md#相对熵二次式)，写
$$
 \begin{aligned}
   \|X\|_u^2&= f(XX^*)+u g(X^*X),\\
   q_u(X)&=2\operatorname{Re}f(X)-\|X\|_u^2,\qquad
   Q_u=\sup_X q_u(X),\\
   D(f\Vert g)&=\int_0^\infty[Q_u-(1+u)^{-1}]\,du/u .
 \end{aligned}
$$
$Q_{u,i}$ 同理。对 $u>0$ 有
$$
                     \lim_{\mathscr U} Q_{u,i}=Q_u .                 \tag{2}
$$
先在生成酉张成的星代数的有限张量和上测试。用有界强星稠密性及实现假设，得每个 $u$ 的下界。各函数在零与一之间且凸，故在正紧区间上一致等度连续。于是超滤极限也是连续函数，积分在任一正紧区间上可传极限。用被积函数非负扩大区间，上层相对熵的等号排除任何一点的严格大于，得 (2)。同一理由给 $[Q_{u,i}-(1+u)^{-1}]\,du/u$ 在零和无穷两端的一致小尾，沿所定超滤理解。

对任意 $\epsilon>0$，取上述有限张量和 $X$ 使 $q_u(X)\ge Q_u-\epsilon^2$。对复参数 $z$ 用 $q_u(X+zZ)\le Q_u$，得
$$
 \left| f(Z)-f(ZX^*)-u g(X^*Z)\right|\le\epsilon\|Z\|_u,\qquad
                       \|X\|_u\le\sqrt{Q_u}+\epsilon .                \tag{3}
$$
第二式由 $|f(X)|\le\sqrt{Q_u}\|X\|_u$ 即得。故在 $\|Z\|\le1$ 上，
$$
        |f(Z)-u g(X^*Z)|
                 \le\sqrt{Q_u}+\epsilon(1+\sqrt{1+u}).               \tag{4}
$$
按 (2)，取足够精确的有限表实现 $X_i$，同式在第 $i$ 份上成立，$\epsilon$ 可换为 $2\epsilon$，只需在超滤大集合上使用。这里的表同时逼近 $q_u(X)$ 以及独立真空向量 $X(\Omega\otimes\Omega)$。前者只涉及有限张量和、伴随及一次乘积的真空值，故有限个后缀足够；后者可要求误差小于 $\epsilon/(1+u)$。由独立压缩定义，$\lim_{\mathscr U}u g_i(X_i^*Z_i)$ 与 $u g(X^*\widehat Z)$ 的差因而至多 $\epsilon$。先令 $\epsilon\downarrow0$，再令 $u\to\infty$。$Q_u$ 递减且上层熵有限，故 $Q_u\to0$，(4) 给 (1)。

## 一致截断

即使不假设 $f_i$ 受固定倍数的 $g_i$ 支配，对任意**限制代数**上的相同二次式，仍可一致地只测有界球。确实记 $D(f_i\Vert g_i)\le C$。对其中一枚 $Z$，只考虑 $q_{u,i}(Z)\ge0$，则 $\|Z\|_{u,i}\le2$。在限制代数内取
$$
            e=\mathbf1_{\{|Z|>T\}},\qquad
             Z_0=Z(1-e),\qquad Z_1=Ze .
$$
有 $g_i(e)\le4/(uT^2)$，且 $Z_0 Z_1^*=Z_0^*Z_1=0$。由
$|f_i(Ze)|^2\le f_i(ZeZ^*)f_i(e)$ 得
$$
     q_{u,i}(Z)-q_{u,i}(Z_0)=q_{u,i}(Z_1)
                   \le f_i(e)\le\frac{C+\log 2}{\log(uT^2/4)}
                            \qquad(uT^2>4).                          \tag{5}
$$
最后一步是投影二分后的数据处理。$g_i(e)=0$ 时也成立。故固定 $u$ 只损趋零的误差。此估计也可用于任意有限维输出后的联合态和边缘乘积，只需保留共同的熵上界。

## 内层

取 $M_i\subset L_i,N_i\subset R_i$。若每一列 $M_i$ 内收缩压回 $\mathcal H$ 后落入 $M^+\subset L$，对 $N^+\subset R$ 同样成立。另有 $M^-\subset L,N^-\subset R$ 的生成酉能由相应 $M_i,N_i$ 强星实现。记 $I$ 为上述正规联合态对边缘乘积的相对熵，得
$$
 \boxed{\qquad
      I(M^-:N^-)\le\lim_{\mathscr U} I(M_i:N_i)
                                      \le I(M^+:N^+).
       \qquad}                                                       \tag{6}
$$
下界按 (2) 的下界部分。上界由 (5) 在每个 $u$ 取一列一致有界的近极大测试 $Z_i$，用切片知 $\widehat Z\in M^+\bar\otimes N^+$。对 $Z_i$ 及两种平方均有这个归属，故可用 (1)。独立压缩满足
$\widehat{ZZ^*}\ge\widehat Z\widehat Z^*$ 及另一方向的平方不等式，二次式遂由极限的上层内界 $Q_u(f|_{M^+\bar\otimes N^+},g|_{M^+\bar\otimes N^+})$ 控制。令 (5) 的误差趋零后在正紧区间上积分。内层被积函数非负且不超过上层的，由 (2) 后的小尾即得 (6)。

上界还允许用每个 $i$ 各自的保幺正规完全正映射 $\Phi_i,\Psi_i$ 代替子代数包含，只须每列单位球元素的像压回后分别属于 $M^+,N^+$。此时用输出态选 $Z_i$，再对 $(\Phi_i\bar\otimes\Psi_i)(Z_i)$ 作独立压缩。切片仍落在相应代数内，对平方不等式再用一次完全正 Schwarz 即可。小尾由每个 $u$ 的二次式数据处理给出。输出矩阵阶数无需共同上界。这个版本不把单侧弱极限当成同侧乘积的极限。
