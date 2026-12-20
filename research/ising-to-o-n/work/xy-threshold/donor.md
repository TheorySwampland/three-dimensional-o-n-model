# 磁化四次方的温度积分与两组供体

考虑三维最近邻单位圆铁磁的自由立方盒热力学极限，取指数中的齐次纵场 $h>0$。记 $M=M_\beta(h)$，$\chi=M/h$，$F(x)=\langle s_0\cdot s_x\rangle_{\beta,h}$，$G(x)=F_{\beta,0}(x)$，$X_r=\sum_{|x|_\infty\le r} G(x)$，
$$
 \Delta(x)=F(x)-G(x),\qquad \Delta=\Delta(e_1),\qquad h_n=2^{-n}.
$$
以下为研究稿，尚待复核。

## 倒数和转为场强可和性

对每个 $a>\beta_\chi$，
$$
 \boxed{\quad
 \sum_{n\ge1}\frac{h_n}{M_a(h_n)^3}
 +\int_0^{1/2}\frac{h}{M_a(h)^3}\,\frac{dh}h<\infty .
 \quad}                                                               \tag{1}
$$
从而对每个 $b>a$，
$$
 \boxed{\quad
 \int_a^b\!\left[
  \sum_{n\ge1}\frac{\Delta_\beta(h_n)}{M_\beta(h_n)^4}
  +\int_0^{1/2}\frac{\Delta_\beta(h)}{M_\beta(h)^4}\,\frac{dh}h
 \right]d\beta<\infty .
 \quad}                                                               \tag{2}
$$
在 (1) 的证明中只需考虑 $a<\beta_m$ 的情形和有序区的内部。若 $a=\beta_m>\beta_\chi$，先略降 $a$ 即可。若 $a>\beta_m$，磁化的正下界直接给出 (1)。

取 $\beta_\chi<a<\beta_m$，在此温度置 $r=2^k$，$t_k=(r^3X_r)^{-1/2}$。由于 $X_r\le X_{2r}\le C X_r$，$t_{k+1}/t_k$ 落在 $(0,1)$ 的固定紧子区间。对 $t_{k+1}\le h\le t_k$，由[盒内场下界](../lee/equation.md)和位置比较，
$$
 M_a(h)\ge c h X_r,\qquad
 \frac{h}{M_a(h)^3}\le C\frac{r^3}{X_r^2}
 \le \frac{C}{r^3 G(r e_1)^2}.
$$
最后一步用 $Q_r$ 内的一范数球。每段含有有界多个二进场强且对数长度有界，按[二点的倒数和](../infrared/inverse.md)求和即得 (1)。

