# 新增边上的圈与对角行列式的删除律

**研究推导，待复核。** 沿用[对角行列式的极点](puncture.md)的三维最近邻、固定有限 $N\ge3$、周期磁化率端点、W、可积二荷牛顿纪录及增边方案。这里直接给出全轴物理删除和行列式删除的联合极限，包括新加的边、实际删量及末图磁场。一个结果是，对角行列式下可以在概率有一致下界的事件上，删去趋零的加权总平方半径，使末图磁方差在平均下趋零。加权总量的准确定义在下文。没有推出能在单张余图上恢复非退化的高斯律。

## 参数及结论

取原图非负磁窗 $\ell$ 和张量窗 $v$，后者已含 $1/m_R$。在 $J$ 上加 $\tau\ell\ell^{\mathsf T}$，$\tau=1-\delta$，保留自边。按所引页写
$$
   \kappa=N/2,\quad a=1+1/\kappa,\quad J'=J+\tau\ell\ell^{\mathsf T},
   \quad F=\sqrt\delta\,\ell,\quad H=\delta v/c_h,\quad
   x(T)=H\cdot T/2,\quad T_0=\sum_i H_i/N .
$$
对半径平方 $q$ 的图用 $M=\sum_i F_i s_i$，物理实轴不乘 $\sqrt2$。所有极限先取偶周期热力学及格距极限，再送 $\delta\downarrow0$。有重合的新增边带自己的一种记号，可在圈中逐边计数。

在 $J'$ 的真空上做[全轴物理删除](../saturation/loop/process.md)，剂量 $s>0$，每枚圈 $\gamma$ 以概率 $1-e^{-s x_\gamma}$ 独立删去，$x_\gamma=x(T^\gamma)$。得到余量 $q=\mathbf1-\sum_{D}T^\gamma$，$D$ 为被删圈表。只读 $D$ 后在 $q$ 上重抽零场自旋。记 $k_\gamma$ 为一枚圈所含的新增边数，
$$
       \Xi=\sum_{\gamma\in D,\ k_\gamma>0}
               \delta_{(\delta k_\gamma,x_\gamma)},\qquad
       L=x(\mathbf1-q).
$$
则
$$
   \boxed{\qquad
        (\Xi,L,M)\ \Longrightarrow\
        \bigg(\sum_j\delta_{(u_j,u_j)},\ \sum_j u_j,\
                          \frac{Z}{\sqrt{1+s}}\bigg),\qquad
       \nu_s(du)=\kappa(1-e^{-su})e^{-u}\frac{du}{u}.
           \qquad}                                                   \tag{1}
$$
其中 $(u_j)$ 是强度 $\nu_s$ 的 Poisson 表，$Z$ 是与之独立的 $N$ 维标准正态向量。点表使用有限测度的弱拓扑，包括总点数。允许在检验时乘 $M$ 的任意固定多项式。没有新增边的被删圈对 $L$ 的贡献趋零，其枚数不受此式控制。

对[对角行列式](puncture.md) $P(t)$，取 $s=a t$，在物理删除的被删表上再乘
$$
       W_t(D)=\prod_{\gamma\in D}
            \frac{a(e^{t x_\gamma}-1)}{e^{a t x_\gamma}-1}.
                                                                        \tag{2}
$$
零点因子取一。则 $\mathbb E W_t=e^{-tT_0}P(t)$。按此权归一的删除称为行列式删除。(1) 仍成立，只将 $\nu_s$ 换成
$$
       \nu^P_t(du)=(\kappa+1)
             \big(e^{-(1+t/\kappa)u}-e^{-(1+a t)u}\big)\frac{du}{u}.
                                                                        \tag{3}
