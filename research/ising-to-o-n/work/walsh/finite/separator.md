# 横向符号的随机分隔面

以下均为有限图，$J\ge0$。令 $u,v\ge0$，$h=u+v$。假设 $F$ 与两源不交，删去 $F$ 后没有正耦合路径连接两源。记 $X_i=\cos\theta_i$、$Y_i=\sin\theta_i$。在第一轴外场 $h$ 下
$$
 K_h(i,j)=\langle Y_i Y_j\rangle_h,\qquad
 T=u^{\mathsf T}K_h v,\qquad m(h)=K_h h.
$$
最后一式是整体旋转的分部积分。下文只在完成条件化后使用 Ising 的分隔面定理，因而无需假设有符号背景下的 XY 协方差受自由态控制。

## Ising 的二次型

设 $\Gamma$ 为同一图上任意自由零场铁磁 Ising 二点矩阵，正耦合边为原正耦合边的子集。记 $\mathcal A_F=\{a\ge0\mid\operatorname{supp} a\subset F\}$，并定义
$$
 \mathcal B(\Gamma,s)
 =\sup_{a\in\mathcal A_F}
 (2a^{\mathsf T}\Gamma s-a^{\mathsf T}\Gamma a).
$$
对 $s=s_L+s_R$，$s_L,s_R\ge0$ 分别支撑于两源，有
$$
 2 s_L^{\mathsf T}\Gamma s_R\le \mathcal B(\Gamma,s).             \tag{1}
$$
事实上，[Ising I 的分隔面补偿定理](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Barrier/Compensation.lean) 给出对每个 $t>0$ 都有 $a_t\in\mathcal A_F$ 使
$$
 P_{\rm I}(t(s-a_t))\le P_{\rm I}(t s_L)+P_{\rm I}(t s_R),
$$
其中 $P_{\rm I}(z)=\log\langle\exp(z\cdot\sigma)\rangle_0$。左侧至少为
$\log(1+t^2(s-a_t)^{\mathsf T}\Gamma(s-a_t)/2)$，右侧为 $O(t^2)$。有限耦合下自旋取遍全部符号，故 $\Gamma$ 严格正定，$a_t$ 在 $t\downarrow0$ 时有界。取收敛子列、两侧乘以 $2/t^2$ 并作二阶展开即得 (1)。

## 条件化和投影

令 $r_i=|Y_i|$、$R=\operatorname{diag}(r)$，$\sigma_i=\operatorname{sign}Y_i$。给定 $r$，两分量的符号相互独立。横向符号是耦合 $J_{ij}r_i r_j$ 的零场 Ising，其二点矩阵记为 $\Gamma(r)$。纵向符号为另一 Ising，耦合 $J_{ij}\sqrt{1-r_i^2}\sqrt{1-r_j^2}$，场 $h_i\sqrt{1-r_i^2}$。令 $s=Rh$，所有有关 $r$ 的期望均使用原带场 XY 的幅度边缘。由 $K_h=\mathbb E R\Gamma R$，(1) 给出
$$
 2T\le\mathbb E\mathcal B(\Gamma(r),Rh).                          \tag{2}
$$
对每个 $r$，最优 $a=a(r)$ 唯一，满足
$$
 (\Gamma a)_F\ge(\Gamma s)_F,\qquad
 a_i>0\ \Longrightarrow\ (\Gamma a)_i=(\Gamma s)_i .
$$
尤其 $\mathcal B=a^{\mathsf T}\Gamma s=a^{\mathsf T}\Gamma a$。若将 $F$ 分拆为贴片 $P$，由 $\Gamma$ 逐项非负与各片上的一维放缩，
$$
 \mathcal B\le \sum_P
 \sup_{a\in\mathcal A_P\setminus\{0\}}
 \frac{(a^{\mathsf T}\Gamma s)^2}{a^{\mathsf T}\Gamma a}.           \tag{3}
$$

## 随机与确定补偿的差额

对任意确定向量 $b\in\mathcal A_F$，设
$$
 d=[\Gamma R(h-b)]_F .
$$
将最优向量写作 $a=Rb+c$，对 $c$ 放宽至支撑于 $F$ 的任意带符号向量，完成平方给出
$$
 2T\le\mathbb E\mathcal B(\Gamma,Rh)
 \le 2b^{\mathsf T}m(h)-b^{\mathsf T}K_h b
     +\mathbb E\,d^{\mathsf T}\Gamma_{FF}^{-1}d.                  \tag{4}
$$
设原图可作 $\ell$ 色着色，$L=\max_i\sum_jJ_{ij}$。在每个颜色上给定其它符号，余下符号独立，条件方差至少 $\operatorname{sech}^2 L$。线性组合的总方差至少为各色条件方差的平均，故
$$
 \Gamma\succeq(\ell\cosh^2 L)^{-1}\operatorname{Id}.
$$
因此 (4) 末项至多为 $\ell\cosh^2 L\,\mathbb E\sum_{i\in F}d_i^2$，常数不随立方格体积增长。若 $b$ 是确定二次型的最优补偿，则 $\mathbb E[r_i d_i]=0$ 在活跃点成立。随机残差的二次矩仍须另估，不能直接交换 (2) 中的期望与上确界。

