# 按报告次序累计近项的对角积分增量

**研究推导，待复核。** 在[逐段停机](alarm.md)中，每段的一份检验只用一笔对角积分增量。给以下两条带窗估计，便可把近处时段全部累加到这笔量上。下文证明充分性，未给出所需带窗估计。

## 段内记号

取三维最近邻 $N=3,4$ 的周期磁化率端点 $\beta_*$ 及[逐段停机的二荷纪录](alarm.md#报告段与检验)。固定一段 $D$、一组镜面 $H$、入段前缀，写 $x=z_D$。段内似然记作 $L_s$，$m=|H|$，记
$$
    G_s(U)=N_H(U L_s),\quad G_s=G_s(1),\quad
    \pi_s=\frac{\prod_{\phi\in H}\phi L_s}{G_s^m}\,\mu,\qquad
    Q_s(U)=\mathbb E_0 G_s
        \sum_{\{\phi,\psi\}\subset H}
                        \operatorname{Cov}_{\pi_s}(\phi U,\psi U).
$$
求和只取不同镜像组成的无序对。$U$ 是与 $D$ 位于同一闭区域的实读数。记 $\Delta_{u,v}=\mathbb E_0(G_v-G_u)$ 及 $\Delta=\Delta_{0,\mathrm{末}}$，时刻零表示段首。段内点 $j$ 的单位时段记作 $J_j$，实际精度速率为 $\lambda_s\le\tau/Y$，停机时为零。由[对角积分的微分式](../positive/multiple.md#一种多项式插入的耗费)及后验正关联，
$$
   w_j:=\Delta_{J_j}
      =\frac1m\int_{J_j}\mathbb E_0\left[
              \lambda_s G_s\sum_{\{\phi,\psi\}\subset H}
                 \operatorname{Cov}_{\pi_s}(\phi q_j,\psi q_j)\right]ds
      \le \frac{\tau}{mY}\sup_{s\in J_j} Q_s(q_j),\qquad
          \sum_jw_j=\Delta\le x^\xi .                              \tag{1}
$$
空时段记零。最后一步来自[停机上界 (1)](alarm.md#报告段与检验)。同一公式也适用于单位时段内的部分增量。所有恒等式都先在固定的有限位置上使用。

对实 $U$，$Q_s^{1/2}$ 是半范数。确实对每份报告，从 $N_H((1+tU)L_s)$ 在 $t=0$ 的二阶导数得到 $2G_s/m$ 乘上式协方差和。故由半范数的凸性，这个二次型半正定。另外，逐轴反射的混合积界给
$$
       Q_s(U)\le \binom m2\,\mathbb E_0 \frac{G_s(U)^2}{G_s}.
                                                                    \tag{2}
$$
上式只需扔掉共同均值的平方，在两个标记槽放 $U L_s$，其余放 $L_s$。

对非负系数的振幅线性组合 $U$、常数 $M>0$、整数 $p\ge3$，置
$$
        P_v(U;M)=\mathbb E_0G_v(1+|U/M|^{2p+2}).
$$
由[正交镜像的近项 (1)](../positive/multiple.md#结论)，
$$
     \sqrt{Q_v(U)}
           \le \sqrt{Q_u(U)}
                +C_p M\Delta_{u,v}^{1/2-1/p}P_v(U;M)^{1/p}.          \tag{3}
$$
该证明允许这里的停机及可预测速率。具体地，把活动位置的每个布朗微分乘 $\sqrt{\lambda_s}$，每个精度微分换为 $\lambda_s\,ds$。在纯噪声上从末值往前取条件期望得到的参考密度仍为鞅，仍逐时支配各个次鞅。多项式漂移计算只对固定报告规则的过程求导，对附加多项式中的参数作插值时不重算速率。停机后漂移和扩散同时为零，所有正号界及停时证明不变。

## 倒读及两个输入

固定 $j$，从 $J_j$ 内任一时刻开始，先倒读本点已过的时间，再沿所在立方体由小到大倒读每级全部较早兄弟立方体的时间。每次只读 $D$ 内的部分，至段首为止。第一级为单点，后面每级用兄弟立方体的边长除以 $R$ 再上截一作 $z$，允许固定倍数的重复，空段可留。最后再加一座空段使末级 $z\asymp_a x$。本点时段也用 $z=1/R$。用 $I_{j,z}=[u,v]$ 表一步倒读，$v$ 为较晚端。记
$$
            d_{j,z}=\sum_{k\in B_{j,z}}w_k,
$$
其中 $B_{j,z}$ 是含这一档较早兄弟和目标的母立方体，与 $D$ 取交，本点时段可直接取 $\{j\}$。则
$$
       \Delta_{u,v}\le d_{j,z},\qquad
                 \sum_{j\in D} d_{j,z}\le C_a (Rz)^3\Delta.         \tag{4}
$$
第二式只用固定 $k$ 所能属于的这些母立方体中，目标点数至多为 $C_a(Rz)^3$。无须按每个 $j$ 上控 $d_{j,z}$。

取小正数 $\theta,\omega,\delta$，取 $\zeta>\kappa$，这里 $\kappa$ 为[预删厚度的指数](../cascade/visible.md#棋盘的读数)。置
$$
   \ell_z=\lfloor c R z^{1+\zeta}\rfloor,\quad
   n_z=\lceil z^{-\theta}\rceil,\quad
   K_z=\lceil 4+8 z^{-\omega}\rceil,\quad
   T_z=K_z n_z^2,\qquad M_z=b z^{-\beta},\quad
   \beta=(1+\zeta+2\theta+\omega)\rho .
$$
取 $c>0$ 充分小。要求
$$
             2(\beta+\delta)<3(1-2/p),\qquad
                        0<\xi<3-2(\beta+\delta).                    \tag{5}
$$
例如 $\rho\le1.0001,\ \kappa=0.01,\ \zeta=0.05,\ \theta=\omega=\delta=0.01,\ p=16,\ \xi=0.1$ 即可。

每个倒读步骤先对当前正窗 $U$ 用 (3)，再改窗。起步为 $q_j$。若 $\ell_z<8T_z$ 则不改，否则采用[向前正平均 (1)–(2)](../positive/prism.md#格点上的单侧外推)，以 $\epsilon_z=z^\omega/2$ 取系数，要求改窗前后均在所用镜面的原侧。下次进入的正窗可取任一 $A_t U$，总质量仍为一。每次改变位置至多 $\ell_z/2$，故历次之和至多 $C_a\ell_z$。常数 $c$ 预先取得充分小，用所属格盒的预删空带即可留出所需余量，最小尺度无空带时令窗不动。下面只要求这两条估计，统一于当前段、前缀、镜面及可取到的窗：

* 在较晚端，有
$$
                       P_v(U;M_z)\lesssim z^{-p\delta}.             \tag{6}
$$
* 在较早端，若改窗，写 $W=U-\sum_t c_t A_tU$，要求
$$
                        \sqrt{Q_u(W)}\lesssim M_z z^{L},
                            \qquad L>\beta.                         \tag{7}
$$

例如在同一尺度的正窗及其平移上有 (6) 的多项式版本，且 $\mathbb E_0G_u(W)\lesssim M_z z^{-C}e^{-c' n_z^\lambda}$，$\lambda>0$，就给出任意固定 $L$ 的 (7)，见[带号的交叉协方差 (11)](../positive/prism.md#交叉协方差改窗)。本页只在 (6) 中限制损失的幂次。

改窗以后每个格点权重至多 $C(T_z/\ell_z)^3$。无改窗时若此前也无改动，$\ell_z<8T_z$ 给 $M_z\gtrsim1$，因 $bR^\rho\gtrsim1$。由此在最后步所取的正窗 $U_*$ 上，
$$
                        \sqrt{Q_0(U_*)}\lesssim b x^{-\beta}.
$$
确实若已有改窗，用轴向二荷比较，以权重上界从每点向外分壳，半径 $\ell_z/T_z$ 以内求 $d^{-2\rho}$，其外直接用距离下界，即得 $\mu U_*^2\lesssim M_z^2$，再对镜像作 Cauchy。各级的 $\ell_z/T_z$ 不减，故一旦开始改窗就一直可以改。

## 费用求和

由 (3)、(4)、(6)–(7) 及半范数三角不等式，
$$
  \sqrt{Q_v(U)}
       \le (1+\epsilon_z)\max_t\sqrt{Q_u(A_t U)}
                  +C M_z\left(z^L+z^{-\delta}d_{j,z}^{1/2-1/p}\right).
$$
未改窗时把 $A_t$ 理解为恒等。各级 $1+\epsilon_z$ 的乘积一致有界，按次序逐层撤回，得
$$
     \sup_{s\in J_j}\sqrt{Q_s(q_j)}
           \lesssim b x^{-\beta}
                      + C b\sum_z z^{-\beta-\delta} d_{j,z}^{1/2-1/p}.
                                                                    \tag{8}
$$
特别没有把上一步的正窗展开成所有格点后逐个收费。

对全部目标用二阶范数，逐档用 (4) 和 Hölder，
$$
 \begin{aligned}
       \left(\sum_j d_{j,z}^{1-2/p}\right)^{1/2}
           &\lesssim (R x)^{3/p}\big((Rz)^3\Delta\big)^{1/2-1/p},\\
       \left(\sum_j\sup_{s\in J_j}Q_s(q_j)\right)^{1/2}
           &\lesssim b R^{3/2}\left[
                  x^{3/2-\beta}
                      +\Delta^{1/2-1/p} x^{3/p}
                         \sum_{z\lesssim_a x}
                             z^{3(1/2-1/p)-\beta-\delta}\right]\\
           &\lesssim \sqrt{Y}\,x^{3/2-\beta-\delta}.
 \end{aligned}
$$
末步用 (5) 的严格不等式以及 $\Delta\le1$。代回 (1) 给出
$$
                     \boxed{\quad
                      \Delta\lesssim \tau x^{3-2\beta-2\delta}.
                       \quad}                                      \tag{9}
$$
这就是[逐段停机条件 (4)](alarm.md#对一枚活跃目标的用处)，因为指数严格大于 $\xi$。所有求和使用同一段内从头开始的 $G_s$，不曾把某个近段的 $\Delta_{u,v}$ 换成另起独立输入的增量。
