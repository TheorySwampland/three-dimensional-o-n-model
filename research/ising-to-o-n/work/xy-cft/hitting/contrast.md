# 用相同的正场小盒取一份连通矩

**原格推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，记 $X_x=s_x^1$，$A_r=(E X_0 X_{r e_1})^{1/2}$。它与[轴单位 (1)](../aperture/kernel.md)只差固定倍数。取定 $k$ 个与零及彼此都互离的物理位置 $y_i$，$p_i$ 为 $R y_i$ 的最近格点。对每个 $i$，在 $p_i+Q_l$ 加同一个第一色正场，$l\gg1$，$\lambda_l=l^{-2}$。写 $m(J)$ 为只加 $J\subseteq\{1,\ldots,k\}$ 中各盒时原点的第一色均值。以下不使用 W。

## 结论

固定 $0<\delta<1$ 充分小，使半宽 $4\delta$ 的各窗及原点邻域互不交。置 $D=\lfloor\delta R\rfloor$，假设 $l/D$ 充分小。存在一份**只依赖 $l,D$ 的共同系数** $c_{l,D}$，$0<c\le c_{l,D}\le C$，使
$$
 \boxed{\quad
     \sum_{J\subseteq[k]}(-1)^{k-|J|}m(J)
       =A_R \left(c_{l,D}\frac{A_R}{A_l}\right)^k
         \left(
           \operatorname{cum}_0\left(\frac{X_0}{A_R},
                        \frac{X_{p_1}}{A_R},\ldots,\frac{X_{p_k}}{A_R}\right)
                         +O_{k,\delta}\big((l/R)^\sigma\big)\right).
       \quad}                                                       \tag{1}
$$
$\sigma>0$ 可依赖固定 $k$。有限多组位置只须一起选一枚 $\delta$。$\lambda_l=l^{-2}$ 已足够，亦可换成任意共同的更强正场，系数可随这一选择变。两层误差都在原格取，不要求任意正场小盒本身有共同的连续极限。

## 每盒只留一个系数

先把一盒移至零点，记
$$
      W=\frac{\exp(\lambda_l\sum_{x\in Q_l}X_x)}
                   {E_0\exp(\lambda_l\sum_{x\in Q_l}X_x)},\quad
      V=E_0[W\mid \partial Q_{8l}],\qquad
      U=E_0[X_0\mid\partial Q_{8l}]/A_l .
