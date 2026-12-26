# 两个光向生成元的和与差

**研究推导，待复核。** 取[外楔交的二次矩](../action/moment.md)和[精确能量二次项](../action/speed.md#抛物线)的假设。沿用该处 $u=t+x,\ v=t-x$。本页写 $H=P_u$，$Q=P_{y^2}$，都是磁空间上的非负自伴算子，$Q$ 取自外楔之交。对内锥全词的生成元不作认同。

## 算子域

令 $\mathcal V=\operatorname{Dom}H^{1/2}\cap\operatorname{Dom}Q^{1/2}$。由下节的有界截断可知它在磁空间稠密。

对任意 $a>0$，在 $\mathcal V$ 上按闭形式相加得到 $K_a=H+aQ$。有
$$
 \boxed{\quad
    \operatorname{Dom}K_a=\operatorname{Dom}H\cap\operatorname{Dom}Q,
       \qquad H-aQ\text{ 在此域本质自伴}.
       \quad}                                                       \tag{1}
$$
记 $B_a=\overline{H-aQ}$。特别对任意 $s\ne0$ 可定义真正的自伴算子
$$
         H_s=e^{isQ}B_{s^2}e^{-isQ},\qquad H_0=H .
$$
用 $H,Q$ 作二次式时方括号内只需有限形式能量。写
$$
        H[e^{-isQ}\xi]=H[\xi]+s L[\xi]+s^2 Q[\xi],
        \qquad |L[\xi]|\le2\sqrt{H[\xi]Q[\xi]} .                    \tag{2}
$$
这是前引精确二次项。于是 $H_s$ 在自己的核心 $e^{isQ}\operatorname{Dom}K_1$ 上二次式为 $H+sL$。该核心包含在 $\mathcal V$ 中，$s$ 可以取两种符号。这里不把 $L$ 本身预设为已经确定的自伴算子。

## 根号的有限传播

外楔交也满足[热转移的两个谱段 (3)](../action/radial.md#楔带中点)的估计
$$
 \left\|\mathbf1_{[r,\infty)}(\sqrt Q)e^{-tH}
                 \mathbf1_{[0,b]}(\sqrt Q)\right\|
                   \le e^{-(r-b)^2/t}\qquad (r>b\ge0,\ t>0).
$$
这是因为[真正的光面包含](../action/cost.md#一个二次代价)对 $f(y)=y^2/d$ 给 $f_t(y)=y^2/(d+t)$，正是楔带中点论证所需的那份包含。故该页[热核的支撑证明](../action/radial.md)给 $\cos(\tau\sqrt H)$ 相对于 $\sqrt Q$ 的速度至多 $1/2$。

用[径向相位的带限证明](../action/radial.md#乘以径向相位)，实有界 Lipschitz 函数 $F$ 的常数为 $l$ 时，$D=F(\sqrt Q)$ 满足
$$
      \sqrt{H[e^{izD}\xi]}\le\sqrt{H[\xi]}+|z|l\|\xi\|/2
                    \quad(z\in\mathbb R,\ \xi\in\operatorname{Dom}H^{1/2}).
$$
且左侧平方是 $z$ 的二次多项式，二次项系数在 $0$ 和 $l^2\|\xi\|^2/4$ 之间。该证明只需将带宽换成 $l|\tau|/2$。这蕴含 $D$ 在 $H$ 的形式图范数上有界。可在 $D$ 的有界谱区间把恒等函数延为光滑紧支函数，再用 Fourier 积分和上式。严格说可对 Riemann 和先在原空间取极限，再用形式下半连续性。特别 $\mathbf1_{[0,R]}$ 的光滑内截断可用，取 $R\to\infty$ 即得 $\mathcal V$ 稠密。

用上述有界性在形式范数中把 $e^{izD}$ 展到二阶，得
$$
      0\le H[D\xi]-\Re H(\xi,D^2\xi)\le l^2\|\xi\|^2/4 .             \tag{3}
$$
这里 $H(\cdot,\cdot)$ 指闭形式。取 $F(r)=\min(r,R)$，记 $Q_R=D^2$。对 $\xi\in\operatorname{Dom}K_a$，用 $Q_R\xi\in\mathcal V$ 作测试，
$$
 \begin{aligned}
  \|K_a\xi\|\,\|Q_R\xi\|
   &\ge\Re\langle K_a\xi,Q_R\xi\rangle\\
   &\ge -\|\xi\|^2/4+a\|Q_R\xi\|^2 .
 \end{aligned}
$$
第二项用 $Q Q_R\ge Q_R^2$ 的形式比较。因此 $\xi\in\operatorname{Dom}Q$，且
$a\|Q\xi\|\le \|K_a\xi\|+\sqrt a\,\|\xi\|/2$。

$\mathcal V$ 也是 $H$ 的形式核心。事实上用一份等于一后再光滑降到零的函数 $\chi$，在 $(\sqrt Q)/R$ 上取值。用上面的 Fourier 证明，其在任意固定 $\xi\in\operatorname{Dom}H^{1/2}$ 上的形式范数一致有界，在 Hilbert 空间强趋于 $\xi$，故在形式域弱收敛。取凸组合即得所说稠密性。于是 $H(\xi,\cdot)$ 在 $\mathcal V$ 上等于 $K_a\xi-a Q\xi$ 对应的有界泛函时，等式延至全形式域。这给 $\xi\in\operatorname{Dom}H$。反包含由形式定义直接成立。

## 差算子的交换子界

在 $\operatorname{Dom}K_a$ 中，
$$
                      L[\xi]=2\Im\langle H\xi,Q\xi\rangle .
$$
内积第二槽线性。确实以 $v_s=(e^{-isQ}-1)\xi$ 展开 (2)，除去常数项后是 $2\Re\langle H\xi,v_s\rangle+H[v_s]$。末项非负，$v_s/s\to-iQ\xi$，两边的单侧导数相同即得公式。这一步没有对 $H^{1/2}v_s$ 取强导数。

令 $N_a=1+K_a$，$B=H-aQ$ 暂取在 $\operatorname{Dom}K_a$。由前一步的图界和 (2)，
$$
 \begin{aligned}
      \|B\xi\|&\le C_a\|N_a\xi\|,\\
  |\langle B\xi,N_a\xi\rangle-\langle N_a\xi,B\xi\rangle|
      &=2a|L[\xi]|
          \le 2\sqrt a\,\langle\xi,N_a\xi\rangle .
 \end{aligned}
$$
由 Nelson 交换子定理给出 (1)。特别可在强拓扑使用酉群乘积公式
$$
       e^{it B_a}
          =\lim_{n\to\infty}
               \big(e^{itH/n} e^{-itaQ/n}\big)^n .                  \tag{4}
$$
$B_a$ 不要求有下界，任取实 $t$ 均成立。所有这些生成元都消去真空。

对于每个固定的 $s$，$e^{it H_s}$ 在 $t>0$ 时给出[楔内移和横向漂移](drift.md)。这里没有通过改变 $s$ 来断言 $L$ 本身本质自伴，亦未得到互换 $H,Q$ 后的二次项等式。
