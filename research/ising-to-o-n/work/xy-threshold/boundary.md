# 只在盒外施场时的边界响应

以下给出[纯荷二响应](quadrupole.md)的边界限制，也给出不选子列的正场版本。考虑三维最近邻铁磁单位圆，自由立方盒热力学极限。记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$\Gamma_R=Q_R\setminus Q_{R-1}$。用 $\mu_h$ 表示齐次纵场 $h$ 的态，$\mu_{R,h}$ 表示只在 $Q_{R-1}$ 外保留该场的态。记
$$
 M=\mu_h X_0,\qquad H_0=\mu_h\cos2\theta_0,\qquad
 G(x)=\mu_0(z_0\bar z_x),\qquad K(x)=\mu_0(z_0^2\bar z_x^2),\qquad
 X_R=\sum_{x\in Q_R}G(x),\qquad Y_R=\sum_{x\in Q_R}K(x).
$$
令 $\rho_{R,h}$ 为 $(\mu_{R,h}+\mu_{R,-h})/2$ 限制在 $\Gamma_R$ 上相对于零场的密度。

## 结论

存在正常数 $c,C$，只要 $R\ge2$ 且
$$
          hM(X_{2R}+M^2 R^3)\le c H_0,
$$
就有
$$
 \boxed{\qquad
 \mu_0[(\rho_{R,h}-1)^2]\ge
          \frac{H_0^2 R^3}{C Y_{2R}} .
 \qquad}                                                            \tag{1}
$$
因此若 $\beta_\chi<\beta<\beta_m$，可取 $R=\lfloor c_\beta/M\rfloor$，其中 $c_\beta>0$ 足够小。沿这组尺度有
$$
 \boxed{\qquad
 \frac{\mu_0[(\rho_{R,h}-1)^2]}
      {|\Gamma_R| H_0^2\log^2 R}\longrightarrow\infty .
 \qquad}                                                            \tag{2}
$$
此处不需要排除温度零测集。

在[局部响应极限](quadrupole.md)成立时，以 $F_{\Gamma_R}$ 表示 $\mathcal A$ 在 $\Gamma_R$ 上相对于 $\mu_0$ 的密度。则
$$
 \boxed{\qquad
 \mu_0[F_{\Gamma_R}^2]\ge\frac{|Q_{R-1}|}{Y_{2R}},
 \qquad
 \frac{\mu_0[F_{\Gamma_R}^2]}{|\Gamma_R|\log^2 R}\longrightarrow\infty .
 \qquad}                                                            \tag{3}
$$
因而这种带符号响应不可能具有按边界面积控制的平方范数。这里没有声称 $L^2$ 范数发散本身排除了局部条件方程。

## 撤去盒内的场

先在有限盒做场插值。在任意中间图中给点 $y$ 的场强求导，有
$$
 0\le\partial_{h_y}\langle \cos 2\theta_x\rangle
 =\operatorname{Cov}(\cos 2\theta_x,X_y)
 \le C M\,[G(x-y)+M^2] .
$$
左端由 Ginibre。对右端，把乘积拆成总荷为一和三的两个余弦，场边接到共同鬼点。荷一对应 $2x-y-g$，用[四腿配对](../switch/identity.md)给出 $2\langle s_x\cdot s_y\rangle\langle X_x\rangle$ 的上界。荷三对应 $2x+y-3g$，逐次抽出一条通往鬼点的开迹，给出 $6M^3$ 的上界，抽取见[各荷扇区](quadrupole.md#归一化与各荷扇区)，三个物理端可以不同。中间图点积由 Ginibre 和[正场响应](../lee/response.md)至多为 $G(x-y)+M^2$。撤去盒内场再取自由极限，得到对所有 $x\in Q_{R-1}$，
$$
 0\le H_0-\mu_{R,h}\cos2\theta_x\le C h M(X_{2R}+M^2R^3).
$$
在 (1) 的条件下，右端至多为 $H_0/2$。

给定 $\Gamma_R$，内盒条件律恰是零场的相同条件律。因此两场平均在整个 $Q_R$ 上的相对密度仍是 $\rho_{R,h}$。令 $S=\sum_{x\in Q_{R-1}}\cos2\theta_x$。零场旋转不变性给 $\mu_0 S=0$ 和
$$
 \mu_0 S^2=\tfrac12\sum_{x,y\in Q_{R-1}} K(x-y)
          \le\tfrac12 |Q_{R-1}| Y_{2R}.
$$
上面的撤场估计给 $\mu_0[(\rho_{R,h}-1)S]\ge H_0|Q_{R-1}|/2$，Cauchy–Schwarz 即得 (1)。在响应极限上直接用零场局部条件方程，得 $\mu_0[F_{\Gamma_R} S]=\mathcal A(S)=|Q_{R-1}|$，于是得到 (3) 第一式。

## 盒尺度与对数因子

在候选温度上 $H_0\gtrsim_\beta h/M$，见[归一化下界](quadrupole.md#归一化与各荷扇区)，而 $X_{2R}\lesssim_\beta R^2$。于是取 $R=\lfloor c_\beta/M\rfloor$，(1) 所需左端与 $H_0$ 的比至多 $C_\beta(c_\beta^2+c_\beta^3 M)$，可固定充分小的 $c_\beta$。

由[内壳求和及滑动界](field.md#先积分再选尺度)，$G(x)=o((|x|_\infty\log |x|_\infty)^{-1})$，一致于方向。又 $K(x)\le2G(x)^2$，故
$$
 Y_{2R}=o(R/\log^2R).
$$
例如 $\sqrt R$ 以内用 $G(x)\lesssim(1+|x|_\infty)^{-1}$，其余半径按上述小量求和。由此得到 (2) 和 (3)。

## 逐点揭示的限制

给 $\Gamma_R$ 任意固定次序，$\mathcal F_j$ 为前 $j$ 个自旋的记录。置 $U=(\rho_{R,h}-1)/H_0$ 或 $F_{\Gamma_R}$。则相应极限下
$$
 \frac{1}{|\Gamma_R|\log^2 R}
 \sum_{j=1}^{|\Gamma_R|}\mu_0\!\left[
    \left(\mu_0[U\mid\mathcal F_j]-\mu_0[U\mid\mathcal F_{j-1}]\right)^2
 \right]\longrightarrow\infty .
$$
这只是正交鞅增量的等式与 (2)、(3)。首项却有一致上界。对 $F_{\Gamma_R}$，首个投影恰是 $2\cos2\theta_x$，由单点归一及只含荷二即得。对只在盒外施场的两场平均，单点处奇荷为零，二荷至多为 $H_0$，四次及以上的所有正偶荷之和为 $O(M^4)$。最后一条可不使用随荷增长的阶乘常数。对总荷 $m\ge4$，给同点的 $m$ 条正腿预选四条，在差层把它们接到鬼点的四条开迹全部反向。按被选到的鬼点四腿集合分组，得
$$
 \mu_{R,h}(z_x^m)\le {m\choose4}\mu_{R,h}(z_x^4)\mu_{R,h}(z_x^{m-4}).
$$
固定该集合后反转可逆，配对分母不变。单点条件密度的第 $l$ 个 Fourier 矩绝对值至多 $C_\beta^{\,l}/l!$，直接由局部总场有界和 Bessel 展开即得。再用四腿归鬼点的 $4! M^4$ 上界并求和，得到所称结论。由 $M^4/H_0\to0$，首个投影一致有界。于是即使每个固定首点都只给出有界响应，完整边界的逐步增量仍须出现上述放大。
