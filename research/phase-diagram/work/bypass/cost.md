# 第二次抽样的对数费用，包括第一次抽到的小长度

研究推导，待复核。用[固定盒](block.md)的三维偶周期、实际长度 $r_i=\sqrt{a_i}c_i$、单位符号磁化以及 $g$。第一次抽样的 $a$ 律 $\lambda$ 满足[局部条件](tilt.md)。第二次给定 $a$，按[无场条件圆周](../enhancement/probe.md)抽 $c_i=|\cos\theta_i|$，记 $\nu_a$ 为此律。圆周两号块在边 $ij$ 上用非负有界确定耦合分别乘 $\sqrt{a_i a_j b_i b_j}$ 和 $\sqrt{a_i a_j (1-b_i)(1-b_j)}$，其中 $b_i=c_i^2$。单点势可以是 $(u a_i+v)b_i$，$u,v$ 在固定有界区间。最后计算 $g$ 的符号图仍用正紧区间的 $J_e$，场允许 $h$ 或 $h r_i$，$0<h\le1$。

固定 $p\ge1$、$d_*<\infty$，$0\le d\le d_*$，取足够大的固定立方体 $B$。写
$$
    F=g^{-d},\quad G=-F,\qquad
    A_i=1-\log a_i,\quad L_i=1-\log b_i,\quad
    C_i(a)=\operatorname{Cov}_{\nu_a}(G,b_i).
$$
对任意关于 $a$ 逐点递增的 $0\le H\le1$ 或 $H(a)=1/(\nu_a F)$ 有
$$
 \boxed{\quad
     \int H\!\sum_{i,j:\,|i-j|_1\le1} A_j^p
                     \operatorname{Cov}_{\nu_a}(F,L_i^p)\,d\lambda
                \lesssim\int H\sum_i C_i(a)\,d\lambda .
        \quad}                                                       \tag{1}
