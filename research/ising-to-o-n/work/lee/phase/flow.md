# 横向传输的带电容量

本页补充[角压强](angle.md)与[角曲率单调性](rayleigh.md)。固定 $u,v\ge0$，$h=u+v$，$T=u^\mathsf T K_h v$，下文均在正场 $h$ 中取期望，写 $X_i=\cos\theta_i$，$Y_i=\sin\theta_i$，$Y_w=\sum_i w_iY_i$。内部边 $ij$ 取
$$
\rho_{ij}=\langle \cos(\theta_i-\theta_j)\rangle,\qquad
H_{ij}=\langle \cos(\theta_i+\theta_j)\rangle.
$$
若引入固定角的公共幽灵点 $g$，$H_{ij}$ 就是零场扩图中整数电荷 $i+j-2g$ 的关联。

## 守恒流

定义
$$
U=K_hu,\qquad V=K_hv,\qquad m=U+V,\qquad
j_{ij}=J_{ij}\langle \sin(\theta_i-\theta_j)Y_u\rangle.
$$
这是反对称流。对 $Y_u$ 在 $\theta_i$ 分部积分得到
$$
\sum_j j_{ij}=u_i m_i-h_i U_i=u_iV_i-v_iU_i.
$$
于是若两源支撑不交，任意函数 $\eta$ 在 $u$ 的支撑为 $1$、$v$ 的支撑为 $0$，则
$$
T=\sum_{\{i,j\}}(\eta_i-\eta_j)j_{ij}.\tag{1}
$$
每条无向边只计一次，任取方向。

## 单边上界

有
$$
0\le H_{ij}\le m_i m_j,\qquad |j_{ij}|\le J_{ij}H_{ij}.\tag{2}
$$
证明时对 $Y_i X_j$ 做整体转角分部积分，
$$
\langle Y_i X_jY_h\rangle=\langle X_iX_j-Y_iY_j\rangle=H_{ij}.
$$
对任意 $w\ge0$ 有 $\langle Y_i X_j Y_w\rangle\ge0$，这是条件于模长后两组 Ising 符号的正关联，或者直接按第一、第二分量的单项式展开。故 $\langle Y_i X_j Y_u\rangle$ 与 $\langle Y_j X_i Y_u\rangle$ 同在 $[0,H_{ij}]$，二者相减即得第二式。第一式的上界来自
$$
m_i m_j-H_{ij}=K_h(i,j)-\operatorname{Cov}_h(X_i,X_j)\ge0.
$$

更具体地，由正交 Ginibre 不等式，
$$
0\le U_i m_j-\langle Y_i X_jY_u\rangle
\le m_i m_j-H_{ij};
$$
上界应用于另一源 $v$ 再相加。交换 $i,j$，两式相减得到
$$
\boxed{\left|j_{ij}-J_{ij}(U_iV_j-U_jV_i)\right|
\le J_{ij}\left(K_h(i,j)-\operatorname{Cov}_h(X_i,X_j)\right).}\tag{3}
$$
因此平行、垂直响应的差精确控制通过边上的实际角流与二点函数行列式的偏离。对 $h=t(f+g)$、$u=tf$、$v=tg$，右端除以 $t^2$ 再令 $t\downarrow0$ 的系数可由零场四点函数读取。它非负，但未证它在格点间距固定为一的两个内腿上有足够衰减。

(1)、(2) 对任意截面 $S$（含整个 $u$ 支撑，避开 $v$ 支撑）给出
$$
T\le \sum_{i\in S,j\notin S}J_{ij}H_{ij}.
$$
对立方格上面积 $O(r^2)$ 的截面，若平均 $H_{ij}$ 是 $O(r^{-2})$ 即有常数级上界。只用 $m_i=O(\sqrt{\chi_r/r^3})$ 代替则给出 $O(\chi_r/r)$，一般有尺度损失。

## 与能量上界合并

在 $u$ 标签处施加小角速度 $1$，$v$ 标签处为 $0$，令这组边偏移为 $A$，源边从标签指向内部点。由[角曲率二次型](rayleigh.md)知 $\mathcal E(A)=T$。任意内部边偏移 $B$（源边取零）满足
$$
\mathcal E(B)=\sum_e J_e\rho_e B_e^2-
\operatorname{Var}\big(\sum_e J_e B_e\sin\nabla_e\theta\big)
\le\sum_e J_e\rho_e B_e^2.
$$
对 $A,B$ 极化所得 $\mathcal E(A,B)=\sum_e j_e B_e$，因为源项的正弦是 $-Y_u$。由正半定二次型的 Cauchy 不等式，
$$
\sum_{e:J_e\rho_e>0}\frac{j_e^2}{J_e\rho_e}\le T.
$$
$J_e\rho_e=0$ 时对应 $j_e=0$，也可由 (2) 及 $H\le\rho$ 得到。把它与 $|j_e|\le J_e H_e$ 合并，令 $d_e=H_e/\rho_e$。对 (1) 中任意 $\eta$，
$$
T\le\sum_{e:J_e\rho_e>0} J_e\rho_e\,\Psi_{d_e}(\nabla_e\eta),\qquad
\Psi_d(x)=
\begin{cases}
x^2,&|x|\le d,\\
2d|x|-d^2,&|x|>d.
\end{cases}
$$
事实上用 (1) 写出 $2T$，减去至多为 $T$ 的流能量，再逐边对 $|j_e|\le J_eH_e$ 求上确界即可。这允许在同一图上同时用相位能量和荷二读数，仍未给出临界三维所需的尺度一致上界。
