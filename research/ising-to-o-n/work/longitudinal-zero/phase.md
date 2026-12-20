# 从两种端场各选一根全纯轴

在[全纯梯度](fock.md)中，可以选取两个彼此不同的复坐标系，令每一端的散度都只需一根受本端场的复轴。对这根轴的整体相位速度，可以把所有正次数顶点中不接场端的连通分量完全删掉。这里的连通是底图在正次数顶点上的诱导图，不要求某条边实际被使用。以下给出有限图结论及在三维柱上的一个必要条件。

## 两个坐标系

有限二分图取二分号 $\eta_i=\pm1$，每条正耦合边两端异号。自旋为
$(T_i,Y_i,U_i,Z_i)\in S^3$，记 $x_i=T_i+\mathrm i\eta_iY_i,\ y_i=U_i+\mathrm i\eta_iZ_i$，$z_i=(x_i,y_i)$。给实单位向量 $a,b\in\mathbb R^2$，满足 $0<c=a\cdot b<1$，写 $s=\sqrt{1-c^2}$。两端的实场为 $\ell_i a+r_i b$，作用在 $(T_i,U_i)$ 上，$\ell,r\ge0$ 支撑不交。写 $B_{ij}=J_{ij}/2$，实际波函数和配分为
$$
 E=\exp\left(\sum_{\{i,j\}}B_{ij} z_i\cdot z_j
                    +\tfrac12\sum_i(\ell_i a+r_i b)\cdot z_i\right),
                  \qquad \mathcal Z=\|E\|^2 .
$$
内积取独立均匀球面先验，点积在复变量上双线性，实际律为 $|E|^2/\mathcal Z$。对一切全纯多项式取闭包，记投影为 $\Pi$，$M_{i,v}$ 是乘以 $v\cdot z_i$，$D_{i,v}=\partial_{i,v}-(\partial_{i,v}\log E)$。这里 $\partial_{i,v}$ 是相应的全纯方向导数。

左端选 $v=(a-cb)/s$，以 $(v,b)$ 为正交基，右端选 $w=(b-ca)/s$，以 $(w,a)$ 为正交基。第一根复轴的场分别是 $s\ell,sr$，第二根上的场均非负。两套坐标用的是同一个全纯空间，且各点两方向的 $D$ 只作正交变换，故全梯度的二次型完全相同。

令 $Y_i^v=v\cdot(Y_i,Z_i)$，$Y_i^w$ 同理。取
$$
        F=\Pi[(s\ell\cdot Y^v) E],\qquad
        G=\Pi[(sr\cdot Y^w) E],\qquad
        K_{ij}=\mathbb E Y_i Y_j .
$$
由 $v\cdot w=-c$ 及未受场平面的共同正交对称性，
$$
                    \langle F,G\rangle/\mathcal Z
                           =-cs^2\ell^{\mathsf T}K r .                \tag{1}
$$
这里投影不改变分离的交量，因为一个点的读数乘 $E$ 后投影掉的部分只在该点垂直于全纯空间，在其它点仍为全纯。各源均正交于 $E$。

## 正次数的支撑

任选一套基，以 $z_{i1},z_{i2}$ 表示新坐标，第一轴场写为 $2h_i$。下文只证明左端，即 $2h_i=s\ell_i$。对计数表 $n=(q_i,p_i)_{i\in V}\ge0$，$q_i$ 是第一轴次数，$p_i$ 是第二轴次数，$\nu_i=q_i+p_i$。令 $e(n)$ 为 $E$ 的单项式系数，负指标处取零。全纯单项式正交，模方及次数概率为
$$
   W(n)=\prod_i\frac{q_i!\,p_i!}{(\nu_i+1)!},
          \qquad \mathbb P(n)=W(n)e(n)^2/\mathcal Z .
$$
设 $\chi_i(n)$ 指示 $i$ 在 $\{j:q_j>0\}$ 诱导图内连接至某个 $h_j>0$ 的点。若 $q_i=0$ 则取零。用 $\delta_i$ 表示给 $q_i$ 增加一次。第一坐标上的乘法与梯度简记为 $M_i,D_i$。给定全纯向量 $V_i$，其系数为
$$
      V_i(n)=\eta_i\frac{q_i+1}{\nu_i+2}
                                 e(n+\delta_i)\chi_i(n+\delta_i).
$$
则有
$$
 \boxed{\quad
    \sum_i D_i^* V_i
       =\sum_i\eta_i h_i (M_i-M_i^*)E=\mathrm i F,\qquad
   \frac{\|V_i\|^2}{\mathcal Z}
       =\mathbb E_{\mathbb P}\left[\frac{q_i}{\nu_i+1}\chi_i(n)\right]
       \le\mathbb P(\chi_i=1).
 \quad}                                                             \tag{2}
$$

事实上 $\partial_i^*=M_i(N_i+2)$，$M_i^*=(N_i+2)^{-1}\partial_i$，$N_i$ 是两轴总次数。故 $\sum_i\partial_i^* V_i$ 在 $n$ 的系数是
$$
                   e(n)\sum_i\eta_i q_i\chi_i(n).