$$
右边在 $H$ 不读 $v$ 时即 $-\partial_v \lambda[H\nu_a F]$，在逐表归一时为 $-\partial_v\lambda(\log\nu_a F)$。这些导数不作用于计算 $g$ 的图。常数一致于有界的 $v$ 和充分大的周期。本式能与[有序改动 (1)](../enhancement/band.md#只付同阶的对数)配合。文末给出细节。

## 直接改动一个实际长度

写 $d\mu=H(a)\lambda(da)\nu_a(dc)$，$G_j^*$ 为将 $r_j$ 提到一后的 $G$，$\mathcal D_j=r_j\partial_{r_j}$。先证对任意一对 $i,j$ 有
$$
 \begin{aligned}
  \int A_i^p L_j^p\,\mathcal D_j G\,d\mu
     +\int A_j^p(G_j^*-G)\,d\mu
           &\lesssim\int\mathcal D_j G\,d\mu
              \lesssim\int H C_j\,d\lambda .                        \tag{2}
 \end{aligned}
$$
第一项直接用[固定盒的导数低端](block.md)，因 $A_i^p L_j^p\le C_\epsilon(r_i^{-\epsilon}+r_j^{-\epsilon})$。为处理第二项，记 $g_j^*$ 为同一替换后的 $g$，$P_j=(\mathcal D_j g)|_{r_j=1}$。有
$$
                 0\le G_j^*-G\lesssim d g^{-d-1} P_j .
$$
确实 $g_j^*-g\lesssim P_j$，将差乘两配分的积，也可直接对导数从 $r_j$ 积到一。$\partial_{r_j}g$ 乘配分平方后有非负幂系数，取在一处的值即可。$g$ 中的显式长度也满足这一性质。

在[分档证明](tilt.md#对数分档)中，权 $R$ 还可取 $H P_j$，因 $P_j$ 对其余各点的局部比较与 $\mathcal D_j g$ 完全一样，且不再依赖 $r_j$。于是
$$
  \int A_j^p P_j g^{-d-1}\,d\mu
       \lesssim\int P_j g^{-d-1}\,d\mu
       \le 2\int_{r_j\ge\epsilon_0} P_j g^{-d-1}\,d\mu
$$
对固定充分小的 $\epsilon_0>0$ 成立，最后一步用同一权下 $r_j^{-\epsilon}$ 的一致矩界。在 $r_j\ge\epsilon_0$ 有 $P_j\lesssim_{\epsilon_0}\mathcal D_j g$。说明后一处反向比较。两副本 Ising 展开中，先固定每点的半和或半差哪一个非零，再按每条边的奇偶性求和。非零作用项给 $\cosh(2K)$ 或 $\sinh(2K)$，$K$ 为当前边强，其余边无作用。两负号插入给符号幂，求和后只留偶次。将一颗星的参数至多增大固定倍，所有非负项都至多增大固定倍。显式长度的导数只需普通单图相同的奇偶展开。配分比始终有界。故第二项也得证。

对 (2) 末步，固定其余 $b$ 用一维协方差。单点条件律与 $\operatorname{Beta}(1/2,1/2)$ 一致可比，故
$$
         C_j(a)\gtrsim\nu_a[b_j(1-b_j)\partial_{b_j} G] .
$$
确实先按其余点分解协方差，余项由格条件非负。条件阈值协方差 $\operatorname{Cov}(\mathbf1_{b_j>t},b_j)$ 至少为 $c\sqrt{t(1-t)}$，由两份独立样本及 Beta 密度即得。在 $b_j\in[1/2,1)$ 用上面的固定倍星比较将 $\mathcal D_j G$ 控制在它于 $[1/4,1/2]$ 的值的常数倍内。又 $\mathcal D_j G=2b_j\partial_{b_j}G$。这证明 (2)。

## 条件密度的两端比较

先在固定 $a$ 的 $\nu=\nu_a$ 上工作，允许另乘 $1+b_i$ 并再归一。分出一点 $j$，以 $P_t$ 表给定 $b_j=t$ 后的其余表律，$0\le t\le1$，包括连续端值。记两块符号配分对数及单点势之和为 $A$。各 $P_t$ 有格条件，彼此密度比有常数界。由[单点混合导数的比较](../enhancement/sector.md#结论)，对 $k\ne j$ 有
$$
       0\le\partial_k\partial_j A(t,w)
                      \le C\partial_k\partial_j A(t',w) .
$$
将普通耦合换成含 $a$ 的值不会损失常数。$1+b_i$ 只改单点项。若 $U(w)$ 递增且不读 $b_j$，则
$$
         P_1 U-P_0 U\ \lesssim\ \operatorname{Cov}_\nu(U,b_j).
                                                                    \tag{3}
$$
事实上取 $s\in[1/4,1/3]$、$t\in[2/3,3/4]$。写 $D_z=dP_z/dP_s$，则 $\partial_k D_z=D_z\int_s^z\partial_k\partial_j A(l,w)\,dl$。因此
$\partial_k(D_1-D_0)\le C\partial_k D_t$。对 $P_s$ 用正关联，得到 $P_1U-P_0U\le C(P_t U-P_s U)$。$P_z U$ 不减，在以上两段用两份样本即得 (3)。

另需在原 $\nu_a$ 下比较
$$
       \operatorname{Cov}_{\nu_a}(F,L_i^p)
              \lesssim C_i(a)+\nu_a(L_i^p\mathcal D_i G).
                                                                    \tag{4}
$$
把上述条件位置换成 $i$，$f(r)=P_r G(r,w)$ 不减。对数协方差写为 $f'(r)$ 在 $[0,1]$ 上乘阈值核 $\operatorname{Cov}(\mathbf1_{b_i>r},-(1-\log b_i)^p)$ 的积分。高端 $r\ge1/4$ 的核由 $b_i$ 自身的阈值核控制。低端核至多 $C\sqrt r(1+|\log r|)^p$。$f'$ 中 $P_r\partial_r G$ 项因此由 (4) 末项支付。另一项 $\operatorname{Cov}_{P_r}(G(r,w),\partial_i A(r,w))$ 至多
$$
        C(P_{1/2}G(r,w)-P_r G(r,w))
                       \le C[f(1/2)-f(r)].
$$
这里沿用 (3) 的密度比梯度比较，基准取 $P_r$。低端核乘 $dr$ 至多是单点边缘的常数倍，故这一项积分至多 $C C_i(a)$。得到 (4)。各积分可先在开区间内求导，再以正核逼近端点，固定 $a$ 时的可积性由盒均值的场下界保证。

## 把第一张表上的小长度补回去

固定 $i,j$。证明
$$
             \int H A_j^p C_i(a)\,d\lambda
                 \lesssim\int H(C_i+C_j)\,d\lambda .                \tag{5}
$$
只处理 $a_j\le1/4$，其余直接成立。用 $a'$ 表只将 $a_j$ 提到 $[1/2,3/4]$ 中一点，记 $\nu'=\nu_{a'}$。对任意不读 $b_j$ 的递增函数 $U$，有
$$
       \operatorname{Cov}_{\nu_a}(U,b_i)
             \lesssim\operatorname{Cov}_{\nu'}(U,b_i)
                               +\operatorname{Cov}_{\nu'}(U,b_j).
                                                                    \tag{6}
$$
为证，写 $w=1+b_i$，下标 $w$ 表乘该权后归一。左边至多 $2[(\nu_a)_w U-\nu_a U]$。第一项不超过 $\nu'_w$ 在 $b_j=1$ 的条件均值，第二项不小于 $\nu'$ 在 $b_j=0$ 的条件均值。确实，固定旧表的任意 $b_j$，在第一个改动中，$j$ 处第一块实际长度只增不减，第二块则降到零。其余坐标的条件密度比随各 $b_k$ 不减，由两套铁磁符号配分的格条件和第二块的反向次序即可。第二个改动两序反过来。这个比较允许 $i=j$。

按 (3) 以 $\nu'_w U,\nu' U$ 替换两个端值，再对两均值作差，只须控制 $\operatorname{Cov}_{\nu'_w}(U,b_j)$。它至多为 $\operatorname{Cov}_{\nu'}(U,w b_j)$，由展开并舍去非负项得到。后者至多为 $\operatorname{Cov}_{\nu'}(U,b_i+2b_j)$，因为 $b_i+2b_j-w b_j$ 递增。证得 (6)。

现在取 $U=G_j^*$。先在 $\nu_a$ 的协方差中将 $G$ 换成 $G_j^*$，再用 (6)，最后在 $\nu'$ 的两份协方差中把 $G_j^*$ 换回用 $a'$ 读出的 $G$，得到
$$
 C_i(a)\lesssim
     \nu_a(G_j^*-G)+C_i(a')+C_j(a')+\nu_{a'}(G_j^*-G).
$$
这里 $G_j^*$ 在换表前后一致，两次误差均只需一阶差。乘 $H(a)A_j^p$，再将 $a'_j$ 在指定区间均匀平均。第一项由 (2) 控制，后三项用 $H(a)\lesssim H(a')$，两次 $a_j$ 条件密度的上下界，以及 $\int_0^{1/4}(1-\log t)^p\,dt<\infty$，最后一项再用 (2)，就得到 (5)。

对 (4) 乘 $H A_j^p$ 积分，用 (2)、(5) 并按有界度相加，证得 (1)。

## 耦合中的读法

固定不读 $v$ 的递增 $H$，令 $Z_v=\lambda[H\nu_a F]>0$。按 $H(\nu_a F)/Z_v$ 重权第一张表。再给定该表，沿[有序改动](../enhancement/band.md#只付同阶的对数)耦合 $F\nu_a/(\nu_a F)$ 与 $\nu_a$，低侧记为 $b^-$，$D_i$ 标记第 $i$ 点是否不同。低侧的 $1-\log b_j^-$ 的幂费用由该文 (1) 给出。另由同一证明的单点步骤，
$$
        \mathbb E[D_i\mid a]\le C C_i(a)/(\nu_a F).
$$
故任何 $j$ 的确定因子 $A_j^p$ 均可在此式直接乘入。由 (1) 和 (5)，
$$
      \mathbb E \sum_{i,j:\,|i-j|_1\le1}
                     D_i(1-\log(a_j b_j^-))^p
                  \lesssim -\partial_v\log Z_v.
$$
相同的耦合若按原 $\lambda$ 抽第一张表，则用 $H=1/(\nu_a F)$，右边改为 $-\partial_v\lambda(\log\nu_a F)$。这两种形式均已包括了改变 $c_i$ 时邻点的实际长度。
