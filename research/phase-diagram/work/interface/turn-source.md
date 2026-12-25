# 反号损失和把场转向任一侧的导数

**研究推导，待复核。** [每种冲突都有空轴](spare.md)中把反号损失估到正交位置，这次只用两根有场的轴。一根轴已有的外场可以任意混号。另一根轴的负号源同时转到正交位置时，每一段源向左转还是向右转可以独立选。反号的总代价由这些正交位置中的**任何一个**的一阶响应控制，损失至多一个对数。若正交位置的所有场在第二轴同号，则该响应反过来也由反号代价控制。

## 设定

在任意有限 $O(N)$ 铁磁球面图中取两轴 $X,Y$，$N\ge2$，保留任意实场 $g$ 在其余 $N-2$ 个方向。记 $Z(h,k)$ 为再加 $\sum_i(h_iX_i+k_iY_i)$ 后的配分，$m_X(h,k)$ 为各点 $X$ 的均值表。给定 $A,D\ge0$、任意实表 $B$，写
$$
      L=\log \frac{Z(A+D,B)}{Z(A-D,B)},\qquad
           H=1+\sum_i D_i .
$$
对逐点满足 $|b_i|\le D_i$ 的任意表 $b$，有
$$
    \boxed{\quad
       0\le L\le C\log(2+H)\ D\cdot m_X(A,B+b).
          \quad}                                                    \tag{1}
$$
另有
$$
    \boxed{\quad
       D\cdot m_X(A,|B|+D)
        \le\log \frac{Z(A+D,|B|)}{Z(A-D,|B|)} .
          \quad}                                                    \tag{2}
$$
$C$ 为绝对常数。各源强度均为指数中的值。若 $D$ 为空两式显然。

## 右半平面内没有零点

令 $z=e^{\mathrm i\theta}$，在圆上看
$$
     P(z)=Z(A+D\cos\theta,B+b\sin\theta).
$$
实际是把 $D_i$ 分成 $(D_i\pm b_i)/2$，各自转 $\pm\theta$。关于 $X+\mathrm iY$ 及其共轭的两组荷，系数为
$$
   \begin{aligned}
   2p_i&=A_i-\mathrm i B_i+(D_i+b_i)z^{-1}/2+(D_i-b_i)z/2,\\
   2q_i&=A_i+\mathrm i B_i+(D_i+b_i)z/2+(D_i-b_i)z^{-1}/2 .
   \end{aligned}
$$
所以在 $\operatorname{Re} z>0$ 均有非负实部。由[平面荷多项式逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，$P$ 有在此半平面无零点的 Laurent 多项式逼近 $P_m$。未接 $A,D$ 的点先加任意小的正 $A_i$ 再用 Hurwitz。各逼近在圆上实值，因可在该文的实系数对称逼近中代入以上两列荷。充分大 $m$ 时圆上严格正，且 $P_m,P'_m$ 在圆上一致收敛，来自穿孔复平面上的紧一致收敛。

因此可写
$$
                 P_m(z)=c_m\prod_{l=1}^{n_m}|z-\lambda_l|^2
                     \qquad (|z|=1),\qquad c_m>0,
$$
其中 $|\lambda_l|<1,\ \operatorname{Re}\lambda_l\le0$。确实乘以恰好消去负次幂的 $z^{n_m}$，常数项和最高 $2n_m$ 次非零，根关于单位圆反演成对，每对选内根。常数多项式允许空积。

令 $a_l=-\operatorname{Re}\lambda_l$，取
$$
                    v_l=\frac{2a_l}{1+|\lambda_l|^2}.
$$
则有
$$
   \begin{aligned}
      \log[P_m(1)/P_m(-1)]&=\sum_l\log\frac{1+v_l}{1-v_l},\\
      -\left.\partial_\theta\log P_m(e^{\mathrm i\theta})
                 \right|_{\pi/2}&=\sum_l\frac{2a_l}{|\mathrm i-\lambda_l|^2}.
   \end{aligned}                                                    \tag{3}
$$
后一项下界为 $\tfrac12\sum_l v_l$。对极限 $P$ 该导数恰为 $D\cdot m_X(A,B+b)$。

## 零点不能太靠近 $-1$

在 $|z+1|\le c/H$ 时，$P(z)$ 相对于 $P(-1)$ 是原实场正概率下一个复指数的平均，所增指数的模至多 $C H|z+1|$。这是直接用两列荷和 $|X_i+\mathrm iY_i|=1$。取足够小的绝对 $c$，则 $|P(z)/P(-1)-1|\le1/2$。因紧一致收敛，充分大 $m$ 时这里也无 $P_m$ 的零点。于是
$$
                 1-v_l=\frac{|1+\lambda_l|^2}{1+|\lambda_l|^2}
                                   \ge c^2/(2H^2).
$$
故 (3) 第一行至多 $C\log(2+H)\sum_l v_l$。送 $m$ 到无穷即得 (1)。

## 全正的转向

为证 (2)，取 $B\ge0,b=D$。若 $0<\arg z<\pi$，两列荷在允许相反方向共同转角后可以同时落在右半平面。具体地，所有源的方向角是 $0,\arg z,\pi/2$，在长度严格小于 $\pi$ 的一个区间内。把角中点移到零即可，$|z|^{\pm1}$ 因子不改方向。多项式逼近有两种荷总次数相等的性质，故该转角不改值。于是所有 $\lambda_l$ 还满足 $\operatorname{Im}\lambda_l\le0$。此时 $|\mathrm i-\lambda_l|^2\ge1+|\lambda_l|^2$，(3) 第二行至多 $\sum_l v_l$。用 $\log((1+v)/(1-v))\ge2v$ 后即得 (2)，且可多得一个 $1/2$。

## 双重冲突还差什么

在[四组纯色场](rank.md#允许的外图)中暂不放额外离散符号点。若 $A,D$ 是第一色正、负组，$B,C$ 是第二色正、负组，按 (1)
$$
  \log\frac{Z(A+D,B-C)}{Z(A-D,B-C)}
      \le C_0\log(2+H)
                   \inf_{|b|\le D}D\cdot m_X(A,B-C+b).
$$
而按 (2)，$D\cdot m_X(A,B+C+D)$ 至多是第一色单独冲突代价的一半。交换 $A,D$ 允许从另一侧求同一上界，交换两色也可做同一处理。仍需控制在让 $C$ 处反号后，最小的转向导数能增加多少。第二色反号可以显著减弱当地对第一色的抑制，故不能直接用转向前的导数替代。
