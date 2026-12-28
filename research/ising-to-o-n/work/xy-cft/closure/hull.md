# 把一次临界幅度的下界传到整批相邻时刻

**原格推导，待复核。** C137 改用 [Ac16](../activation/envelope.md#时间上盖) 的代数时间权，将全局速度也计入峰的定义。$Q$ 是磁聚点，实主化总重数为 $N$，$N<\rho\le N+1$，$\rho\ge2$，$\gamma=\rho/2$。采用 [Z75](../sixshell/summation.md#充分的单一输入) 的 $D_i,x_i,z_i,u_i,f$，$D_i$ 是最高矩混合距离，与伸缩矩阵 $D_*$ 分开。报告步长 $\ell=\log b$。在 $Q$ 的同一优先规则邻域内取实际轴的一段 $J=[a,b']\cap\mathbb Z$，记
$$
 \begin{aligned}
       m_i&=\min(t_i^\xi,i-a+1,b'-i+1),\\
       w_i&=H_\nu(t_i)+e^{-t_i^{\xi/2}} .
 \end{aligned}
$$
$H_\nu$ 用[全轴速度包络](../equator/global.md#作用于整个尾部)，$\nu,\xi>0$ 充分小。工作在邻域缩向 $Q$、初端趋于无穷的任意列，因而以下的最坏位置也给同一基点。文末按反例列方法转回固定邻域。若 W 已成立则无需使用本页。

## 时间权

先选
$$
                 N<\beta<\rho,\qquad
                        0<4\eta<\beta-\gamma .
$$
C134–136 可用 $\eta$ 作慢速余量。该处的 $\alpha$、局部参数和表的有限名单均按上述指数预选。若磁层为空或 $f=0$，置相应的磁力为零。置
$$
 \begin{aligned}
       A_i&=\max\{D_i,\ |f(x_i)|^{1/\beta},\
                                      w_i^{1/(\gamma+\eta)}\},\\
       r_i^{-\delta}&=\min_{k\in J}\{A_k^{-\delta}+|k-i|\},
           \qquad \delta>0\ \text{充分小}.
 \end{aligned}                                                       \tag{1}
$$
$\delta$ 可在其余精度以后任意取小，要求 $4\delta<\min(\eta,\rho-\beta,1)$。$A_i>0$，并沿上述列一致趋零，大盒用半宽权、固定盒用报告连续性，速度用[全局结论](../equator/global.md#结论)。记 $k=k(i)$ 为任一取到最小值的位置，若 $i$ 自己取到则优先取 $i$。有
$$
             A_i\le r_i,\quad r_k=A_k,\quad
       r_j^{-\delta}=r_k^{-\delta}+|j-k|\quad(j\text{ 介于 }i,k).
                                                                    \tag{2}
$$
$r^{-\delta}$ 为一阶 Lipschitz。称 $m_i\ge C_0 r_i^{-\delta}$ 的点为内点，$C_0$ 大于 $m$ 的共同 Lipschitz 常数且大于十。由 (2)，其所配 $k$ 及全部中间位置都是内点。

在 $m_j\ge(C_0/2) r_j^{-\delta}$ 的位置即可定义 [C134](matching.md#结论) 的 $e_j$ 和 [C136](joint.md#一步的两种结论) 的 $\mathcal E_j$，使用 $d=r_j$。确实其任意固定倍数 $L_j=\log(\mathrm e/r_j)$ 步内 $r_{j+h}/r_j\to1$，按 [Z75 (2)](../sixshell/summation.md#对同一份参照取折扣峰) 取各处自己的共同参照得
$$
          d_{\rho,4}(q_{j+h},p_j)\le r_j^{1-o(1)},\qquad
                     w_{j+h}\le C r_j^{\gamma+\eta}.
$$
连续时间的速度上界由相邻时刻的包络可比得到。段端以及格长指数尾都小于 $r_j$ 的任意固定幂，因 $m_j\gtrsim r_j^{-\delta}$。实际定标在同一段上使用，末壁可统一取在段尾前固定步。必要时把物理段及参数 $\xi$ 收到所有图表都可用的深度，在右端仍有足够余量。所用固定有限表若要求更小的 $\nu$，可预先选定。用于真一阶上盖的辅助精度若再减小 $\nu$，较小指数的包络在此也不超过 $C r_j^{\gamma+\eta}$，因为 $|h|\le c r_j^{-\delta}$ 内有 $r_{j+h}\asymp r_j$，以外的全轴粗上盖带指数尾。固定系数的动力学读法和本页 $w_i$ 始终用原选的 $\nu$。因此
$$
             c w_j-O(r_j^B)\le |V_j|\le Cw_j+O(r_j^B)
                                                                    \tag{3}
$$
对任意预定 $B$ 成立，由[物理速度与尾](../extended/matrix.md#结论)。在每对相邻点应用 C134 时，$d$ 取前一份，两边界面半径只变有界倍。真实格胞选择取共同紧段的内部，$R=b^{k_0}\asymp d^{-\alpha}$，允许更换 $k_0$。可采用 [C114](mark.md#计数和权) 的同一套选择，$\theta$ 固定，局部规则在每步独立重取。

## 两种峰

对内点 $i$ 及其峰 $k$，若 $A_k$ 可由 $|f(x_k)|^{1/\beta}$ 或 $w_k^{1/(\gamma+\eta)}$ 取得，称该点按第一种计。此时
$$
                              w_k\ge c r_k^\beta .                 \tag{4}
$$
确实第二个选择直接给出。若 $|f(x_k)|=r_k^\beta$，由 $|x_k^\sharp-x_k|\le C r_k^{\rho-\epsilon}$ 和 [C136 (6)](joint.md#先用上盖)，同样成立。取 $\epsilon<(\rho-\beta)/4$。

其余点按第二种计，故峰处 $d=D_k=A_k=r_k$ 且 $|f(x_k)|\le d^\beta$。若 W 失败，则对第二种有
$$
 \boxed{\qquad
        r_i=d^{1+o(1)},\qquad |e_k|=d^{\gamma+o(1)},\qquad
             e_i=e_k+O(d^{\gamma+\eta-\delta}).
          \qquad}                                                  \tag{5}
$$
给任意这样的列取子列即可。先在 $k$ 核实 [Ac6 (1)](../activation/velocity.md#先选反例列) 的输入。在峰的任意固定倍对数段有上文的共同参照上盖，且 $|f(x_{k+h})|\le C d^\beta$。由[主化路及真实磁步](../sixshell/divide.md#输入和结论)，$|x_k-z_k|\le C d^{\beta/N}=o(d)$，$|u_{k+h}|\le C d^\beta$，其中 $\rho-\epsilon>\beta$。因此 [Ac8 的两端事件](../activation/pair.md#选一对事件) 可在这同一列使用。该处的反设只用 $D_k=d$ 及 $|x_k-z_k|=o(d)$ 排除最高矩余项严格变小。没有重新取另一列折扣峰。

按 [Ac9 (1)–(2)](../activation/profile.md#结论) 得一处在近负半阶有非零正底投影的真壁见证。向后取一个正比例对数距离，用[两端的同一高度 (2)](../extended/reciprocal.md#两端律的集中)，继而用 [C110 (2)](floor.md#结论)。取最近报告时刻 $k'$，该处可用 $R=b^{k_0}\asymp d^{-\alpha}$ 的起层。于是标准 $|z_0|$ 活动的三次非磁模为 $d^{\gamma+o(1)}$，另一方向由 Z87 和 Ac10。按 [C115](shell.md#换算) 指示减伙伴后的坐标也有同样的模。C134 在 $k'$ 将它换为本页预选的 $e_{k'}$。以上见证可先固定参数再取对角列。即使 Ac8 的固定窗口倍数随精度增长，也可让 $|k'-k|\le L_k^2$，所需每份更大的固定倍对数窗口还在峰的 $d^{-\delta}/4$ 内。该处 $r_{k'}/d\to1$。本页及上文的所有固定参数取在对角阶段以前，对角化只用于给出近半阶的见证。

由 [C135 (1)](speed.md#结论)，在任何前后均有本节余量的位置，
$$
                      |e_{j+1}-e_j|\le C r_j^{\gamma+\eta}.
$$
如有必要先使 $\gamma+\eta<\rho$，这已包含在开头的选择内。故 $|e_k|=d^{\gamma+o(1)}$。再对 $k$ 至 $i$ 的所有步求和。按 (2)，
$$
          \sum_{j\text{ 介于 }k,i} r_j^{\gamma+\eta}
                  \le 2\sum_{h\ge0}
                       (d^{-\delta}+h)^{-(\gamma+\eta)/\delta}
                  \le C_\delta d^{\gamma+\eta-\delta}.
$$
这已给 (5) 的末式。此时 $|e_i|=d^{\gamma+o(1)}$，另一方面 $|e_i|\le C_\epsilon r_i^{\gamma-\epsilon}$。

为得到精确对数阶，重新只看 $i$ 本身的指示 $H_0$，其三次非磁系数 $f_H$ 与 $e_i$ 相差至多 $C r_i^{2\gamma-20\alpha_+}$。因 $r_i\le d$ 且 $|e_i|=d^{\gamma+o(1)}$，此误差是 $o(|e_i|)$，并有 $|f_H|\ge r_i^{\gamma+\kappa/2}$。于是 [Z87 (1)–(2)](../sixshell/activity.md#在单个时刻取高度) 直接适用于这同一枚指示。沿任一方向子列，至少一个分量为正，而 [Ac10 (2)](../activation/floor.md#真壁上的小一阶) 给该荷的内壁中位数至少为 $r_i^{-\gamma+o(1)}$。该处只用以 $i$ 为中心的共同距离上盖和速度上盖。故 $|f_H|\le r_i^{\gamma-o(1)}$，证明 $r_i=d^{1+o(1)}$。这里任意小的幂损失只用于 Ac10 的真实振幅下界，未要求已经固定的指示同时满足任意小损失的单点估计。

特别，在 $|j-i|\le 10 r_i^{-\delta/2}$ 的时刻，即使它另配到第一种峰，仍有
$$
                  r_j/r_i\to1,\qquad
                e_j=e_i+o(|e_i|),\qquad
                   |e_j|=r_j^{\gamma+o(1)}.                       \tag{6}
$$
这里只再用相邻步上盖。以上关于第二种的结论均在缩邻域的最坏列上证明，因而取任意固定小的指数或误差余量后，可以同时要求于某个固定邻域的全部充分晚的内点。