$$
由指数式求导，
$$
 q_i e(n)=h_i e(n-\delta_i)
                   +\sum_j B_{ij}e(n-\delta_i-\delta_j).
$$
场项非零即有 $\chi_i=1$；每个非零边项都有 $q_i,q_j>0$，故 $\chi_i=\chi_j$，二分号相反，两向作用相消。于是只留下 $\sum_i\eta_i h_i e(n-\delta_i)$。另一方面，
$$
 \bigg[\sum_{ij} B_{ij}M_j^*V_i\bigg](n)
  =\sum_{ij} B_{ij}\eta_i
       \frac{(q_i+1)(q_j+1)}{(\nu_i+2)(\nu_j+2)}
               e(n+\delta_i+\delta_j)\chi_i(n+\delta_i+\delta_j)
  =0 .
$$
仍因同时增加的两点相邻，故两个指示相等。最后 $h_i V_i=\eta_i h_i M_i^*E$，因为在该点加一次后必已接场。合并即为 (2) 第一式，第二式直接移指标。所有计算都可在次数截断后取极限，因 $V_i$ 的系数由 $M_i^*E$ 的绝对系数控制，固定有限图上有各次多项式加权的阶乘尾。

这个消去在第二个等式中需要的是底图邻接。仅仅当某个配对中实际使用了边 $ij$ 才让两指标相等，尚不能逐项作同样的消去，因 $e(n+\delta_i+\delta_j)$ 包含所有匹配。

## 距离平方

设图逐层最近邻，内带 $I$ 有 $n\ge32$ 层，与两端的支撑均不交，且 $J_{ij}=J^0_{ij}\rho_i\rho_j$，$0<\rho_i\le1$，$\sum_j J^0_{ij}\le J_*$。分别在两套坐标系中按 (2) 取次数律及指标，以上标 $L,R$ 区分，令
$$
       A_L=\sum_{i\in I}\rho_i\,
         \mathbb E_{\mathbb P^L}
                        \left[\frac{q_i}{\nu_i+1}\chi_i^L(n)\right]
$$
及右端对应的 $A_R$。则
$$
          \boxed{\qquad
                cs^2 n^2\,\ell^{\mathsf T}K r
                    \le C(J_*)\sqrt{A_L A_R}.
          \qquad}                                                    \tag{3}
$$
这里 $n$ 作为层数时与次数表区分。应用[全纯梯度的距离比较](fock.md#两个全纯测试的必要代价)，其中的两个源换为 (1)。该比较的证明只用共同梯度、源正交于 $E$、源的一次梯度支在相应端的一步邻域，及所列两步交换子。共同梯度已有说明。任意实场向量只改变 $D$ 的常数项，故交换子公式不变，源的梯度支撑也由同一乘法交换子给出。按[带半径的版本](fock.md#原柱上的判据)在内带取速率 $\rho_i^{-1}$，外侧速率趋于无穷。用 (2) 的两个散度解分别控制两个负一次范数，其中向量沿各自选的那根轴取值。两轴未必正交，内积左边须取绝对值，由 (1) 正好得到 (3)。

## 在自由柱上

在[双端显著样本](../infrared/hodge.md#两个不同平面的整体旋转)中，将原两端的方向改为
$$
                   a_0 X+b_0 a,\qquad a_0 X+b_0 b
$$
而 $a,b$ 位于 $(T,U)$ 平面，$a_0,b_0>0$ 固定且 $a_0^2+b_0^2=1$。该处的抽样证明不变，因仍只有三根受场轴，$X$ 分量一样，使用容量和实向量场比较时均不需要两根平面向量正交。仍得其 (6) 的界，以下用 $K^0$ 表示实际柱上的横核，$L,R$ 是该文两端原标量场表。给定 $T,Y,U,Z$ 四坐标之外的全部自旋分量，余半径为 $\rho_i$，几乎必然严格正。归一后在上述四分量图上取
$$
                 \ell_i=b_0\rho_i L_i,\qquad r_i=b_0\rho_i R_i .
$$
用横线表示对所给定的环境平均，由 (3) 及 Cauchy 得
$$
        \overline{A_L}+\overline{A_R}
                  \ge c' n^2 \gamma,\qquad
                 \gamma=L^{\mathsf T}K^0R.
$$
另一方面，左轴单点均值按 $v$ 方向取，实际柱中恰为 $b_0 s(K^0 L)_i$，因为右端无此方向的场，整体转至 $Y$ 即得。右轴同理。故若固定中心异常，便必须有
$$
 \frac{\overline{A_L}+\overline{A_R}}
             {\sum_{i\in I} (K^0(L+R))_i}\ \ge c'' b_n
                   \ \longrightarrow\ \infty .                       \tag{4}
$$
所以若在该批图上能把正次数诱导图的这笔加权连通量按两端一阶磁化控制，便可排除异常。式 (2) 的指示可逐环境取值于零、一，但 (4) 所需的是其概率上界，并未由点态有界性得到。
