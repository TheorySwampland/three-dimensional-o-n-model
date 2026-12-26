# 给定模长后的最优场与相位预测

**研究推导，待复核。** 对普通零场律及给定模长的两张独立圆周图，[任意熵倾斜的相位预测](free.md)所求的指数等价于下列标量函数在原点的增压幂。它逐张记录控制大特征值，并受同模长两副本增压控制。前一联系不要求倾斜时保持原模长律。尚未证明三张平面所需的严格幂。

## 有限图的对偶式

记全部模长等记录为 $x$，普通记录律为 $\pi$，给定记录后的普通角律为 $\mu_x$，普通全图律为 $\mu$。令 $U_i=e^{\mathrm i(\theta_i-\phi_i)}$，$i=1,\dots,n$，实内积记为 $(\ ,\ )$。对 $s>0$ 定义
$$
 \begin{aligned}
    Z_x(h)&=\mathbb E_{\mu_x}e^{(h,U)},\\
    F_x(s)&=\max_{h\in\mathbb C^n}
               \{\log Z_x(h)-|h|^2/(2s)\},\\
    Q_n(s)&=n^{-1}\log\mathbb E_\pi e^{F_x(s)} .
 \end{aligned}
$$
对任意真实全图律 $\nu$，令
$$
      A(\nu)=n^{-1}\mathbb E_\nu|\mathbb E_\nu[U\mid x]|^2,
                   \qquad d(\nu)=n^{-1}D(\nu\Vert\mu).
$$
则
$$
       \boxed{\quad Q_n(s)
         =\sup_\nu\{\tfrac s2 A(\nu)-d(\nu)\} .\quad}                 \tag{1}
$$
事实上，固定 $x$ 后对 $\log Z_x$ 用熵变分，再对 $h$ 取最大，得
$$
       F_x(s)=\sup_\sigma\{\tfrac s2|\mathbb E_\sigma U|^2
                                  -D(\sigma\Vert\mu_x)\}.
$$
随后在 $x$ 上再作熵变分即得 (1)。记录上的可测选择可在有界球内先用稠密点列取任意精度的近似。确实 $\log Z_x(h)\le\sqrt n |h|$，且最大点由求导满足 $h=s\mathbb E_{\mu_x^h} U$，这里 $\mu_x^h$ 是乘 $e^{(h,U)}$ 的归一化角律。

由边及附加两层连边的非负 Fourier 系数，有 $Z_x(h)\le Z_x(|h|)$，右侧将各坐标分别取模。所以可取 $0\le h_i\le s$ 的实最大点。也可用精确的可测选取，例如依次将闭立方体等分，每步只保留达到同一最大值的第一个闭子立方体，取交点。此时 (1) 的一个最优律正是按 $e^{F_x(s)}\pi(dx)$ 归一抽记录，再按 $\mu_x^h$ 抽角。对它有
$$
     m_i=\mathbb E_{\mu_x^h}\cos(\theta_i-\phi_i),\qquad h_i=s m_i .
$$
令 $C$ 为 $\mu_x^h$ 下 $\Im U$ 的协方差。由最优点沿任意虚向的二阶变分，以及整体转动第一层角的分部积分，分别有
$$
                 s C\preceq I,\qquad s C m=m .                       \tag{2}
$$
后一式用整体转动时 $\partial\Im U_i=\Re U_i$，
$\partial(h,U)=-\sum_j h_j\Im U_j$，以及反射使 $\Im U$ 的均值为零。若 $m\ne0$，它就是 $C$ 在特征值 $1/s$ 上的一根向量。此处没有给 $C$ 加逐项符号假设。

## 指数的双向传递

沿任一体积序列，$0<\alpha<1$。下列两项等价，常数可相差固定倍。
* 对每个 $0<d\le1$，任意 $\limsup d(\nu)\le d$ 的倾斜有 $\limsup A(\nu)\le C d^\alpha$。
* 对每个 $0<s\le1$，有 $\limsup Q_n(s)\le C' s^{1/(1-\alpha)}$。

从第一项到第二项，在 (1) 的最优律上令熵密度沿子列收敛。其值至多 $s/2$，因为 $Q_n(s)\ge0$ 且 $A\le1$。熵极限为零时送 $d$ 至零，否则对熵极限优化即可。反向在 (1) 取 $s=d^{1-\alpha}$。若只要求实部的预测，二者仍等价，因为第二层整体转动 $\pi/2$ 保持参考和记录不变。第一项允许任意额外记录，只需以 $\mu$ 与额外记录边缘的乘积为参考付联合熵。对 (1) 先给定额外记录，右侧仍逐次受同一 $Q_n$ 控制。

