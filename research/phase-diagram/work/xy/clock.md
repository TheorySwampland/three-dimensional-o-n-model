# 平面上的单臂时间与二次谐波

研究推导，待复核。取三维最近邻铁磁 XY 的自由态 $\mu$，设 $\beta_\chi\le\beta<\beta_c$。记 $U_v=\cos 2\theta_v=2X_v^2-1$。使用[单轴振幅上的两种单源律](../../../ising-to-o-n/work/xy-threshold/dormant/axis.md#结论) $\eta_o^X,\eta_o^Y$。它们分别是固定第一枚外腿在 $o$，把第二枚外腿 $b$ 送远，以 $X_oX_b,Y_oY_b$ 加权归一得到的振幅律。取[普通单臂](../../../ising-to-o-n/work/xy-threshold/arm.md)的时间 $T_v$，含各次访问分得的全部份额，写 $p_v=\sqrt{1-T_v}$。令
$$
       \Pi=\mathbb Z^2\times\{0\},\qquad D_R=[-R,R]^2\times\{0\}\cap\mathbb Z^3,\quad
       n_R=2R+1,\qquad S_R=\sum_{D_R} U_v,\quad L_R=\sum_{D_R}T_v,
       \qquad V=\sum_{x\in\Pi}\mu(U_oU_x).
$$
这里用 $[-R,R]^2$ 表示在面内取正方形，根 $o$ 为原点。

## 结论

对每个 $\lambda>0$，有
$$
            \boxed{\qquad
            \sum_{k\ge0}\mathbb E_o
                  \big[e^{\lambda L_{2^k}/n_{2^k}}-1\big]<\infty .
            \qquad}                                                 \tag{1}
$$
特别地 $L_R/n_R\to0$ 几乎必然，并且具有任意固定指数矩下的收敛。对 $\nu=\mu,\eta_o^X,\eta_o^Y$ 和每个实 $t$ 都有
$$
          \boxed{\qquad
             \nu(e^{t S_R/n_R})\longrightarrow e^{V t^2/2}.
          \qquad}                                                   \tag{2}
$$
更强地，给定几乎每条普通单臂，在余图 $\beta p_v p_w$ 的自由真空 $\mu^p$ 中亦有
$$
                   \mu^p\Big(\exp\frac{t}{n_R}\sum_{D_R}p_v^2 U_v\Big)
                       \longrightarrow e^{V t^2/2}.                \tag{3}
$$
所以三种振幅律及剩余真空在这里的归一化下均给出同一个中心高斯极限。这只比较面内总和。没有证明整个平面上未压缩的振幅记录等价。

## 局部易轴插入

以下在任意有限图零场各向同性模型中，只对有限集 $D$ 加 $u\sum_D U_v$，$u\ge0$。带此项的纵横二点分别记为 $P^u_{ab},K^u_{ab}$，$G_{ab}$ 为原模型点积。则
$$
  0\le P^u_{ab}-G_{ab}/2,\qquad 0\le G_{ab}/2-K^u_{ab},\qquad
  P^u_{ab}-K^u_{ab}\le 2u\sum_{v\in D}G_{bv}P^u_{av}.               \tag{4}
$$
前两项由振幅 FKG。末项把 $2uX_v^2$ 的两枚场腿拆开，从 $X_b$ 外腿沿普通边读。若先遇 $X_a$，改成 $Y$ 色恰给 $K^u_{ab}$。否则先到 $v$ 的一枚场腿，余下场腿与 $a$ 腿仍是两枚 $X$。该副本的编号和两种腿选择给系数 $4u$。取出这段路，逐点作[单纯形积分](ray.md#先披露所有场腿)，给余下两枚腿 $r_v r_a P_{va}^{u,r}$，这里改图还把 $2uX_i^2$ 的系数乘 $r_i^2$。由 Ginibre 至多为 $P^u_{va}$。取出路与余图真空的总权归一后为 $K^u_{bv}$，故用 $K^u_{bv}\le G_{bv}/2$ 即得。此证允许重合的外腿。令图增至全格，(4) 仍成立。

置 $M_D(u)=\mu\exp(u\sum_D U_v)$，$M_D^X,M_D^Y$ 分别改用 $\eta_o^X,\eta_o^Y$。在 (4) 中取 $a=o$ 再送 $b$ 远，由[固定平移比](../../../ising-to-o-n/work/xy-threshold/separation.md#二点的固定平移和好壳)，
$$
 M_D^Y(u)\le M_D(u)\le M_D^X(u),\qquad
 M_D^X(u)-M_D^Y(u)\le4u M_D(u)\sum_{v\in D}P^u_{ov}.               \tag{5}
$$

## 不损失对数的面内行和

以下取 $D=D_R$，$u=\lambda/n_R$。由[面增压的二阶展开](plane.md#结论)，对每个固定 $C$，$\sup_R M_{D_{2R}}(Cu)<\infty$。在 $D_{2R}$ 上施加同一扰动，记纵向二点为 $\widetilde P$。将 $D_R$ 分别平移到每个 $x\in D_R$ 后，再把扰动放大到 $D_{2R}$，Ginibre 给
$$
 \begin{aligned}
 n_R^2\sum_{v\in D_R}P^u_{ov}
 &\le \sum_{x,y\in D_{2R}}\widetilde P_{xy}\\
 &\le M_{D_{2R}}(2u)^{1/2}
                   \Big[\mu\Big(\sum_{x\in D_{2R}}X_x\Big)^4\Big]^{1/2}
 \le C_\lambda n_R^2\sum_{v\in D_{4R}}G(o,v).
 \end{aligned}                                                       \tag{6}
$$
第二步用 Cauchy 和 $M_{D_{2R}}(u)\ge1$。最后一步只需[同号四腿配对界](../../../ising-to-o-n/work/switch/identity.md)，把 $X$ 展成 $z,\bar z$ 后留下的项各有两枚正腿和两枚负腿，四次矩至多为二次矩平方的常数倍。

按 $g(r)=G(o,r e_1)$，由[内壳求和](../../../ising-to-o-n/work/os/temperature.md#结论)有 $\sum_r g(r)<\infty$。对 $R=2^k$ 求和，先按 $|v|_\infty$ 分壳，得
$$
 \sum_{k\ge0} \frac1{2^k}\sum_{v\in D_{4\cdot 2^k}} G(o,v)
          \le C\sum_{r\ge0} g(r)<\infty .                            \tag{7}
$$
(5)–(7) 因而给 $M_D^X(u)-M_D^Y(u)$ 的二进可和性，且在全部半径上趋零。对 $u<0$ 只需交换 $X,Y$。

## 带标记的时间与条件极限

给定普通臂，记
$$
                M_D^p(u)=\mu^p\exp\Big(u\sum_{v\in D}p_v^2 U_v\Big).
$$
由[完整单臂上的振幅公式 (4)](../../../ising-to-o-n/work/xy-threshold/dormant/residence.md#从完整单臂留下的真空读取奇矩)，
$$
      M_D^X(u)=\mathbb E_o[e^{uL_R} M_D^p(u)],\qquad
      M_D^Y(u)=\mathbb E_o[e^{-uL_R} M_D^p(u)] .                       \tag{8}
$$
第二式还用了余图真空的转角对称。对 $u\ge0$，$1\le M_D^p(u)\le M_D(u)$ 由 Ginibre。取两式之差即得 (1)。全部半径的推论可用 $2^k\le R<2^{k+1}$ 时 $L_R/n_R\le2L_{2^{k+1}}/n_{2^{k+1}}$ 得到。

对 $M_D(u)$，每点面增压上界给出 $\limsup_R M_D(u)\le e^{V\lambda^2/2}$。反向将 $D$ 铺成固定边长 $l$ 的方块，舍去余行列，各块取单独均值的乘积，由 Ginibre 是下界。在固定块 $B$ 的对数均值中取二阶项，得
$$
             \liminf_{R\to\infty}\log M_D(u)
                      \ge \frac{\lambda^2}{2 l^2}
                                    \mu\Big(\sum_{x\in B} U_x\Big)^2 .
$$
送 $l\to\infty$ 后即得真空极限。再用 (5)–(7) 证明 (2)。

对 (3)，将 (8) 的第二式移项可知
$$
             \sum_{k\ge0}\mathbb E_o
             [M_{D_{2^k}}(u_k)-M_{D_{2^k}}^p(u_k)]<\infty,
             \qquad u_k=\lambda/n_{2^k}.
$$
为取得全部半径上的条件极限，另用如下固定块论证。每个固定高度 $j$ 上，$\mathbb E_o T_v=A(v)/2\le G(o,v)/2$，故 (7) 也给出该层半径 $R$ 方块的总时间除以 $n_R$ 几乎必然趋零。可以对所有整数 $j$ 同时使用。固定上述 $l$，并给每块添厚度 $L$ 的三维邻域。对每个固定 $\epsilon>0$，除去占比趋零的块，其邻域内所有 $p_v^2$ 都至少为 $1-\epsilon$，因为邻域重叠有界。先只保留这些块的 $U$ 项，由 Ginibre 分块取乘积下界。每块各自把邻域外键删去，内部键强降到 $\beta(1-\epsilon)$，各插入系数降到 $u(1-\epsilon)$。得到固定块二阶下界，其中方差在此有限邻域图计算并乘 $(1-\epsilon)^2$。先令 $\epsilon\downarrow0$，再送 $L\to\infty$、$l\to\infty$，即恢复真空下界。用 $M_D^p(u)\le M_D(u)$ 收尾。所用满测集与 $\lambda$ 无关。
