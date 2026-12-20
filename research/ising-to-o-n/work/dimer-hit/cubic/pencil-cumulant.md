# 带符号读数的全阶累积量比较

## 定理

给定任意有限零场铁磁单位球面图，$N\ge2$。取 $f_i\ge0$ 及 $h_i\in\mathbb R^N$，满足 $|h_i|\le f_i$。置
$$
                   X_f=\sum_i f_i s_i^1,\qquad
                   Y_h=\sum_i h_i\cdot s_i .
$$
记 $\kappa_j$ 为实累积量。若所有 $h_i$ 落在同一个真线性子空间中，则对每个 $k\ge1$ 都有
$$
 \boxed{\quad
       |\kappa_{2k}(Y_h)|
                   \le (-1)^{k-1}\kappa_{2k}(X_f) .
       \quad}                                                        \tag{1}
$$
尤其适用于任意带符号的单分量窗口。单分量带符号版本也适用于 Ising。对任意满秩向量场，上式右侧乘 $2^{2k-1}$ 后成立。所有奇数阶自动为零。这些估计也传到任意局部弱极限。

## 三元矩阵束

把第一轴记为时间坐标，其余记为空间坐标。记 $s_i=(X_i,V_i)$。用[任意分量球面的锥管稳定逼近](../../continuity/cone-source.md#实铁磁图)，保留齐次化变量 $w$。取严格正的 $f$，另给一组实数 $a_i$ 及实空间向量 $b_i$，满足
$$
                         |a_i|+|b_i|\le f_i .
$$
在每点对时间与空间的多项式变量代入
$$
               x f_i+y a_i,\qquad y b_i .
$$
用 $P(x,y,w)$ 记所得的实齐次多项式。在 $w=1$ 时经常数项归一化，它在复紧集上趋于
$$
        \mathbb E\exp\left[-\mathrm i x X_f
              +y\sum_i(-\mathrm i a_i X_i+b_i\cdot V_i)\right].
$$
每个 $P$ 沿 $(1,0,0)$ 双曲，因为 $f$ 点点严格正。最高齐次项为各单点 Lorentz 二次型幂的乘积，故 $P(1,0,0)\ne0$，且 $P(1,y,0)\ne0$ 于 $|y|<1$。

由 [Lewis、Parrilo 与 Ramana 证明的 Lax 定理](https://arxiv.org/abs/math/0304104)，存在实对称矩阵 $B,C$ 使
$$
              P(x,y,w)=P(1,0,0)\det(xI+yB+wC).
                                                                         \tag{2}
$$
$P(1,y,0)$ 的无零性给 $\|B\|_{\rm op}\le1$。由 $P(0,0,1)$ 趋于非零值或可归一到一，略去开头的逼近后 $C$ 可逆。对不同的测试方向分别应用 (2)，不要求共同的行列式表示。

## 累积量

写 $D=C^{-1}$。对行列式作对数级数，分别从 $P(0,y,1)$ 与 $P(\mathrm i x,0,1)$ 读取 $2k$ 阶累积量，得到
$$
            -(2k-1)!\operatorname{Tr}(DB)^{2k},\qquad
           (-1)^{k-1}(2k-1)!\operatorname{Tr}D^{2k}.
$$
第一项允许复读数。由 Schatten 范数的 Hölder 不等式，
$$
        |\operatorname{Tr}(DB)^{2k}|
         \le\|DB\|_{2k}^{2k}\le\|D\|_{2k}^{2k}=\operatorname{Tr} D^{2k}.
$$
取极限即得 $\sum_i(-\mathrm i a_i X_i+b_i\cdot V_i)$ 的比较。若所有 $h_i$ 落在同一真子空间，转动坐标使其位于空间部分，取 $a=0$ 得 (1)。若有 $f_i=0$，给每个 $f_i$ 加任意小的正数后取极限。

对 Ising 只须时间方向，取 $b=0$ 再把第一读数乘 $\mathrm i$。所需逼近也可从上述锥管构造直接读出，单点取形状参数 $1/2$ 得到 $\cos x$ 的负二次参数 Laguerre 逼近，每条边的微分指数用
$-\partial_i\partial_j=-[(\partial_i+\partial_j)^2-(\partial_i-\partial_j)^2]/4$，按[波算子闭包](../../continuity/cone-heat.md#陈述)保双曲。乘 $\mathrm i$ 不改变偶阶累积量的模。

## 满秩与定量余项

对任意 $h_i=(a_i,b_i)$，记 $A=\sum a_i X_i,\ B_0=\sum b_i\cdot V_i$。对每个实 $\theta$，有
$$
  |\sin\theta|\,|a_i|+|\cos\theta|\,|b_i|\le f_i.
$$
故实三角多项式
$$
            Q(\theta)=\kappa_{2k}(\cos\theta B_0-\mathrm i\sin\theta A)
$$
的绝对值不超过 (1) 的右侧。这里 $Q$ 实且偶，因为反射全部第一坐标使 $A$ 变号而 $B_0$ 不变。$\cos(2k\theta)$ 的系数等于
$2^{1-2k}\kappa_{2k}(Y_h)$。把 $Q(j\pi/(2k))$ 乘 $(-1)^j$ 后对 $0\le j<4k$ 取平均，恰好得到这个系数，证明满秩的估计。

令 $\mathcal D=-\kappa_4(X_f)$，$\delta=\sqrt{\mathcal D/6}$。由
$\operatorname{Tr} D^{2k}\le(\operatorname{Tr} D^4)^{k/2}$ 得
$$
               |\kappa_{2k}(Y_h)|\le (2k-1)!\,c^{2k}\delta^k
                                 \qquad(k\ge2),
$$
其中真子空间情形 $c=1$，任意情形 $c=2$。因此当 $c^2 |z|^2\delta<1$，
$$
   \left|\log\mathbb E e^{z Y_h}
                -\frac{z^2}2\mathbb E Y_h^2\right|
       \le \frac{c^4|z|^4\delta^2}{4(1-c^2|z|^2\delta)} .
$$
所取对数在零处为零。估计的级数在所给圆盘收敛，取指数后由解析延拓与原矩母函数相同，因而同时保证圆盘内无零点。对任何有限组测试，若每个向量场的逐点模都受同一个 $f$ 控制，实线性组合只需按系数绝对值之和放大 $f$。故一列 $\mathcal D\to0$ 和协方差收敛直接给出这组读数的联合高斯极限。