记 $P_\beta(h)$ 为从零场到 $h$ 的单位体积增压。由[温度积分](../lee/pressure.md#压强预算)，$hM/2\le P_\beta(h)\le hM$，对 $\beta$ 绝对连续，几乎处处导数为 $3\Delta$。对每个 $h$，
$$
 \int_a^b\frac{\Delta_\beta(h)}{M_\beta(h)^4}\,d\beta
 \le \frac{h^4}9\big[P_a(h)^{-3}-P_b(h)^{-3}\big]
 \le C\frac{h}{M_a(h)^3}.
$$
于是 (1) 给出 (2)。这里保留了 $a$ 处的场下界，单独使用 $M_a(h)^3\ge ch$ 不能得到可和性。

## 在增压长度上必有放大

以下固定 $[a,b]\subset(\beta_\chi,\beta_m)$。对每个 $\beta$ 和 $h$ 置 $R=\lceil(hM)^{-1/3}\rceil$。存在常数 $A$，使得小场时
$$
 \frac12 M^2\le \inf_{|x|_\infty\ge A R}\Delta(x)\le M^2 .             \tag{3}
$$
事实上 $hR^3\asymp1/M$，以 $v=X_R/R^3$ 记盒平均，[盒内场下界](../lee/equation.md)给 $M\gtrsim\min(v/M,\sqrt v)$，即 $v\lesssim M^2$。由位置比较再用[轴上预测估计](../continuity/prediction.md#逐点的尺度比较)，固定充分大 $A$ 后，对这些 $x$ 有 $G(x)\le M^2/2$。而 $M^2\le F\le M^2+G$。

记 $R_n=R_\beta(h_n)$，$D_n$ 为 (3) 中间的下确界。对几乎每个 $\beta\in[a,b]$ 有
$$
 \boxed{\qquad
 \sum_{n\ge1}\frac{R_n^{3/2}\Delta_\beta(h_n)}{n D_n}<\infty
 \qquad}                                                            \tag{4}
$$
其中可略去有限首项。证明用
$$
 \int_a^b\frac{\Delta_\beta(h)}{\sqrt{h}\,M_\beta(h)^{5/2}}\,d\beta
 \le C\sqrt{\frac{h}{M_a(h)^3}},
$$
这次对 $-P_\beta(h)^{-3/2}$ 积分即可。右侧在二进场强上乘 $1/n$ 后由 (1) 和 Cauchy–Schwarz 可和，(3) 给出 (4)。当 $3/2$ 降为任意更小的固定幂时，可去掉 $n$，因为 $R_n\ge2^{n/3}$。

因此若在某个候选带的正测度温度集上，所有充分小二进场强都允许在 $A R_n\le |x|_\infty\le 2 A R_n$ 内找到一点满足
$$
 \Delta_\beta(x;h_n)\le C_\beta |x|_\infty^{3/2}\Delta_\beta(h_n),
$$
则该带不存在。只在正下密度的一组指标上满足也已足够。即使另有二点截断核的矩阵序比较，直接沿线使用平方三角不等式通常只产生二次幂，未给出这里所需的 $3/2$。

## 保留供体差的 Gram 矩阵

先取有限图上两组逐点场 $H,K$，其中 $H_x\ge |K_x|$。$C_H(p)$ 为整数荷 $p$ 的归一化 Fourier 矩，$F_H(i,j)=C_H(i-j)$，点兼记单位荷。对逐坐标模二相同的任意一组整数向量 $u$，有实向量 $v_u$ 满足
$$
 \langle v_u,v_v\rangle=C_H((u+v)/2) C_K((u-v)/2).
$$
取物理角为 $\alpha-\delta,\alpha+\delta$。每条键的指数为 $2J_e\cos(\nabla_e\alpha)\cos(\nabla_e\delta)$，场项为
$$
 (H_x+K_x)\cos\alpha_x\cos\delta_x+(H_x-K_x)\sin\alpha_x\sin\delta_x .
$$
全按非负系数作乘幂展开。两层分别插入 $e^{\mathrm i u\cdot\alpha},e^{-\mathrm i v\cdot\delta}$，给出复 Gram 矩阵。插入合成的两个物理荷是整数，故可按原角积分。矩阵元全实，取实化即可。对两组非负场用自由极限时，有限子矩阵的半正定性保留。

固定近邻 $i,j$，置 $d=i-j$，$u_x=2x-i-j$，$w=v_d-v_{-d}$，$V_x=(v_{u_x}-v_{-u_x})/2$。则
$$
 \begin{aligned}
 \|w\|^2&=2[F_H(i,j)-F_K(i,j)],\\
 \langle w,V_x\rangle&=F_H(x,j)F_K(x,i)-F_H(x,i)F_K(x,j),\\
 2\langle V_x,V_y\rangle
 &= C_H(x+y-i-j)F_K(x,y)-C_K(x+y-i-j)F_H(x,y).
 \end{aligned}                                                       \tag{5}
$$
最后一行记作 $\mathcal K(x,y)$。特别是矩阵 $\mathcal K$ 半正定，不要求每个矩阵元非负。与[单边供体测试](field.md#两个不同场的-gram-矩阵)相比，保留了第二项。再给所有格点共同的场端 $g$，可在 (5) 加入 $u_g=-i-j$ 这一行，对应 $F_H(g,i)=\langle X_i\rangle_H$，$C_H(g+g-i-j)=C_H(-i-j)$，$K$ 同理。比如得到
$$
 (\langle X_j\rangle_H\langle X_i\rangle_K-
   \langle X_i\rangle_H\langle X_j\rangle_K)^2
 \le [F_H(i,j)-F_K(i,j)] [C_H(i+j)-C_K(i+j)].
$$
在齐次场与零场的比较中，场端这一行本身不给梯度，以下使用有位置变化的两组供体。

## 近邻两端接收的同号双荷

在上述候选闭温带内取 $H=h,K=0,i=0,j=e_1$，$r$ 为沿轴首次有 $G(r e_1)\le M^2$ 的正整数。在[一束平行线的构造](field.md#沿一束线求和)中，取 $S$ 为各条线上越过 $M^2$ 后至 $Dr$ 的点，不含越界点本身。用那里的固定充分大 $D$，取
$$
 b_x=\frac{M^4}{F(x)F(x-e_1)},\qquad
 Q_\beta(h)=\frac{1}{r^3 X_r}\sum_{x,y\in S} b_x b_y\mathcal K(x,y).
$$
权重在 $[1/4,1]$ 内。由 (5) 和两条零场、正场的余弦比较，
$$
 \begin{aligned}
 0<Q_\beta(h)&\le \frac{1}{r^3 X_r}\sum_{x,y\in S} b_xb_y G(x-y)
   [C_h(x+y-i-j)-C_0(x+y-i-j)]\\
 &\le C M^4,\\
 \Delta&\ge c\frac{r M^8}{X_r Q_\beta(h)} .                            \tag{6}
 \end{aligned}
$$
确实，对每条线把 $b_x\langle w,V_x\rangle$ 相加，等于 $M^4$ 乘 $G/F$ 的末值减首值。首值与末值之差至少为正常数。共有至少 $cr^2$ 条线，因此 $|\langle w,\sum b_xV_x\rangle|\ge cr^2M^4$。Cauchy–Schwarz 即给出严格正性和最后一式。第一行上界只舍去 $-C_0(x+y-i-j)\Delta(x-y)$，第二行由[同号配对](../switch/identity.md)和 $\sum_{x,y\in S}G(x-y)\le C r^3 X_r$。

结合 (2)，在几乎每个候选温度上
$$
 \boxed{\qquad
 \sum_{n\ge n_0}\frac{r\,M_\beta(h_n)^4}{X_r\,Q_\beta(h_n)}<\infty ,
 \qquad r=r_\beta(h_n).
 \qquad}                                                            \tag{7}
$$
因此只要能在某个候选带的正测度温度集上，对正下密度的 $n$ 证明 $Q_\beta(h_n)\le C_\beta n M^4 r/X_r$，就能排除该带。这里可用 (6) 第一行的正权双荷增量代替 $Q$。这一判据用的是两组供体之间的差，尚缺对该差的上界。单用 (6) 的第二行只回到前述磁化五次方估计。
