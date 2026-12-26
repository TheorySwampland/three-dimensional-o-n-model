# 正边界在原半径的二荷由一荷确定

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。假设[非零全格距极限](../normalization.md)，不另加柱曲率界。全格记
$$
 g_s=\langle z_0\bar z_{se_1}\rangle,\quad a_s=\sqrt{g_s},\quad
 b_s=\sqrt{\langle z_0^2\bar z_{se_1}^2\rangle},\qquad d_s=b_s/g_s .
$$
对小的 $m>0$ 设
$$
                     s(m)=\max\{s:m\le\epsilon a_s\},
$$
其中 $\epsilon>0$ 充分小且固定。因两核[正则变化](../pole/harmonic.md)且 $\Delta>0$，$a_{s(m)}\asymp m$，把 $m$ 换成固定倍数只将 $s(m),b_{s(m)}$ 各改变固定倍数。

## 结论

在 $Q_R$ 外全固定到零角，记 $W_R,U_R$ 分别为中心处 $\cos\theta_0,\cos(2\theta_0)$ 的均值。全格齐次场 $h>0$ 下相应两量记为 $m(h),U(h)$。则
$$
       \boxed{\qquad U_R\asymp b_{s(W_R)},\qquad
                      U(h)\asymp b_{s(m(h))} .\qquad}               \tag{1}
$$
分别取 $R$ 充分大、$h$ 充分小。两处二荷都可换成任一相邻点的 $\cos(\theta_0+\theta_j)$，由[有界荷换位](../../embedding/energy.md#有界电荷的局部换位)。特别若只看指数，则两者都是对应一荷的 $D_2/\Delta+o(1)$ 次幂。第一式在同一个 $R$ 上作双向比较，第二式用实际磁化定义尺度，不要求 $h$ 和 $1/(s^3a_s)$ 可比。

## 一张平移不变层

考虑全格上的非负纵场，只依赖第三坐标。固定一个水平格层，$m$ 为该层的磁化。$K_h(x,y)=\langle Y_xY_y\rangle_h$，$Y_x=\sin\theta_x$，并写
$$
       M(x,y)=\langle z_x z_y\rangle_h,\qquad
                          U=\langle z_x^2\rangle_h .
$$
则 $m$ 充分小时有
$$
                           U\asymp b_{s(m)} .                        \tag{2}
$$
上界由[弱层的一枚场腿](../amplitude/planar.md#从一枚真实场腿消去二荷上界的对数)。为证下界，取 $s=s(m)$，$l=\lfloor A s\rfloor$，$A$ 充分大且固定。令 $x,y$ 在同一层且相距 $l$。由 $M(x,y)=\operatorname{Cov}(X_x,X_y)+m^2-K_h(x,y)$，纵向协方差非负及 $2K_h(x,y)\le G_\infty(x,y)$，得
$$
                             M(x,y)\ge m^2/2 .
$$

用[正场裂腿的局部比较 (4)](../amplitude/split.md#一个局部比较)，将辅助点全取在选定层，得
$$
                         M(x,y)\le C_A U/d_l .
$$
具体地，$m\lesssim_A a_l$，在距两点均 $\asymp l$ 的层内取边长 $l$ 的方块。对 $u=x,y$，在方块内距固定正比例的点对 $v,w$ 上，
$$
    c_A g_l b_l m
      \le \langle z_u^2\bar z_v\bar z_w\rangle_h m
      \le \langle z_u^2\bar z_v\rangle_h G_h(u,w)
                     +\langle z_u^2\bar z_w\rangle_h G_h(u,v).
$$
这里 $G_h$ 记复点积，首步由撤场后的分离三点下界，后一步把场接到共同自由点 $\star$ 再用同号三角。$G_h(u,w)\le G_\infty(u,w)+m^2\lesssim_A g_l$，其余相同。故保留至少 $c l^2$ 个位置的共同子集 $E$，其上 $W_v(u)=\langle z_u^2\bar z_v\rangle_h\gtrsim_A m b_l$。

按该文用背景 $\star-u$ 的开迹在 $E$ 上计 $1/W_v(u)$，有
$$
   \left(\sum_{v\in E}M(u,v)\right)^2
       \le 4 U \sum_{v,w\in E}M(u,v)
             \frac{\langle z_v\bar z_u\bar z_w\rangle_h}{W_v(u)}
       \le C_A U\frac{|E|}{d_l}\sum_{v\in E}M(u,v).
$$
末步用普通 Wick，将分子控制为 $C_A m(G_\infty(v,w)+g_l)$，层内行和至多 $C_A m |E|g_l$，因 $2\Delta<2$。在 $M(x,y)\le M(x,v)+M(y,v)$ 中平均即得所需上界。全程可先取有限体积再取层极限。由 $m^2 d_l\asymp_A b_s$ 得 (2)，也得齐次场的结论。

## 六个半空间

设 $h_j$ 为 $Q_R$ 的第 $j$ 个外半空间上的常数纵场 $t$，在其它点为零，$H=\sum_{j=1}^6h_j$。用 $m$ 表示单独 $h_j$ 在原点的磁化，各面相同。齐用六面的中心磁化 $m_H$ 满足
$$
                           m\le m_H\le6m
$$
由[正场次可加](../../lee/response.md#正场与分离源)。一面已给二荷下界。为证上界，在有限图上记
$B(f,g)=\tfrac12\int T_0\,d\mu_{fg,H}$
为[带场切口量](pairing.md#一枚访问点)，用上标指明其它背景场。于是
$$
      \langle z_0^2\rangle_H
              =B(H,H)
              \le \sum_{j,k} B^{h_{jk}}(h_j,h_k),
$$
其中 $h_{jk}=h_j+h_k$ 于 $j\ne k$，$h_{jj}=h_j$。撤去其它场逐路径增重，见[六面取三点](../amplitude/face.md#半空间之和)。

对任一 $j,k$，取平行于两张面的共同坐标方向，令 $v$ 为该方向距原点 $s=s(m)$ 的点。两个半空间的场沿此方向均不变。无穷体积极限下，$h_{jk}$ 在原点和 $v$ 的磁化均至多 $2m$，故
$$
                     2K_{h_{jk}}(0,v)\ge g_s-4m^2\gtrsim g_s.
$$
在[中间端换位 (3)](../amplitude/face.md#通过一个中间端换位)中取此 $v$。右侧带一枚普通腿的量，撤去另一组场后按同层三点上界得
$$
       B^{h_{jk}}(h_j,v)\le B^{h_j}(h_j,v)
                   \le \tfrac14\langle z_0^2\bar z_v\rangle_{h_j}
                   \lesssim m b_s .
$$
另一项同样成立。又 $K_{h_{jk}}(0,h_j)\le2m$，对 $k$ 同理。故每一对至多付 $C m^2 b_s/g_s\lesssim b_s$。实际路径比较在有限盒作，撤场后的局部磁矩和磁化再取极限即可。

最后 $t\uparrow\infty$，各半空间变成全正固定，六面合起来给 $Q_R$ 的全正边界。单面极限磁化和 $W_R$ 相差至多六倍，(2) 的常数只需单层磁化充分小，因[正边界的幂上界](../intersect/stiff.md#两个方向的转换)在大 $R$ 一致可用。由 $s(m)$ 的固定倍率可比得到 (1)。
