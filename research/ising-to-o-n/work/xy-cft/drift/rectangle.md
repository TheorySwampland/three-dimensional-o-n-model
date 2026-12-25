# 四个任意位置上的点裂多项式

**研究推导，待复核。** 取[点裂根等重](path.md)的非高斯、伸缩协变场，假设 $a=b_2$。在四个互异位置 $x,u,y,v$，给正腿振幅 $X,U$ 和负腿振幅 $Y,V$，记同号点裂得到的四变量函数为 $H(X,U;Y,V)$。令
$$
 \begin{aligned}
 L&=G_{xy}XY+G_{xv}XV+G_{uy}UY+G_{uv}UV,\\
 P&=G_{xy}G_{uv},\qquad Q=G_{xv}G_{uy},\\
 S&=\langle Z(x) Z(u)\bar Z(y)\bar Z(v)\rangle .
 \end{aligned}
$$

## 两个秩 $d$ 的正交投影

有 $d$ 个非负数 $k_i$，只依赖四个位置及两组分法，满足
$$
  \boxed{\quad H(X,U;Y,V)=
      \prod_{i=1}^d\left(1+L/d+k_i XUYV/d^2\right) .\quad}           \tag{1}
$$
并且
$$
 \begin{split}
  (\sqrt P-\sqrt Q)^2\le k_i&\le(\sqrt P+\sqrt Q)^2,\\
  \bar k=\frac1d\sum_i k_i&=d S-(d-1)(P+Q)\le P+Q .
 \end{split}                                                         \tag{2}
$$
设 $A_d$ 为最高同号点裂，则
$$
  \begin{aligned}
  \langle A_d(x) Z(u)\bar A_d(y)\bar Z(v)\rangle
                         &=b_d G_{xy}^{d-1}\bar k,\\
  \langle A_d(x) A_d(u)\bar A_d(y)\bar A_d(v)\rangle
                         &=b_d^2\prod_i k_i\le b_d^2\bar k^d .
  \end{aligned}                                                       \tag{3}
$$
末式取等当且仅当 $k_1=\cdots=k_d$。同一等式也等价于 (1) 为一个双线性加四次多项式的 $d$ 次幂。这里尚未证明这个四点层次的等幂。

## 证明

由[多处点裂](joint.md)，$H$ 是整函数，保留实部正时的稳定性。先固定非负 $Y,V$，记
$$
           p=(G_{xy}Y+G_{xv}V)/d,\qquad
           q=(G_{uy}Y+G_{uv}V)/d.
$$
由[单端分解](collision.md#一端取点另一端保留全部磁腿)和[等根](path.md)，$H(X,0;Y,V)=(1+pX)^d$，$H(0,U;Y,V)=(1+qU)^d$。单端公式对分居不同方向的点仍成立。可先取负窗得到积分恒等式，再由[多处点裂](joint.md)传到指定点。

先用[三变量行列式](linear.md#一团的一次截断)的有限逼近 $\det(I+XA+UB)$。$A,B$ 均半正定。按上述两条轴的根收敛，若 $p,q>0$，$A$ 的前 $d$ 枚特征值趋于 $p$，余迹趋零，因为总迹趋于 $dp$。$B$ 同理。故极限中可将二者换成 $pE,qF$，$E,F$ 为秩 $d$ 正交投影。具体地，取各自前 $d$ 个谱方向，替换的迹范数误差趋零，行列式在紧集上的误差也趋零。后一句可将误差写成奇异值向量之和的秩一扰动，逐次改变行列式时的余子式算子范数至多为 $\prod_j(1+\sigma_j)\le e^{\sum_j\sigma_j}$，其中 $\sigma_j$ 为原增量矩阵的奇异值。

设 $E,F$ 的两个标准正交标架之间的内积矩阵为 $T$。用 $\det(I+AB)=\det(I+BA)$ 换为 $2d$ 阶块矩阵，再取 $T$ 的奇异值 $\rho_i$。抽子列得
$$
      H(X,U;Y,V)=
          \prod_{i=1}^d\big(1+pX+qU+p q(1-\rho_i^2)XU\big),
              \qquad 0\le\rho_i\le1 .
$$
因此 $H$ 的正腿各自次数至多 $d$，交换两侧也如此。交换后得到另一种分解，其中 $1+L/d$ 不变，二次余项为 $YV$ 乘一组依赖 $X,U$ 的系数。

固定四个正振幅，令正振幅同时乘实参数 $z$。在两种分解中第一个共同因子为 $1+z L/d$，其余各项均乘 $z^2$。除以共同因子的 $d$ 次幂，用 $z^2/(1+zL/d)$ 的多项式系数比较，得到两种二次余项的多重集相同。再除以 $XUYV$，一边只依赖 $Y,V$，另一边只依赖 $X,U$，故这组数是常数。改用 $k_i/d^2$ 记之，得到 (1)。非负性和 $k_i\le d^2pq/(YV)$ 已知，对 $Y/V$ 取下确界给 (2) 上界。

还可让 $Y,V$ 为有号实数。因 $H$ 在全部振幅进入开右半平面时非零，(1) 的每个因子也有此性质。取 $Y,V$ 在纯虚轴，即用 $\mathrm iY,\mathrm iV$，再取 $X=U=-\mathrm i z$，从开右半平面逼近负侧两振幅。对 $\Im z>0$，所得实系数二次式
$$
       1+z(p+q)+z^2 k_i YV/d^2
$$
无根，常数一排除恒零。类似地，固定 $Y,V>0$，允许正侧取 $X=-\mathrm i z$、$U=-\mathrm i w$，则 $1+p z+q w+k_i YV zw/d^2$ 在两变量上半平面无根。为取得下界，改将 $X,V$ 同时取 $-\mathrm i z,-\mathrm i w$，$Y,U$ 取 $\mathrm i y,\mathrm i u$，其中 $y,u$ 任意实数。所得二变量式
$$
      1+G_{xy}y z/d+G_{uv}u w/d
         +G_{uy}(-uy)/d+(-G_{xv}/d+k_i yu/d^2)zw
$$
保持稳定或恒零。实多仿射式 $a+bz+cw+ezw$ 稳定要求 $bc-ae\ge0$，从其关于 $z$ 的根的虚部可直接看出。置 $h=yu/d$，即得
$$
       G_{xv}+ (P-Q-k_i)h+G_{uy} k_i h^2\ge0\qquad(h\in\mathbb R).
$$
故 $(P-Q-k_i)^2\le4Q k_i$，即 (2) 的两个界，包括 $k_i=0$ 的情形。

最后比较 (1) 中 $XUYV$、$X^d UY^d V$ 和 $(XUYV)^d$ 三项，使用 $b_d=(d!)^2/d^d$，得 (2) 的均值和 (3)。均值上界由 $S\le P+Q$。这个推导把真正的四点分裂限为一组非负数的离散程度，没有假设每一项分别来自一份独立场。
