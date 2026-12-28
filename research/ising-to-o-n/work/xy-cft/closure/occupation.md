# 低速弧的每个局部方向律仍满足三点零锥条件

**原格推导，待复核。** C148 采用 [C147 (1)–(4)](curve.md#有界谱和读数) 的 $z,X,A,y,B$，特别 $S_0=P_0 S$ 是 $D_*(t_i)/a$ 的有界谱子空间在极限的像，$A(z)$ 作用于 $S_0$。取实际方向 $u(t)=V(t)/v(t)$，速度为零时任取一单位向量。取任一弱极限
$$
   \frac1a\int_{|z|\le c}\delta_{(z(t),u(t))}\,v(t)\,dt
                         \ \Longrightarrow\ dz\,\nu_z(du).
$$
写 $U(z)=\ker A(z)\subset S_0$，$T(z)=U(z)\cap (S_{\rm m}\oplus S_{\rm bot})$。

## 结论

对几乎处处的 $z$，$\nu_z$ 为概率，且
$$
 \boxed{\begin{aligned}
        X'(z)&=\int u\,d\nu_z,\\
       \operatorname{supp}\nu_z&\subset
             \{u\in T(z):|u|=1,\ B(u,u,u)=0\}.
 \end{aligned}}                                                     \tag{1}
$$
同一处另有
* 若 $\dim T(z)=1$，必有 $|X'(z)|=1$，$\nu_z=\delta_{X'(z)}$。
* 若 $\dim T(z)=2$，$B$ 在 $T(z)$ 上的二元三次式是一次式的立方，允许为零。非零时 $\nu_z$ 支撑在该一次式核中的两个单位向量。

