# 有序区化学势与同面场的三次项

研究推导，待复核。三维最近邻单位球面，固定任意有限 $N\ge2$ 和有序逆温。取一张内部平面，沿第一格轴给实化学势 $\mu$，同面加齐次实场 $hX$，$h\ge0$。$m=m_*(\beta)>0$，$\rho$ 为零场刚度，$\lambda=m/\rho,\ n=N-2$。沿用[联合体增压](ramp.md)、$g(\mu)=\mathcal P(\mu,0)$ 及 $e=g^*$ 的记号。

## 结论

在 $(\mu,h)\to(0,0)$ 时，
$$
 \boxed{\quad
     \mathcal P(\mu,h)
        =m h+\frac{\rho\mu^2}2+
               \frac{(\lambda h)^{3/2}+n(\lambda h+\mu^2)^{3/2}}{12\pi}
                  +o\big((|\mu|+\sqrt h)^3\big).
       \quad}                                                       \tag{1}
$$
特别有
$$
 \boxed{\begin{aligned}
      g(\mu)&=\frac{\rho\mu^2}2+\frac{N-2}{12\pi}|\mu|^3+o(|\mu|^3),\\
      e(x)&=\frac{x^2}{2\rho}-\frac{N-2}{12\pi\rho^3}|x|^3+o(|x|^3).
 \end{aligned}}                                                     \tag{2}
$$
若 $h>0$ 且 $|\mu|/\sqrt h$ 有界，还得到
$$
       M(\mu,h)
        =m+\frac{\lambda}{8\pi}
             \left[\sqrt{\lambda h}+n\sqrt{\lambda h+\mu^2}\right]
                      +o(\sqrt h).                                  \tag{3}
$$
这里是体极限后的结论。没有证明误差在逼近有序分支的端点时一致，也没有用场导数的 (3) 直接外推到 $h=0+$。

所需下极限来自[不同偏移的记录熵](cubic.md#结论)。反向的关键是[撤去条件偏移后的磁化下界](withdraw.md)，只用平面外记录的真实偏移律和未偏移的条件角律。其两项精度输入为[小熵下的不变块平方](inherit.md)及[正交轴的偏移谱平均](aperture.md)。$N=2$ 时 (2) 中已有[严格高于三次的余项界](expense.md#结论)。

## 在场方向积分

令 $t=|\mu|>0$，$\nu=10^{-6}$，
$$
       h_-=t^{2+\nu},\quad h_+=t^{2-\nu},\qquad
       B(t,h)=m h+\frac{\rho t^2}2
                   +\frac{(\lambda h)^{3/2}+n(\lambda h+t^2)^{3/2}}{12\pi}.
$$
对于 $h\ge h_+$，$t\le h^{(1+\nu/4)/2}$，可用[正场小偏移展开 (2)](power.md#结论)，从而
$$
                \mathcal P(\mu,h)=B(t,h)+O(h^{8/5}).
$$
该估计使用固定的 $\nu$，角流展开阶数可以很大但仍固定。特别在 $h_+$ 处误差为 $o(t^3)$。

在 $h_-\le h\le h_+$，有 $t\le(\sqrt h)^{1-\nu}$。由[磁化下界 (1)](withdraw.md#只在条件圆周撤去偏移的磁化下界)，$b=1/30000$，有
$$
             \partial_h(\mathcal P(\mu,h)-B(t,h))\ge-C h^{(1+b)/2}.
$$
误差在整个区间的积分至多 $C h_+^{(3+b)/2}=o(t^3)$，因为 $(2-\nu)(3+b)>6$。从 $h_+$ 向下积分，得区间内一致的
$$
                         \mathcal P(\mu,h)\le B(t,h)+o(t^3).        \tag{4}
$$

另一方面，对 $0\le h\le h_-$，
$$
                    \mathcal P(\mu,h)=g(\mu)+m h+o(t^3)             \tag{5}
$$
一致成立。上界用[偏移下的场导数上界 (1)](dyad.md#结论)取 $q=3-\nu$。下界照[小场的撤除 (4)](cubic.md#撤去小场)，其证明在此只须 $\nu>0$。具体地，取二次幂块宽 $L\asymp t^{-1-\nu/4}$。以真实零场未偏移律按给定记录的无场角偏移配分比改权，单位体积相对熵至多 $C_\epsilon t^{3-\epsilon}$。用[负矩与方向的选择](chaplet.md#结论)，每点所付误差至多
$$
         C_\epsilon h(L^{-1}+L^2 t^{3-\epsilon})
                              +C L^{-3}\log(2+hL^3).
$$
可给各块独立均匀方向，这里对数费已足够。取 $\epsilon<\nu/2$ 即为 $o(t^3)$。

在 $h=h_-$ 合用 (4)、(5)，因
$$
                       B(t,h_-)=B(t,0)+m h_-+o(t^3),
$$
得到 $g(\mu)\le B(t,0)+o(t^3)$。与[系数下界 (1)](cubic.md#结论)合并，得到 (2) 首式。于是 (5) 的右端可换成 $B(t,h)+o(t^3)$。再从 $h_-$ 向上积分同一个磁化下界，得到 (4) 的反向。连同 $h\ge h_+$ 及 $\mu=0$ 的正场展开即为 (1)。

## 共轭与同阶场导数

由 $g(\mu)\ge\rho\mu^2/2$，共轭最大化时只须考虑 $|\mu|\le2|x|/\rho$。取 $\mu=x/\rho$ 给下界。上界中，任一极大点 $\mu_x$ 满足 $|\mu_x-x/\rho|=O(|x|^{3/2})$，由二次式配方及刚获得的 $O(|x|^3)$ 误差。因而三次项中可换回 $x/\rho$。这证明 (2) 次式。

固定 $h>0$ 及 $|\mu|\le K\sqrt h$，用 $s\mapsto\mathcal P(\mu,s h)$ 在 $s=1$ 的左右割线。在 $1/2\le s\le2$，(1) 的误差为一致的 $o(h^{3/2})$，而 $s\mapsto B(t,s h)$ 的二阶导数为 $O_K(h^{3/2})$。先固定割线宽度送 $h\downarrow0$，再缩小宽度，由实场凸性即得 (3)。