## 旋转分部积分

记 $M_j(r)=\mathbb E_h[X_j\mid r]$，则
$$
 \mathbb E\mathcal B(\Gamma,Rh)
 =\mathbb E \sum_{i\in F,j\in V}
   \partial_{r_j}a_i(r)\,\Gamma_{ij}(r)\,M_j(r).                  \tag{5}
$$
为验证正则性，注意 $\Gamma$ 在闭立方体光滑且一致正定。极小化 $(s-a)^{\mathsf T}\Gamma(s-a)$ 的变分不等式，在两点各自代入另一点的最优解并相加，利用 $\Gamma$ 的正定性、光滑性及最优解的一致有界性，得出 $a(r)$ 为 Lipschitz。若 $r_i=0$，该点在横向 Ising 中孤立且 $s_i=0$，必有 $a_i=0$。因此 $B=\sum_i a_i(r)\sigma_i$ 作为角变量的函数跨过符号切换面仍为 Lipschitz。幅度边缘在开立方体绝对连续，$a$ 几乎处处可微。整体角分部积分给
$$
 \mathbb E\mathcal B=\langle B(h\cdot Y)\rangle_h
 =\left\langle\sum_j\partial_{\theta_j}B\right\rangle_h .
$$
以 $\partial_{\theta_j}r_j=\sigma_jX_j$ 并用条件独立即得 (5)。

在可微点，记 $I=\{i:a_i>0\}$。非活跃坐标因非负性导数为零，活跃坐标对最优方程求导得到
$$
 \partial_{r_j}a_I
 =\Gamma_{II}^{-1}
   [(\partial_{r_j}\Gamma)(s-a)+h_j\Gamma_{\cdot j}]_I,\qquad
 \partial_{r_j}\Gamma_{ik}
 =\sum_z J_{jz}r_z\operatorname{Cov}_r(\sigma_i\sigma_k,\sigma_j\sigma_z).
$$
(5) 中直接微分 $s$ 产生的系数为
$h_j\Gamma_{jI}\Gamma_{II}^{-1}\Gamma_{Ij}\in[0,h_j]$，由 Schur 补得到。微分 $\Gamma$ 的项含有带符号的 $s-a$，目前尚无能给出尺度一致扭转上界的消去估计。

## 带删除增量的加强式

上述 Ising 二次估计还有一个可保留两侧各自删除增量的版本。记 $\Gamma^{\setminus F}$ 是只删去触及 $F$ 的全部边后的矩阵。对任意避开 $F$ 的 $s\ge0$ 有
$$
 \mathcal B(\Gamma,s)\ge s^{\mathsf T}(\Gamma-\Gamma^{\setminus F})s.       \tag{6}
$$
此处不再要求 $F$ 分隔两源。若分隔，右侧含有 (1) 左侧和两项非负的同侧增量。

给出一个直接证明。沿用 Ising I 补偿定理的优化方法，只改变触及 $F$ 的边。令 $K$ 表示这些边在零与原耦合之间的任选值，其余边固定。写
$$
 \Phi(K)=\min_{a\in\mathcal A_F}(s-a)^{\mathsf T}\Gamma_K(s-a).
$$
对任意实向量 $w$，以 $q=\Gamma_K w$ 记零场线性响应。由 [Ding、Song、Sun 的有场协方差上界](https://arxiv.org/abs/2107.09243)，
$$
 \operatorname{Cov}_{K,tw}(\sigma_i,\sigma_j)
 \le \Gamma_K(i,j).
$$
在 $t=0$ 取二阶导数，用混合偏导可交换，得到
$$
 \partial_{K_{ij}}(w^{\mathsf T}\Gamma_K w)\le2q_i q_j
$$
其中单条无向边在哈密顿量中只出现一次。由于最优补偿唯一、连续，$\Phi$ 的边导数恰等于对固定的 $w=s-a(K)$ 取上述导数。此式也可用新旧两个极小点交叉代入夹住差商得到。

对 $\epsilon>0$ 极大化 $\Phi(K)-\epsilon\sum_{ij}K_{ij}$，和只取可变边。在极大点，仍有正耦合的可变边必须满足 $2q_i q_j\ge\epsilon$。但在 $F$ 上 $q_i\le0$，且 $a_i>0$ 意味着 $q_i=0$。故任何 $a_i>0$ 的点均孤立，进而 $q_i=-a_i$，矛盾。于是 $a=0$。由零场二点非负，$q$ 处处非负，从而在 $F$ 上为零。这又排除了所有正耦合的可变边。比较原耦合并令 $\epsilon\downarrow0$，得到 $\Phi(J)\le s^{\mathsf T}\Gamma^{\setminus F}s$，即 (6)。

代入随机幅度后，(2) 的左侧可加强为
$$
 h^{\mathsf T}\bigl(K_h-\mathbb E[R\Gamma^{\setminus F}R]\bigr)h .
$$
其中期望仍须按原图的幅度边缘。改用删边图的幅度边缘会改变这一步得到的量。
