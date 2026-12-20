# 用双曲多项式给球面图乘权

[波算子](../continuity/cone-heat.md)还给出一个闭包。先在任意多组向量上取实双曲多项式，再把向量换成格点自旋和的复线性像。乘上这样得到的权后，[球面图的全维 Lorentz 管稳定性](../continuity/cone-source.md)保留。这里所用的常模条件在每个实际格点上单独成立。辅助向量本身无需有常模。

## 闭包

设整数 $N\ge2$，写
$$
 B(x,y)=x_0 y_0-\sum_{a=1}^{N-1} x_a y_a,\qquad
 Q(x)=B(x,x),\qquad
 C=\{x\in\mathbb R^N:x_0>|x'|\}.
$$
实际自旋 $s_i=(X_i,V_i)$ 在单位球面上。取[实铁磁图](../continuity/cone-source.md#实铁磁图)的边作用与单点二次项，或取同页的定向作用及实单点负半定二次项，记指数之和为 $U(s)$，其中不含外场。令 $H(x_1,\ldots,x_r;u)$ 为实齐次多项式，在实参数 $u$ 固定时沿 $C^r$ 双曲，最高项在 $C^r$ 上不消失，亦即符合[波算子陈述](../continuity/cone-heat.md#陈述)的假设。对任意 $a_{ki}\ge0$ 设置
$$
       W(s)=H\left(\left(\sum_i a_{ki}(\mathrm i X_i,-V_i)\right)_{k=1}^r;1\right).
$$
则
$$
       \int W(s)\exp\left\{U(s)+\sum_i(-\mathrm i y_{i0} X_i+y_i'\cdot V_i)\right\}
                                                  \prod_i d\sigma(s_i)       \tag{1}
$$
为实系数多项式在复紧集上一致的极限，各逼近在 $\operatorname{Im}y_i\in C$ 对所有点同时成立时无零点。只要 (1) 不恒为零，就在此管中无零点。$W$ 本身不必是正的。处处严格正的实权用于实图时，零外场值已经排除了恒零。

还允许对相同的实际自旋先后乘多份这样的权，因为可以取彼此分开的辅助变量，先对所有双曲多项式作乘积。更一般地，每一项 $(\mathrm i X_i,-V_i)$ 的空间部分可再作任意固定实正交变换，允许依赖 $(k,i)$。

## 每个点单独消去一个波算子

用 $u$ 齐次化，令 $\square_x$ 为 $x$ 的波算子，即时间二阶导减去各空间二阶导之和。对 $a=a_{ki}>0$，缩写 $x=x_k,y=y_i$。固定 $\epsilon>0$，考虑
$$
 \exp\left\{-\frac{u^2}2
   \left[
      \epsilon\square_x+\frac{a^2}{\epsilon}\square_y
                    +2a\sum_{l=0}^{N-1}\partial_{x_l}\partial_{y_l}
   \right]\right\}.                                                    \tag{2}
$$
这是允许的负波算子指数。确实组成方向组的两个时间分量分别是 $\sqrt\epsilon,a/\sqrt\epsilon$，对各空间分量取同样的大小，但在 $y$ 一侧改号。单位球条件逐坐标块成立。所述额外正交变换只需在这份空间反射上再复合一次。

从 $H$ 乘[球面图的齐次逼近](../continuity/cone-source.md#单点逼近)出发，依次用全部 (2)，双曲性保留。在 $u=1$ 时先送球面图逼近的阶数到无穷。因为 $x$ 变量上的微分次数总共至多 $\deg H$，所余的 $\square_{y_i}$ 指数可与原图构造的微分指数一起处理。更具体地，对所有单点逼近的任意阶导数，在固定复紧集上仍有同一个绝对上界，见[积分极限](../continuity/cone-source.md#传到整个积分)。对固定 $\epsilon$，指数展开以常数倍的指数级数支配，所以在该步可按格点自旋直接计算。

实际球面积分中，$\square_{y_i}$ 正好乘 $-X_i^2-|V_i|^2=-1$。故可除去 $\exp(\sum_{ki}a_{ki}^2/(2\epsilon))$ 这个正标量。同时，
$$
      -a\sum_l\partial_{x_l}\partial_{y_l}
           \quad\text{在被积函数上给出}\quad
                a(\mathrm i X_i,-V_i)\cdot\nabla_x .
$$
因此 $H$ 被平移到所需的位置，还多出
$$
           \exp\left[-\frac{\epsilon}{2}
                    \sum_{k,i:\,a_{ki}>0}\square_{x_k}\right] H
$$
中的有限项修正。送 $\epsilon\downarrow0$ 即消去这些项。最后把各辅助变量 $x_k$ 置零，得 (1)。在多项式层面先把 $x_k$ 取为正虚时间方向，再令其趋零，用 Hurwitz 保留稳定或得到零多项式。若 (1) 不恒为零，对角取逼近后删去有限个可能为零的多项式即可。此处对 $\epsilon$ 的极限是在每个固定图上作的，没有对膨胀的标量作统一估计。

## 两荷逼近

若在所用平面上
$$
       y_{i0}=\mathrm i(p_i+q_i),\qquad
       y_{i1}=\mathrm i(p_i-q_i),
$$
其余场均实，(1) 的管条件含 $\Re p_i,\Re q_i>0$。原图取[两种定向作用](../continuity/cone-source.md#两个独立荷源及定向作用)。再设 $H$ 是各 $B(x_k,x_l)$ 与 $u$ 的多项式，这里不对空间部分另作正交变换。则若零平面场的配分严格正，(1) 有**平衡、非负系数**的两荷稳定多项式逼近。

为此给每个辅助变量也写同样的两荷坐标。$B(x_k,x_l)$ 在前两轴只用两类荷变量各一个。给实际变量的 $p,q$ 两荷分别赋 $+1,-1$，给辅助变量的对应荷赋 $-1,+1$。则原乘积多项式的每个单项式总荷为零，(2) 的混合微分在这两轴上是
$$
             \tfrac a2(\partial_{p_x}\partial_{p_y}
                              +\partial_{q_x}\partial_{q_y})
$$
乘 $u^2$，因而保留总荷。同点波算子也保留总荷。置辅助变量为零后，实际变量的两种总次数相等。实系数和稳定性按上节成立。把其中一类荷取倒数再清分母，就得到[齐次稳定多项式](../continuity/cone-source.md#平面荷的逼近系数)，零平面场处的正值确定了非负号。

## 一族四次符号

给定 $\lambda>0$ 和 $0\le\epsilon\le 1$，考虑
$$
 H_\lambda(x,y;u)
  = u^4-\lambda u^2[\epsilon(Q(x)+Q(y))+2B(x,y)]
                                 +\lambda^2 Q(x) Q(y) .                \tag{3}
$$
它沿 $C\times C$ 双曲。确实，增加两个空间坐标，取其中实单位向量 $e,f$ 满足 $e\cdot f=-\epsilon/2$。置
$$
        \tilde x=(\sqrt\lambda x,\sqrt\epsilon\,u e),\qquad
        \tilde y=(\sqrt\lambda y,\sqrt\epsilon\,u f) .
$$
用相同字母表示多两个空间维的 Lorentz 型。直接相乘得
$$
 \boxed{\quad
 H_\lambda= u^4-2u^2 B(\tilde x,\tilde y)+Q(\tilde x)Q(\tilde y)
      =Q(\tilde x)\,Q\!\left(\tilde y-\frac{u^2\tilde x}{Q(\tilde x)}\right).
 \quad}                                                               \tag{4}
$$
只需 $u$ 实。若 $\operatorname{Im} z\in C$，则 $Q(z)\ne0$ 且 $\operatorname{Im}(z/Q(z))\in-C$。事实上可用保持未来锥的实 Lorentz 变换，把 $z$ 化为 $(a+\mathrm i t,b)$，$a,b$ 实、$t>0$。这时 $Q(z)\ne0$，上述商的虚部乘 $|Q(z)|^2$ 等于
$$
             -t(a^2+t^2+|b|^2,\ 2a b),
$$
严格落在过去锥。因而 (4) 两个因子在所需的乘积管内均不消失，$u=0$ 时最高项也符合要求。

对于同一组自旋的两个非负加权平均 $b,c$，(3) 的乘权便是
$$
     1+\lambda[\epsilon(|b|^2+|c|^2)+2 b\cdot c]
                                    +\lambda^2 |b|^2|c|^2 .            \tag{5}
$$
在 $0<\epsilon\le1$ 时严格为正，因为下界为
$(1-\lambda|b||c|)^2+2\epsilon\lambda |b||c|$。因此可同时乘任意多份 (5)，保留全管、逐点两荷以及相应任意阶的荷微分稳定性。这里的 $b,c$ 允许用到同一个点，(5) 也不要求先删去同点二次项。[端面全平均的例子](collective.md)正是使用这些重复项。