$$
特别，行列式删除下的事件 $E$ 为没有一枚被删圈用到新增边，则
$$
  \boxed{\begin{aligned}
       \Pr(E)&\ \longrightarrow\
          \left(\frac{1+t/\kappa}{1+a t}\right)^{\kappa+1}
                                      \ge (\kappa+1)^{-\kappa-1},\\
           L\mid E &\ \longrightarrow\ 0 \quad\text{依概率},\\
       \mathbb E[\langle M_1^2\rangle_{q,J'}\mid E]
                           &\ \longrightarrow\ \frac1{1+a t}.
       \end{aligned}}                                                  \tag{4}
$$
未删除前 $\langle M_1^2\rangle_{\mathbf1,J'}\to1$。所以只须在事件 $E$ 上证明条件均值沿一列 $t\to\infty$ 有统一正下界，便可排除这一支的 W。这里删量用 $H$ 计算，不是格点上未定标的总删量。

## 切开新增边

在物理删除后以 $M_1^{2j}/(2j-1)!!$ 插入，每个 $j\ge0$ 固定，空积按一。按[指定圈卷积](../saturation/loop/palm.md)的有限图公式，这等价于原图先开 $j$ 条有编号的 $F,F$ 桥，每条取未删除权 $e^{-s x(T)}$，在剩余真空再独立删圈。确实按被删、保留两组展开，保留圈带 $e^{-s x_\gamma}$。把 $j$ 条桥也归在保留组，则其指数与全部保留圈指数之积恰为 $e^{-s x(q)}$，与先删后开桥相同。此处只读被删表，不保留原来未删的真空样本。

先不放入这些指数。将有新增边的每个连通分量在新增边处全部切开。在原图的 $j$ 条开桥上，各有 $n_b\ge0$ 条新增边，故切成 $n_b+1$ 条 $\ell,\ell$ 段。另有 $C_k$ 枚带 $k\ge1$ 条新增边的圈，每枚切成 $k$ 条 $\ell,\ell$ 段。所有段共 $m=\sum_b(n_b+1)+\sum_{k\ge1} k C_k$ 条，按[原图指定配对](puncture.md#有限图的正表示) $\Pi_m$ 计，再抽余真空。段分配到各分量的位置时可按任一固定次序。整份系数为
$$
          \frac{\delta^j}{Z'}\,
            \prod_b \tau^{n_b}
            \prod_{k\ge1}
              \frac{(\kappa\tau^k/k)^{C_k}}{C_k!}.
                                                                        \tag{5}
$$

$Z'$ 为增边配分比。为核对系数，用所引页的 Laplace 矩阵 $B$ 和 $K=\ell^{\mathsf T}B^{-1}\ell$。新增边把变换中每条开桥换成 $\delta K/(1-\tau K)$，把原真空乘上
$$
        (1-\tau K)^{-\kappa}
                 =\exp\left(\kappa\sum_{k\ge1}\tau^k K^k/k\right).
$$
圈的迹展开中按一条新增边取根后，去根只除以该圈新增边数，故每一项同时保留所写的各段分组。对每个段的停时另加独立非负对角势，裸路展开逐段仍成立，因而逆变换也保留每段实际时间。未含新增边的圈恰为最后的原图余真空。

固定 $\delta>0$，热力学及格距极限后 $\|\Pi_m\|\to1,\ Z'\to\delta^{-\kappa}$。全表按 (5) 可先截断再放开，因 $\|\Pi_m\|\le1$ 由单色高斯矩上界，固定 $\delta$ 时 (5) 可和。故计算有界读数时，可以按下列独立分布选择分组，再用各自归一的段律，
$$
      \Pr(n_b=l)=\delta \tau^l,\qquad
       C_k\sim\operatorname{Poisson}(\kappa\tau^k/k).
$$
这里包含所需的未归一磁矩质量，其极限在恢复保留权以前为一。

## 逐段替换

对一组含 $k$ 段的位置，令 $X_k$ 表其总时间按 $x$ 计。由[三个实色的估计 (5)](puncture.md#只用原图三个实色)，原图上 $m$ 个交换变量 $L_i=x(T^i)/\delta$ 各有一致二阶矩，且
$\mathbb E(\sum_i L_i-m)^2\le C(m+1)$，均以固定 $m$ 的内层极限理解。故 $1\le k\le m$ 时，
$$
             \mathbb E|X_k-\delta k|\le C\delta\sqrt k .
$$
确实给定无序表，以 $k$ 个不放回样本的方差公式可把中心化于样本总平均的费用压到 $Ck$，再用 $k^2(m+1)/m^2\le2k$。

对带新增边的圈，累计一次误差至多
$$
             C\delta\sum_{k\ge1}\tau^k k^{-1/2}
                          \le C\sqrt\delta .
$$
开桥总误差至多 $Cj\sqrt\delta$。原图余真空里被删的圈对 $L$ 的贡献在固定 $m$ 的极限中期望至多 $s\delta^2\mathbb E\sum_\gamma L_\gamma^2\le C s\delta^2$，仍由所引页 (5)。这些估计可先限于有限多组，再用有界测试去截断。由 $x\mapsto 1-e^{-s x}$ 的 Lipschitz 界，可用同一批均匀数决定删除，使全部带新增边的圈在替换前后是否删除同时一致，例外概率趋零。

于是替换后被删且有新增边的圈服从 Poisson 表，按第一坐标的强度为
$$
          \kappa\sum_{k\ge1}\frac{\tau^k}k(1-e^{-s\delta k})
                                                \delta_{\delta k}.
$$
它连同乘以一次位置的测度均弱收敛到 (1) 的对应强度，直接用 Riemann 和，零端用 $1-e^{-s y}\le sy$，无穷端用指数尾。开桥各自保留权的平均则趋于 $\mathbb E e^{-s Y}=1/(1+s)$，其中 $Y$ 为均值一的指数变量，来自 $\delta(n_b+1)$。各开桥与删圈独立，给 (1) 中单轴 $2j$ 阶矩的联合极限。由全旋转不变性、各阶矩以及正态矩定律，得整份 (1)。

## 两种删除的换算

在任意有限图上，右边以 $\det B^{-\kappa}$ 为原真空，$B$ 现在包含全部增边。置 $B_t=B+t\operatorname{diag}H$，则
$$
     \det B_t\det B^{-\kappa-1}
       =(\det B_t)^{-\kappa}
                       \exp\big((\kappa+1)(\log\det B_t-\log\det B)\big).
$$
故保留真空给出 $e^{-t x(q)}$，被删圈每枚有裸强度 $(\kappa+1)(1-e^{-t x})$。另一方面物理删除给出 $e^{-s x(q)}$ 和 $\kappa(1-e^{-s x})$。用 $x(q)+L=x(\mathbf1)=\kappa T_0$，乘以 $e^{-t T_0}$ 后两份密度的比即 (2)。每个因子在 $(0,1]$，其对数的绝对值至多 $at x$。

由 (1)，(2) 的联合极限只需乘上极限 Poisson 表中各点的因子，未含新增边的被删圈误差由其删量控制。此权的平均有正极限，因此也能归一。按 Poisson 表的乘积权公式，将原强度乘上每点因子便得 (3)，末图磁场不变。取总点数为零，按
$\int_0^\infty(e^{-b u}-e^{-c u})\,du/u=\log(c/b)$
得 (4)。在 (4) 中也可取任一非负光滑紧支窗代 $h$ 算删量，保持物理删除和所抽的图不变。此时事件 $E$ 上只删无新增边的圈，原图的余真空估计对两个窗之和照用即可。

## 未删以前的圈

在 $J'$ 的未倾斜整份真空上，有有限测度的联合收敛
$$
       \boxed{\qquad
             \sum_{\gamma}x_\gamma^2\delta_{x_\gamma}
                  \ \Longrightarrow\
                   \sum_j u_j^2\delta_{u_j},\qquad
           \nu(du)=\kappa e^{-u}\frac{du}{u}.
                  \qquad}                                            \tag{6}
$$
此处 $(u_j)$ 取强度 $\nu$ 的 Poisson 表，可与 (1) 一起使用，(1) 取其中的独立稀释。总质量的各固定阶矩也收敛。

确实，用 (5) 中 $j=0$ 的分组。无新增边的圈贡献在给定 $m$ 后的期望上极限为 $O(\delta^2)$，对有新增边的圈由逐段替换的同一方差界，得
$$
  \mathbb E|X_k^2-\delta^2 k^2|\le C\delta^2 k^{3/2},\qquad
  C\delta^2\sum_{k\ge1} k^{1/2}\tau^k\le C'\sqrt\delta .
$$
故可先在远离零和无穷的紧区用点过程收敛，再以一次矩放开截断。对应位置的最大误差依概率趋零，故能同时处理测度的测试函数。矩的提升可直接在增边图上按真空圈分色。两根不同轴的 $H$ 加权平方差除以二，在给定圈以后有二阶矩 $\kappa^{-1}\sum_\gamma x_\gamma^2$。用条件 Jensen 和[磁极点的各阶矩](polemode.md#逼近磁极点)即可。
