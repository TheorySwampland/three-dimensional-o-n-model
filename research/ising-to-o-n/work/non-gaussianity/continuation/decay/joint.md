# 把普通盒和保留到最后的二荷必要条件

**研究推导，待复核。** 沿用[周期端点、选态、场单位及 W](../energy/README.md#模型和极限)。固定有限 $N\ge3$。记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，
$$
 \begin{gathered}
    a_R^2=X_R/R^3,\qquad m_R=R^3 b_R,\qquad
    B_R=\max_{1\le l\le R}(l/R)^\rho b_l,\qquad 24/11<\rho<3,\\
    Y_R=R^3 B_R^{11/5} a_R^{-6/5},\qquad
    T_R=\frac{m_R^{11}}{R^9 X_R^3}.
 \end{gathered}
$$
这里的 $Y_R$ 只在本页表示这个量。设 $d_R$ 为立方盒的单实色方差归一亏损。

## 结论

有
$$
 \boxed{\begin{gathered}
   d_R\lesssim \sqrt{B_R}+\min(1,Y_R^{5/33}),\\
   \neg\mathrm W\quad\Longrightarrow\quad
   \limsup_{R\to\infty}\frac{(R^3 b_R)^{11}}{R^9 X_R^3}>0 .
 \end{gathered}}                                                     \tag{1}
$$
第二行还可把半径限制在 $B_R=b_R$ 上。写 $\underline x=\liminf\log_R X_R$，上增长指数仍用 $x,p$。于是
$$
        \neg\mathrm W\quad\Longrightarrow\quad
        11p\ge9+3\underline x,\qquad p\ge9/8 .                        \tag{2}
$$
同一尺度的 (1) 强于分别问两个上增长指数。尤其若 $X_R=R^{2+o(1)}$，必要条件为 $p\ge15/11$。这里没有假定普通盒和的增长指数存在。

## 每个距离档单独加一枚小权重窗

取 $f=c_R\mathbf1_{Q_R}$，$c_R\asymp(R^3X_R)^{-1/2}$ 使 $G(f,f)=1$。用[角图估计 (1)](color.md#有限图上的不等式)第一行，固定 $R$ 和二进数 $M\ge16$ 后先送周期体积趋于无穷，留路盒取 $Q_{MR}$。按[单桥触面估计](../energy/cost.md#整条路径上的依概率估计)得
$$
 d_R\lesssim M^{-1}+\sum_i f_i H_i^{7/6}
            +\sum_{i\in Q_{MR}} F_3(i;f)^{4/5} F_4(i;f)^{1/5} ,
                                                                    \tag{3}
$$
$F_k(i;w)=\nu(z_i^k\bar z_w^k)$，$H_i=F_2(i;f)$。由[盒内一访 (2)](../../twoplane/average.md#结论)，$H_i\lesssim B_R$ 在 $Q_{8R}$ 上成立，因可把端窗换成大固定倍数的盒。又 $H_i\le 2 G(i,f)^2$，故 $\sum_i f_i H_i^{7/6}\lesssim B_R^{2/3}\lesssim \sqrt{B_R}$。

以下只在 (3) 最后一项中加窗，各档独立选择，出盒估计仍用原窗。取 $L=qR$，$q\ge8$ 为二进数，$L<|i|_\infty\le2L$。另将 $Q_{8R}$ 作为 $q=1$ 档。写 $r=X_L/X_R$，
$$
      F=f+q^{-6}U,\qquad U=c_R\mathbf1_{Q_{16L}} .
$$
有
$$
   G(i,F)\gtrsim q^{-6} r a_R,\qquad
   F_2(i;F)\lesssim q^{-3}r B_L .                                    \tag{4}
$$
第一式用 $i+Q_L\subset Q_{16L}$。对第二式，$q\ge8$ 时两根原窗腿离 $i$ 均在 $L$ 档。由[同档逐点界 (3) 后一段](../../twoplane/average.md#从近端换到一座可平均的盒)及[轴值与盒和](../../../large-charge/tensorhardy.md#轴值和与盒内和)，
$$
 H_i\lesssim \|f\|_1^2\, (X_L/L^3) B_L
                    \lesssim q^{-3}r B_L .
$$
另一方面 $F_2(i;U)\lesssim q^3 r B_L$，由盒内一访和两盒方差比。这里用了 $B_{16L}\le B_L$ 及[盒和固定倍率比较](../../../continuity/endpoint.md#定理)。混合项中把 $f$ 放大成 $U$，因平衡荷矩逐项非负，上界为
$H_i+(2q^{-6}+q^{-12}) F_2(i;U)$，得 (4)。$q=1$ 档直接用大盒上界。

先用正性把 $F_3,F_4$ 的全部端腿换成 $F$，再用[同号偏导比较](../../reconnect/pin.md#钉点后的同号源)，即 $F_k(i;F)/k!$ 关于 $k$ 对数凹。不要求 $F$ 已归一。于是
$$
 \begin{aligned}
 \sum_{i\text{ 在该档}} F_3(i;f)^{4/5}F_4(i;f)^{1/5}
     &\lesssim \sum_{i\text{ 在该档}}
                     F_2(i;F)^{11/5} G(i,F)^{-6/5}\\
     &\lesssim Y_R\,q^{18/5}\frac{X_{qR}}{X_R}
                      \left(\frac{B_{qR}}{B_R}\right)^{11/5}.
 \end{aligned}                                                       \tag{5}
$$
最后一行的 $q$ 次幂是 $3-33/5+36/5$。这是保留较小尺度普通盒和的关键。把 $G(i,f)$ 直接用 $H_i^{1/2}$ 下控就会退回[原来的 $8/5$ 次幂](color.md#有限图上的不等式)。

由 $b_l$ 轴向不增，$B_{qR}\le B_R$。又 $X_{qR}/X_R\lesssim q^2$。把 (5) 在 $q\le M$ 上求和得 $O(Y_R M^{28/5})$。$Y_R$ 充分小时取 $M\asymp Y_R^{-5/33}$，否则用 $d_R\le1$。这就证明 (1) 第一行。

## 从包络回到单一半径

由 $b_R\lesssim g_R\lesssim R^{-1}$ 知 $B_R\to0$。如有非 Wick 子列，[单窗判据](one.md#一个预先固定的体窗即可)给出无穷多次 $d_R\ge c$，故 $Y_R\gtrsim1$。对取得包络的 $l$ 有 $B_l=b_l$ 及
$$
       Y_R^5=(l/R)^{11\rho-24}(X_l/X_R)^3\, T_l .
$$
由于 $11\rho-24>0$，有界的 $l$ 不可能支撑正下界，故可取 $l\to\infty$ 且 $T_l\gtrsim1$。这证明 (1)。由 $m_l\lesssim X_l$ 得 $T_l\lesssim m_l^8/l^9$，故 (1) 还给出 $\limsup l^{15/8} b_l>0$。对 $T_l$ 和 $m_l$ 分别取增长指数给 (2)。

本页给出的是截断四点非零所需的量级。即使 (1) 的比值发散，也不能用 (3) 反向推得四点亏损。
