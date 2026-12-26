# 在首交后段用三荷的轴向比较

**研究推导，待复核。** 在[同终点首交的矩估计](growth.md)上将角二点的四阶改为九阶。三维零场最近邻铁磁球面，固定有限整数 $N\ge3$，取同一偶周期磁化率端点 $\beta_*$ 的周期热力学极限，不需要 W。沿用该文的 $X_R,b_l,A,B_l,x,p$。

## 结论

有
$$
             \boxed{\qquad 31x\le63p-15 .\qquad}                   \tag{1}
$$
特别 $x=2$ 时 $p\ge11/9$。任意 $0<\delta<x$ 下，取 $X_R/R^\delta$ 的二进历史纪录，则
$$
  X_R\lesssim_\delta 1+R^3 B_R+
     R^3 B_R^{26/27} A^{-8/27}
          \sum_{\substack{l\le R\\l\ {\rm 二进}}}
                    l^3(l/R)^{1/9} B_l^{37/27}.                    \tag{2}
$$
(1) 比[原上界 (1)](growth.md#结论)给出更强的 $p$ 下界。上式 (2) 需取普通盒和纪录，原图的逐尺度界则不受这一限制。

## 给后段的九阶矩选轴距

设 $R$ 为上述纪录。选固定小二进比例 $c>0$ 使 $c^\delta\le1/2$，则 $X_R-X_{cR}\ge X_R/2$。由普通轴值上界 $g_{cR}\gtrsim A^2$，再用[点态尺度比较](../../continuity/prediction.md#逐点的尺度比较)，
$$
                  g_l\gtrsim (R/l) A^2\qquad(1\le l\le cR).
$$
用[首交三荷的共同角图](growth.md#保留三荷的共同角图)，$k\ne y$，$d=|k-y|_\infty$，$L=B_{d\wedge R}$，$g=g_a(k,y)$。按[同图平方数阶 (3)](../continuation/budget/response.md#同一张角图上的递推)，保留所有点腿的实际半径，$g^9\le C\widehat{z_k^3\bar z_y^3}$。这个特例也可对整数荷 $P=k-y$ 先取 $C(P)^4\le C(2P)$，再用 $C(P)^2C(2P)^2\le C(3P)C(P)$，即得 $C(P)^9\le C(3P)$。

平均后，取 $h=d\wedge(cR)$。对**三荷本身**用坐标反射 Cauchy 和轴向不增性，再用[钉点同号源 (2)](../reconnect/pin.md#钉点后的同号源)，有
$$
   \limsup_{\rm vol}\mathbb E_a g^9
     \lesssim \langle z_0^3\bar z_{he_1}^3\rangle
     \lesssim b_h^4/g_h
     \lesssim L^4 A^{-2}(d/R).                                    \tag{3}
$$
若 $h<d$，则 $h\asymp R$，$b_h\lesssim_c L$。这里没有使用非轴位移 $k-y$ 处的磁二点下界。

代回[三荷四阶矩 (4)](growth.md#保留三荷的共同角图)，$B=B_R$，$Z=\widehat{z_k^3\bar z_W^2\bar z_y}$，得到
$$
 \mathbb E_a[Zg]
   \le(\mathbb E_a Z)^{23/27}
             (\mathbb E_a Z^4)^{1/27}(\mathbb E_a g^9)^{1/9}
   \lesssim B^{26/27}L^{37/27}A^{-8/27}(d/R)^{1/9}
$$
于热力学上极限。把该式用于同一[首次相交](growth.md#逐对取第一次相交)，留盒、缺入步及 $k=y$ 各项不变，得 (2)。

## 指数

若 $x=p$ 则 (1) 显然。否则固定 $0<\delta<x$，可取上述纪录的子列使 $X_R=R^{x+o(1)}$。事实上先在任一达到上指数的二进列上取 $X_l/l^\delta$ 的历史最大处，所得下标趋于无穷，且仍达到上指数。因 $p\ge1$，代入 $B_l\lesssim_\eta l^{p-3+\eta}$ 后 (2) 的二进和由末档的同阶上界控制。令 $\eta\downarrow0$，
$$
       x\le6+\tfrac73(p-3)+\tfrac4{27}(3-x),
$$
即得 (1)。这条下界尚未推出 $p>3/2$。
