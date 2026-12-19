# 把单泡下界化为随机访问集上的延拓

以下给出两个充分条件。第一个适用于有限图上的定量估计。第二个只要求一致有界的平均能量，需同时控制宏观投影和泡图的小尺度尾部。所需延拓的能量上界目前没有证明。

## 有限图

在有限 XY 图上取点积协方差矩阵 $G$，$f\ge0$，记 $u=Gf$、$U=f^{\mathsf T}Gf$。单点先验有全支撑且 Gibbs 密度严格正，故 $G$ 正定。令

$$
 J=U^2-\tfrac12\mathbb E|\textstyle\sum f_x z_x|^4,
 \qquad z_x=e^{i\theta_x}.
$$

取[二分匹配的两洞开路](../../sector/matching.md)，在图上权为 $f$ 的两端点各对克隆求和。记其测度 $\mu$、经过 $x$ 的第一默认边事件 $A_x$。这里以及下文均可先固定有限物理图，取足够多的克隆再趋于极限，详见第三节。记 $a_x$ 为指定第一克隆的单端二点响应，满足 $\rho u_x\le a_x\le u_x$，$\rho>0$ 只依赖模型的耦合与度界。第一默认边权 $w$ 为常数。因此

$$
 \mu(A_x)=w a_x^2,\qquad
 \mu(A_x\cap A_y)\le C G_{xy} u_x u_y .
\tag{1}
$$

取 $h\ge0$，在 $u_x=0$ 处置 $h_x=0$，这不影响所求下界。定义随机权
$\psi_x(\gamma)=h_x1_{A_x}(\gamma)/u_x$，约定 $0/0=0$。设任意随机实向量 $d(\gamma)$ 满足 $A_x$ 上 $d_x(\gamma)=a_x$。由 (1) 有

$$
 \int \psi^{\mathsf T} d\,d\mu
   \ge w\rho^3\sum_x h_xu_x^2,
 \qquad
 \int \psi^{\mathsf T}G\psi\,d\mu
   \le C\sum_{x,y}h_xh_y G_{xy}^2 .
\tag{2}
$$

用 $G$ 及其逆配对得到

$$
 \boxed{\displaystyle
 (\sum_x h_x u_x^2)^2\le
 C'\Big(\sum_{x,y} h_x h_y G_{xy}^2\Big)
      \int d^{\mathsf T}G^{-1}d\,d\mu .}
\tag{3}
$$

各条路可独立最小化能量。若 $A=\{x:\gamma\in A_x\}$，最低能量延拓和能量分别为

$$
 d=G_{\cdot A} G_{AA}^{-1} a_A,
 \qquad d^{\mathsf T}G^{-1}d=a_A^{\mathsf T}G_{AA}^{-1} a_A.
$$

空集取零。该解满足约束，并与一切在 $A$ 上为零的改动在 $G^{-1}$ 内积下正交。若能证平均最低能量 $\lesssim J$，就得同窗单泡下界。允许把约束改为 $d_x=u_x$，此时 (2) 中的 $\rho^3$ 可换为 $\rho^2$，最低能量就是用访问集上的自旋线性预测 $\sum f_x z_x$ 时解释的方差，逐路至多 $U$。开路质量为 $U$，故这种延拓的平均能量无条件至多 $U^2$。

## 记录尺度上的充分条件

取图与探针序列，设 $U=1$，$h$ 支撑在边长 $O(R)$ 的窗口 $W_R$，$R\to\infty$，写 $g_R>0$。为简明取

$$
 u_x\asymp \sqrt{g_R}\quad(x\in W_R),\qquad
 h_x=\frac{1_{W_R}(x)}{|W_R|g_R}.
$$

假设 $|W_R|^{-2}\sum_{x,y\in W_R}G_{xy}^2=O(g_R^2)$。将 $W_R$ 分成有限个尺度为 $\delta R$ 的小块组成的分割，$P$ 表示分块取平均的对称矩阵。假设还有

$$
 \lim_{\delta\downarrow0}\limsup_{R\to\infty}
 \frac{\|(I-P)G_{W_RW_R}(I-P)\|_{\rm HS}}{|W_R|g_R}=0 .
\tag{4}
$$

例如在固定立方窗上将 $G/g_R$ 解释为网格上的分片常值核，若沿当前列在 $L^2$ 中收敛，即得 (4)。这允许对角线可积奇性，需要平方的一致可积性。

**判据。** 若假设 $J\to0$ 后，能选满足 (2) 第一式的延拓，使