因此[现有相位估计](free.md)给出 $\alpha=(2a+e)/3>0.25241$。要让 $d=t^2$ 时的未加权平方超过 $t^{2/3}$ 所需的衰减幂，恰需 $Q_n$ 在体极限上有严格大于 $3/2$ 的幂。这里未包括[支链词与模长倒数](branch.md)所需的进一步传递。

## 逐表的大特征值

给定 $x$，令 $H=\mathbb E_{\mu_x} UU^*$，$\lambda_1,\dots,\lambda_n$ 为其特征值。下式只用给定记录后的均值为零，无需铁磁性。
$$
      \boxed{\qquad
        F_x(s)\ge
        \sum_{j:\,s\lambda_j>2}
            \left[\frac{s\lambda_j}2-1-\log\frac{s\lambda_j}2\right].
        \qquad}                                                      \tag{3}
$$
在一组正交归一特征基中写 $U$ 的分量 $V_j$。对 $\lambda_j>0$ 加独立复高斯记录
$$
          Y_j=\sqrt{r_j/\lambda_j}\,V_j+Z_j,\qquad r_j\ge0,
$$
每根 $Z_j$ 的实虚部各有方差 $1/2$。线性预测已能解释 $\lambda_j r_j/(1+r_j)$ 的二阶矩。全部记录与原角表的互信息至多是 $\sum_j\log(1+r_j)$。确实，可相对于各分量方差为 $1+r_j$ 的独立圆对称复高斯作条件熵比较，算高斯相对熵后再去掉非负的边缘熵。在 (1) 的逐表对偶式中代入给定 $Y$ 的角律并按 $Y$ 平均，即得
$$
       F_x(s)\ge\sum_{\lambda_j>0}
          \left[\frac{s\lambda_j}2\frac{r_j}{1+r_j}
                                    -\log(1+r_j)\right].
$$
取 $r_j=(s\lambda_j/2-1)_+$ 得 (3)。

例如以 $k\ge8$，$s=8/k$，则
$F_x(s)\ge c k^{-1}\operatorname{Tr}(H\mathbf1_{H>k})$。
因而在 $\limsup Q_n(s)\le C s^{1/(1-\alpha)}$ 下，不仅有[改变记录律的高谱尾 (9)](rank.md#改变模长记录律时)，还得到普通记录下的指数矩
$$
    \limsup_n n^{-1}\log\mathbb E_\pi
        \exp\left[\frac c k\operatorname{Tr}(H\mathbf1_{H>k})\right]
                  \le C k^{-1/(1-\alpha)}.                          \tag{4}
$$
按记录熵 $d$ 作变分，谱尾除以体积的上界是 $C(kd+k^{-\alpha/(1-\alpha)})$。若 $k>d^{-(1-\alpha)}$，可先减小至 $d^{-(1-\alpha)}$。

## 同模长双副本

给定记录，用两份独立角得到 $U,U'$。对任意 $s>0$ 有
$$
         2F_x(s)\le
             \log\mathbb E_{\mu_x\otimes\mu_x}\exp\big(s(U,U')\big). \tag{5}
$$
直接在右侧用任一乘积候选 $\sigma\otimes\sigma$ 作熵变分，再对 $\sigma$ 取上确界即可。因此同模长双副本的体增压有严格大于 $3/2$ 的幂将足够。两份记录不独立，不能在此处直接引用[独立副本的增压](../response/entropy.md)。

也可用单份高斯观察表达中间的充分条件。令 $G$ 为 $\mathbb R^{2n}$ 上的标准实高斯律，$L_{x,v}$ 为 $\sqrt v U+Z$ 相对于 $G$ 的密度，其中 $Z$ 服从 $G$。任意 $p>1$ 满足
$$
    F_x(s)\le \frac1p\log\int L_{x,s/(p-1)}^p\,dG .
$$
确实，以 $v=s/(p-1)$，将 $L_{x,v}$ 乘
$\exp((h,Z)/\sqrt v-|h|^2/(2v))$ 对 $G$ 积分得到 $Z_x(h)$。对这个积分用 Hölder，第二因子的对数范数恰是 $|h|^2/(2s)$。$p=2$ 时就是 (5)。对任一 $p$ 先将 $e^{F_x(s)}$ 对 $\pi$ 积分，再用凹性，即可换到联合高斯输出的 $p$ 次矩上界。未证明这些上界与 (1) 同阶。
