# 大偏移的量级与斜率读数

研究推导，待复核。沿用[大偏移强凸](strict.md)的体压强 $p$、对偶 $\sigma=p^*$，三维，活动强度 $\gamma$、被动强度 $\kappa$ 在固定正紧段，$\gamma\ge\kappa$。此处的常数均可在该范围一致选取。以后向量的 $|\cdot|$ 取欧氏范数，$|\cdot|_\infty$ 单独写出。

## 强凸常数

在[三条斜率](strict.md#三个可插入方向)取
$$
                D=\left\lceil(1+\log H)^{C_0}\right\rceil
$$
替代 $\lceil\sqrt H\rceil$，$C_0$ 取足够大的固定数。仍有 $D\alpha+(1+\beta)^2/D=o(1)$，因为重叠费用分别为 $1+O((\log H)^C/H)$ 和 $1+O((\log H)^C)$。其余步骤原样，特别 $H$ 固定后才取体极限。故存在 $v_0$，使 $|v|\ge v_0$ 时
$$
        p(w)-c(1+|v|)^{-C}|w|^2
                  \quad\text{在 } |w-v|\le1/4\text{ 上凸。}          \tag{1}
$$

## 增长与读数

去掉角流守恒、半径取一给上界，各向取整数常流且半径限制在一段正底给下界。因此
$$
 \begin{aligned}
  c e^{|v|_\infty}-C&\le p(v)\le C(1+e^{|v|_\infty}),\\
  c |j|\log(2+|j|)-C&\le \sigma(j)\le C(1+|j|)\log(2+|j|).
 \end{aligned}
$$
若 $j\in\partial p(v)$，则
$$
                        1+|j|\asymp 1+e^{|v|_\infty}.               \tag{2}
$$
上界由在 $v$ 两侧移一单位。下界在 $|v|_\infty$ 充分大时，将 $v$ 沿径向退回固定大距离，使 $p$ 的上界低于原下界的一半即可。给定 $j$，$\sup_v(v\cdot j-p(v))$ 有极大点，记任意选择为 $v(j)$，则 $j\in\partial p(v(j))$。

取 $B_0>v_0+2$ 固定。对六个带号单位坐标 $a$ 记
$$
          V_a(v)=(a\cdot v-B_0)_+,\qquad D_a(j)=V_a(v(j)).
$$
若一个极大点有 $|v(j)|\ge v_0$，它由 (1) 唯一。其余情形 $V_a$ 恒为零。所以 $D_a$ 无选择歧义，且连续，$D_a(j)\le C+\log(1+|j|)$。

## 两份误差的使用

记 $G(j,v)=\sigma(j)+p(v)-v\cdot j\ge0$。若 $|v|,|w|\le T$、$T\ge2$，对任意 $j,k$ 有
$$
 \begin{split}
   |V_a(v)-V_a(w)|^2
      &\le \mathbf1_{\{\max(|v|,|w|)\ge B_0\}} |v-w|^2\\
      &\le C T^C\big[(j-k)\cdot(v-w)+2G(j,v)+2G(k,w)\big].
 \end{split}                                                       \tag{3}
$$
右边括号正是 $G(j,w)+G(k,v)+G(j,v)+G(k,w)$。若一个端点在大偏移区，例如 $v$，则线段均点亏损
$p(v)+p(w)-2p((v+w)/2)$ 至少为 $c T^{-C}|v-w|^2$。这是先在靠 $v$ 的长度比例 $1/(16T)$ 上用 (1)，再由凸性把该段的均点亏损放大到全段得到的。更直接地，线段的一维凸函数二阶测度乘三角权 $\min(t,1-t)$ 积分就是全段的均点亏损。单个 $G(j,w)$ 未必能控制均点亏损，不过
$$
              G(j,w)+G(j,v)\ge p(v)+p(w)-2p((v+w)/2).
$$
这就证明 (3)。特别令 $w=v(j)$ 而 $k=j$，得到
$$
        |D_a(j)-V_a(v)|^2\le C T^C G(j,v),\quad
                                  |v|,|v(j)|\le T .
$$