$$
 \int d^{\mathsf T}G^{-1}d\,d\mu=O(1),
 \qquad
 \int\left|\frac1{|B|}\sum_{x\in B}d_x\right|^2d\mu=o(g_R)
\tag{5}
$$

对每个固定分割中的每个块 $B$ 都成立，则出现矛盾。第二式只对固定的正相对粒度要求，不要求延拓逐点小。

**证明。** 把 $\psi$ 限于窗口，$P\psi$ 在外面延零。由 (1) 及泡图假设，

$$
 \int\left(\sum_{x\in W_R}\psi_x\right)^2 d\mu
 \le C\sum_{x,y}h_xh_y G_{xy}=O(g_R^{-1}).
$$

于是先对固定有限分割使用 (5) 后半，得到 $\int (P\psi)^{\mathsf T}d\,d\mu=o(1)$。余项按 (5) 前半和 (1) 有

$$
\begin{aligned}
 \left|\int ((I-P)\psi)^{\mathsf T}d\,d\mu\right|^2
 &\le C\sum_{x,y} h_x h_y G_{xy}
    \left|[(I-P)G_{W_RW_R}(I-P)]_{xy}\right|\\
 &\le C'\frac{\|(I-P)G_{W_RW_R}(I-P)\|_{\rm HS}}{|W_R|g_R}.
\end{aligned}
$$

先取 $R\to\infty$，再取 $\delta\downarrow0$，与 (2) 左边的常数量级矛盾。

## 两种延拓的互补性

最低能量延拓 $d_x=u_x$ 于访问集上满足 (5) 前半。另有一个自然延拓满足后半。具体地，在有限克隆图中令 $p=x_1^+$，取

$$
 D_x(\gamma)=a_x-G^{H\setminus\gamma}_{p f},\qquad a_x=G^H_{p f}.
$$

此处 $G^H$ 是匹配删洞比，并非物理点积矩阵。若访问了第一默认边，则 $p$ 已删，$D_x=a_x$。有限克隆图对应的 $J$ 记为 $J_L$。由[割线恒等式 (6)](../secant.md)或[同行极化 (1)](../../sector/residue/polarization.md)可得

$$
 \int D_x^2\,d\mu\le a_x J_L(pf;ff)\le a_x^2\sqrt{J_L}.
\tag{6}
$$

第一式允许因零配分余图而损失非负项。第二式可由有限图单点谱直接推出。令 $P_H(q,f)$ 为[割线恒等式](../secant.md)的单侧源匹配多项式。$u_p(t)=\partial_{q_p}\log P_H(q,f)|_{q=tf}$ 在正 $t$ 上可写为 $\sum_\ell b_\ell/(1+t\rho_\ell)$，$b_\ell\ge0$，$\sum b_\ell=a_x$，其中 $P_H(tf,f)/P_H(0,f)=\prod_\ell(1+t\rho_\ell)$。的确，先令所有 $f$ 严格正。在右半平面，$z u_p(z^2)=P_{H\setminus p}(zf,zf)/P_H(zf,zf)$ 实部正，由匹配递推得到。其极点全在虚轴，逐极点从任意右半平面方向逼近可见全为简单极点且留数非负。函数奇且无穷处为 $O(1/z)$，合并成对极点即可。于是 $J_L(pf;ff)=-u_p'(0)\le a_x\max\rho_\ell\le a_x\sqrt{J_L}$。允许零权由连续性得到。故若 $J_L\to0$，(6) 对任意分块平均亦给出 (5) 后半。

有限物理图上的克隆截断不要求先建立无限图上的匹配概率。对每个 $R$，在固定有限自由图上先选足够大的 $L=L(R)$，使 $|J_L-J|\le1/R$，并使测试窗上所有正的 $u_x,G_{xy}$ 的克隆求和近似量在两倍以内，同时使 $a_x\ge(\rho/2)u_x$。这由[克隆极限与一访估计](../../sector/matching.md)的逐点收敛及点数有限得到，若两点不连通相应近似量也为零。于是 (1)–(6) 只需统一调整常数，无需交换两个极限。若输入为无限体积自由态，对每个固定窗口和有限支撑 $f$ 先取足够大的自由盒作同样近似，所有条件可转成沿这些有限盒的条件。

最低能量延拓与割线延拓各满足 (5) 的一半。还需对同一个延拓同时实现两项。不能把不同向量在不同半范数中的估计拼接。尤其将 $D$ 投影成最低能量延拓时，投影依赖随机访问集，不能直接保留确定性块平均的界。