$$
条件中的集合表示其全部真角。$V,U$ 有共同上确界。对 $U$ 由[全正壁预测 (1)](../aperture/principal.md#两种真实预测)得到。对 $V$，给定任意壁角后用[全对齐比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)及指数展开，条件分子由给壁全正时上盖。
给壁全正等于沿壁加趋于无穷的正场。因此[两端的混合压强 (2)](../risk/background.md)以 $w=0$ 给
$$
           \|V\|_\infty
             \le \exp\big(2\log 2\ T(Q_l,\partial Q_{8l})\big)\le C .
$$
确实混合曲率 $u^{\mathsf T}K_{u+v}v$ 在两组正场同时加硬时只增不减，可把两组视作接到两枚端角的铁磁边，再用[曲率单调性](../../lee/phase/rayleigh.md)。最后用[全尺度标准柱上盖](../cofinal/bound.md)。

将 $\partial Q_D$ 锁成共同的自由角 $\theta$，所得零场律写为 $E_*$。令
$$
               c_{l,D}=\frac{E_*[(V-1)\cos\theta]}
                                  {E_*[U\cos\theta]} .
$$
分母按[两阶接线](../aperture/kernel.md#两阶接线)和给定内壁的 Markov 性与 $A_D/A_l$ 可比。两份读数都关于第二色反号不变。以 $Y_D$ 表外壁及其外的全部真角。由[内表的首荷主积 (4)](../aperture/kernel.md#内表的一项主积)，有 $|c_{l,D}|\le C$，并且对任意固定 $p<\infty$，
$$
 \begin{aligned}
   \left\|E_0[V-1-c_{l,D} U\mid Y_D]\right\|_p
        &\lesssim_p (A_D/A_l)(l/D)^\sigma,\\
       \left\|E_0[V-1\mid Y_D]\right\|_p
              +\left\|E_0[U\mid Y_D]\right\|_p
        &\lesssim_p A_D/A_l .
 \end{aligned}                                                       \tag{2}
$$
具体地，$V-1,U$ 均以真实边缘中心化。两份对锁壁的第一色系数恰被相除消去，第二色系数为零。对剩余的条件密度用 Hellinger 误差及 $V,U$ 有界，代价按[相对二荷幂 (1)](../aperture/kernel.md)即为第一式。第二式还用首荷密度上界。$V-1$ 无须对第一色反号为奇。

为核对下界，取 $z=3D e_1$。在 $Q_l$ 内把场强降至 $\lambda'_l=(l^3 A_l)^{-1}$。这是允许的，因为 $l A_l\to\infty$。磁化由 Ginibre 单调，减弱后的指数展开只保留一次项作下界，分母以 Wick 上盖。由固定倍率的轴值比较，
$$
            E_0[X_z W]\ge
             c\,\lambda'_l\sum_{y\in Q_l}E_0[X_z X_y]
                              \gtrsim A_D^2/A_l .
$$
另一方面由 (2)，
$$
            E_0[X_z W]=c_{l,D} E_0[X_z X_0]/A_l
                   +O\big((A_D^2/A_l)(l/D)^\sigma\big).
$$
此处同时给出 $Q_D$ 的壁和 $z$ 周围半宽 $D/2$ 的壁。两盒内部独立，第二盒中心预测为 $O(A_D)$。故当 $D/l$ 充分大时系数有正下界。

## 多盒与归一分母

给 (1) 的各盒分别平移同一套 $V_i,U_i$。原点以 $P_0=E_0[X_0\mid\partial Q_D]$ 表示，$\|P_0\|_\infty\lesssim_\delta A_R$。因为全部小盒及原点的壁互离，可以先给这些壁，再把各自读数换为给自己壁的预测。令
$$
         D_i=V_i-1,\qquad
         q=c_{l,D} A_R/A_l,\qquad
         Z_i=X_{p_i}/A_R,\quad Z_0=X_0/A_R .
$$
按 (2) 及有限次 Hölder，对各 $J\subseteq[k]$ 有
$$
 \begin{aligned}
       E_0\prod_{i\in J}D_i
          &=q^{|J|}\left(E_0\prod_{i\in J} Z_i
                           +O_{k,\delta}((l/R)^\sigma)\right),\\
       E_0[Z_0\prod_{i\in J}D_i]
          &=q^{|J|}\left(E_0[Z_0\prod_{i\in J} Z_i]
                           +O_{k,\delta}((l/R)^\sigma)\right).
 \end{aligned}                                                       \tag{3}
$$
第二式在估计时将 $Z_0$ 换为 $P_0/A_R$。各个原格点乘积的均值按同一套分离壁统一有界。特别无需 $Z_i$ 本身的二阶矩一致有界。

取有理函数
$$
        F(t)=\frac{E_0[Z_0\prod_{i=1}^k(1+t_i D_i)]}
                        {E_0\prod_{i=1}^k(1+t_i D_i)} .
$$
给定小壁后各 $W_i$ 的条件均值就是 $V_i$，故 $F(\mathbf1_J)=m(J)/A_R$。由 (3)，在 $|t_i|\le c_{k,\delta}/q$ 时分母离零且函数有一致上界。$q\to0$ 为固定正幂，故把交错和写成 Taylor 系数和，只有每个变量至少出现一次的项保留。总次超过 $k$ 的费用至多 $C_{k,\delta}q^{k+1}$。各变量恰一次时由 (3) 换成 $q Z_i$，费用 $O_{k,\delta}(q^k(l/R)^\sigma)$。在 $t_i^2=0$ 的代数中 $1+t_i q Z_i$ 正是指数，这个系数就是 $q^k\operatorname{cum}_0(Z_0,\ldots,Z_k)$。适当减小 $\sigma$ 得 (1)。

## 加上远处任意正场

若各 $m(J)$ 的试验还各自带有 $Q_L$ 以外的任意非负第一色场，所有小盒在 $Q_{L/4}$ 内，则 (1) 左边总误差至多另加
$$
                             C 2^k A_L .                            \tag{4}
$$
确实由[正场次可加](../../lee/response.md#正场与分离源)，原点均值增量不超过单独加远场的原点均值。后者至多是给 $\partial Q_{L/2}$ 全正时中心的磁化，由[全正壁比较](../aperture/kernel.md#两阶接线)上盖为 $C A_L$。不同试验的远处正场不必相同。