每个上述 $(z,u)$ 支撑点都可以再选一列 [C145 (1)、(4)–(5)](level.md#结论) 的真实窗口，中心报告时刻 $t_j$ 满足
$$
        z(t_j)\to z,\qquad V(t_j)/v_j\to u,\qquad e_j/a\to y(z).
                                                                    \tag{2}
$$
这里 C145 的局部活动为 $|e_j|\asymp a$。即使 $X$ 恒定，也得到有真实速度的近核方向，同时满足 (1)。还必有 $\dim T(z)\ge2$ 于这样的常值区间几乎处处。

## 先限制到核

边缘和重心式直接由 $dz=(v+s^{-8})\,dt/a$、$\int s^{-8}\,dt=o(a)$ 及 $X_i\to X$ 一致收敛。由 [C147 (4)](curve.md#有界谱和读数) 有
$$
            \frac1a\int_{|z|\le c}|D_*u/a|^2 v\,dt=o(1).
$$
这与 $D_*/a-A_i=O(1)$ 一起先将方向限制到 $S_0$，再对 $P_i D_*u/a$ 取极限得 $A(z)u=0$。又由[实际激发限制](../extended/excitation.md#结论)得 $u\in T(z)$。以下把[局部可达层](../occupation/subspace.md#在一个极限时刻取核)的降维用于这份极限律，需容许 $D_*/a$ 在 $S_0$ 外无界。

## 逐个密度点取短段

取共同的 Lebesgue 点 $z_0$，适用于方向球上可数稠密的连续测试的 $\nu_z$ 积分。另要求 $X,A$ 可微和 [C147 (3)](curve.md#有界谱和读数) 的同秩切向式。记 $U=U(z_0)$，$T=T(z_0)$。给 $d\downarrow0$，在 $|z-z_0|\le d/2$ 内取足够晚的原格段，依次对角化。该段的放大时间为 $\tau=a(t-t_L)\in[0,L]$，$t_L$ 是左端。置
$$
        W=V/a^2,\qquad M=D_*/a,\qquad
              f=(a^{-1}+\min(\tau,L-\tau))^{-8}.
$$
有
$$
 \begin{aligned}
    |\dot W+MW|&\le C a |W|^2+C f,\\
    \|\dot M+B(W)\|+\operatorname{dist}(W,S_{\rm m}\oplus S_{\rm bot})
                             &\le \epsilon |W|+C f ,
 \end{aligned}                                                      \tag{3}
$$
$\epsilon\to0$。确实 [实际矩阵](../extended/codazzi.md#结论) 和激发限制在整个缩邻域余量下成立，$w\le C v+\mathrm{tail}$。到原段两端的步距至少为 $c'a^{-1}(1+\min(\tau,L-\tau))$。所以指数尾乘 $a^{-3}$ 后仍可用 $f$。可选到
$$
       a+\sup |W|=o(d^{16}),\qquad
        \int_0^L |W|\,d\tau\sim d,\qquad
       \frac1d\int_0^L\delta_{W/|W|}\,|W|\,d\tau
                                      \Longrightarrow\nu_{z_0}.
                                                                    \tag{4}
$$

把 $M$ 在 $P_i$ 与余部上分块。交叉块共同有界，余部块可逆且逆范数趋零，$P_i$ 块在自然识别下趋于 $A(z)$，这些收敛对 $z$ 一致。故 $M$ 有一簇 $\dim U$ 个本征值为 $o(d)$，其余到零有固定正隙。该簇投影与 $U$ 的固定投影相差 $O(d)$。核实此处的次序。对固定小圆内的谱参数，先作余部的 Schur 补，有限块上的修正一致趋零，且交叉项带一个余部逆。故固定 $d$ 时围道积分给出投影以及乘 $M$ 的投影均趋于 $A(z)$ 的相应值。对 $A$ 在 $U$ 和其正交补作第二次分块。$U$ 块在该段一致为 $o(d)$，因为 $P_U A'(z_0)P_U=0$，两交叉块为 $O(d)$，补块有固定隙。于是低簇的特征值为 $o(d)$，投影改变量 $O(d)$，原格误差可先对每个 $d$ 各取到 $o(d)$。当某个补块为空便略去该次消元。

## 大本征值不进入慢方程的误差

取零簇正交标架 $Q:U\to S$，距包含为 $O(d)$。记 $W_1=Q^\mathsf T W,\ M_1=Q^\mathsf T M Q$。三簇分别为零、正、负，其投影和所取标架的导数均为 $O(\|\dot M\|)$，常数只用谱隙和维数。确实每个谱投影的微分只在跨簇块非零，按对易式相差一个跨簇本征值差的倒数。整个子段的矩阵变化由 (3)、(4) 至多 $O(d)$，可以用固定初始基投影再作 Gram 正交化。

于是 [谱隙外的两向控制 (5)–(6)](../mobility/axis.md#谱隙外的两向控制) 适用，得
$$
     |W-QW_1|\le C(|W_1|^2+p^{-8}),\qquad
      p=H+\min(\tau,L-\tau),\quad H=\min(a^{-1},(\sup|W|)^{-1/8}).
                                                                    \tag{5}
$$
为免需要 $\sup\|M\|$ 有界，在标架中正、负簇分别从左右传入。其流的范数至多 $e^{-c'|\tau-\tau'|}$，只用单侧谱隙。标架导数乘 $W$ 为 $O(|W|^2+f)$。其余论证在该页 (5) 取慢块全部向量，$\sup\|M_1\|=o(d)$，指数权取小于 $c'/4$。用 $|W|^2\le\sup |W|\cdot |W|$ 吸收加权上确界，再将平方代回两向积分，末端的指数衰减乘 $\sup|W|$ 用 $p^{-8}$，即得 (5)。

按 [O2 的压缩](../occupation/restrict.md#只带走慢簇) 和 [O7 的可达交集](../occupation/subspace.md#在一个极限时刻取核)，有
$$
 \begin{aligned}
          |\dot W_1+M_1 W_1|&\le C(|W_1|^2+p^{-8}),\\
          \|\dot M_1+B_U(W_1)\|+\operatorname{dist}(W_1,T)
                     &\le o(1)|W_1|+Cp^{-8}.
 \end{aligned}                                                      \tag{6}
$$
标架微分项用 $M Q=Q M_1$，故不含快簇上盖。距离项用固定的 $U$ 上到 $T$ 的距离至多为到 $S_{\rm m}\oplus S_{\rm bot}$ 距离的固定倍。由 (4)，$H^{-1}=o(d)$，所以
$$
       \int |W_1|\,d\tau\sim d,\qquad
       \sup(\|M_1\|+\sqrt{|W_1|}+p^{-1})=o(d).
$$
由 (5) 和 $Q$ 的偏移，归一方向律仍为 $\nu_{z_0}$。可对球上 Lipschitz 函数作一次正齐次延拓后直接用积分误差。

这正是 [O3 的长段列](../occupation/cone.md#任意重数)，故三次标量必为零，证明 (1)。若 $\dim T=1$，由 [O5 (3)](../occupation/sign.md#两端估计)，净积分的模与 $d$ 等价，给第一项加强。若 $\dim T=2$，由 [O8 (1)](../occupation/plane.md) 得第二项加强，否则两端的 $o(d)$ 量会控制整个长度。特别这两项加强只检查 $T$，允许 $U$ 的维数更大。

## 同一方向律内取真实窗口

方向积分也可用报告离散和，权为 $\ell v_j/a$。确实由 C147 (4) 及真实矩阵方程，$\int |V'|\,dt=o(a^2)$。对一次齐次延拓的方向测试直接控制固定步误差，$z$ 的步长也一致趋零。可先在 $|z|<c$ 的紧子段验证。

固定 $B_1>0$，排去 $w_j<s_j^{-P/2}$ 的位置，$P>6$，其权之和为 $o(1)$。对其余位置，有
$$
       \sum_j \frac{v_j}{a}\,
           \frac{\sum_{|k-j|\le B_1/a}v_k\Lambda_k}{a v_j}
                           \le \frac{C_{B_1}}{a^3}\sum_k v_k\Lambda_k
                                   =o(1).
$$
这里右侧用稍大子段，所取 $j$ 离两端有固定的 $z$ 余量。故在最终方向测度的任一支撑点均可选报告时刻逼近，同时使上述比值对每个固定 $B_1$ 趋零。每个所选 Lebesgue 点的 $\nu_z$ 支撑上的单位向量均给联合支撑点，由连续非负测试及局部平均即可。按 [C145 的逐点恢复](level.md#从平均平方恢复逐点方向) 得 (2) 及其全部窗口结论。
