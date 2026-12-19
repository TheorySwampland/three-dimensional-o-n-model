# 叶观测中不可省略的隐藏涨落

取[角广播树](broadcast.md)的固定 $d\ge3,J>0$，$\lambda=d s^2>1$，叶数 $n=d^L$，$Q_L$ 为带 $n^{-1/2}$ 权的叶振幅和，$\chi_L\asymp\lambda^L$。令 $r_i=\cos(2\theta_i)/2$，$t_i=\sin(2\theta_i)/2$，$p_i=|t_i|$，$u_i=r_i+1/2$。把[边缘化静态向量](transport.md)写成

$$
\widetilde V_i=\mathbb E\left[t_i n^{-1/2}\sum_{j\in I_L} t_j\mid (r_j)_{j\in I_L}\right].
$$

**结论。** 存在仅依赖 $d,J$ 的常数 $c,c'>0$，使

$$
\sum_{i\in I_L}\mathbb E\widetilde V_i^2\ge c e^{c'L}\chi_L^2.
$$

另一方面，$\sum_i(\mathbb E\widetilde V_i)^2=\chi_L^2$，且实际弱观测的条件均值方差仍由 $Ct\chi_L^2$ 控制。故即便限制在有界度、固定边耦合及叶集传递对称的情形，控制这个候选静态向量的二矩也比实际观测问题更强。本页没有排除以其他向量场完成同一分部积分。

## 跨根的倾斜

固定叶 $i$，设从根 $o$ 到 $i$ 的路径为 $\pi$。把 $\widetilde V_i$ 先对全部振幅作条件期望，如[长枝树](transport.md)所示，

$$
\mathbb E[t_i t_j\mid r]=p_i p_j\prod_{vw\in[i,j]} c(u_v,u_w),\qquad
c(a,b)=\tanh(J\sqrt{ab})\tanh(J\sqrt{(1-a)(1-b)}).
$$

这是非负函数。如果 $j$ 属于根的另一棵子树，路径在根拼接。取非负测试 $H$，仅依赖于从 $\pi$ 的非端点分出的旁枝叶振幅。按根振幅条件化，再沿 $j$ 所在枝平均，得到

$$
\mathbb E[H t_i t_j]=s^L\mathbb E[H F_i p_o],\qquad
F_i=p_i\prod_{vw\in\pi}c(u_v,u_w).
$$

由同一公式 $F_i p_o=\mathbb E[t_i t_o\mid r]$，且其均值为 $s^L/8$。令 $\mathbb E_\pi$ 表示将原律按 $8s^{-L}F_i p_o$ 倾斜后的期望。保留跨根的 $(d-1)n/d$ 个 $j$，得

$$
\mathbb E[H\widetilde V_i]\ge c\frac{\chi_L}{\sqrt n}\,\mathbb E_\pi H.
\tag{1}
$$

若 $v$ 是 $\pi$ 上的内点，由给定 $\theta_v$ 后两侧独立，且反向转移核相同，

$$
\mathbb E[t_o t_i\mid\theta_v]=s^L t_v^2.
$$

因 $\cos4\theta_v$ 仅依赖 $r_v$，于是每个这样的点都满足

$$
\mathbb E_\pi\cos4\theta_v=8\mathbb E[t_v^2\cos4\theta_v]=-\tfrac12.\tag{2}
$$

## 只用叶数据检测路径

对每个 $v\in\pi\setminus\{o,i\}$ 选择两棵不含 $i$ 的不同子树。若它们的深度为 $h$，分别取叶估计量

$$
U_{v,j}=\frac{\sum_{a\in I(v,j)}r_a}{d^h s^{h+1}},\qquad j=1,2.
$$

这里 $I(v,j)$ 是对应子树的全部叶。给定 $\theta_v$ 后二者独立，均值都为 $r_v$，且二矩一致有界。确实，不条件时二矩为 $\chi_h/(s^2\lambda^h)$。给定父角只把子树的根角密度乘一次有界转移核，故结论保持。因此

$$
T_v=8U_{v,1}U_{v,2}-1,\qquad
\mathbb E[T_v\mid\theta_v]=\cos4\theta_v,
\qquad \mathbb E[T_v^2\mid\theta_v]\le C.
$$

取大常数 $A$，把 $T_v$ 截到 $[-A,A]$ 得 $S_v$，令 $\delta=C/A$。条件均值误差至多 $\delta$，条件二矩仍至多 $C$。路径倾斜仅依赖路径本身，故由 (2) 有 $\mathbb E_\pi S_v\le-1/2+\delta$。考虑

$$
H=\prod_{v\in\pi\setminus\{o,i\}}(1-\epsilon S_v),\qquad
0<\epsilon\le (2A)^{-1}.
$$

各因子非负，且满足 (1) 的可测性。由 Jensen 和 $\log(1-z)\ge-z-2z^2$ 对 $|z|\le1/2$ 成立，

$$
\log\mathbb E_\pi H\ge (L-1)\big[(1/2-\delta)\epsilon-C'\epsilon^2\big].\tag{3}
$$

另一方面，给定整条路径上的角，所有选用的旁枝独立。因此在原律下

$$
\mathbb E H^2\le
\exp\{(L-1)(2\delta\epsilon+C\epsilon^2)\}
\mathbb E\exp\left(-2\epsilon\sum_{v\in\pi\setminus\{o,i\}}\cos4\theta_v\right).
$$

最后一项至多 $\exp(C''\epsilon^2 L)$。为见此，沿路径把 $B_j=\cos4\theta_{v_j}$ 写成 $B_j=a B_{j-1}+D_j$，其中 $a=I_4(J)/I_0(J)<1$，$D_j$ 对路径自然过滤为绝对值不超过二的鞅差。$\sum_{j=1}^{L-1}B_j$ 是 $B_0$ 及这些鞅差的线性组合，每个系数有界于 $(1-a)^{-1}$。$B_0$ 均值为零。逐次条件化并对有界均值零变量用 Hoeffding 引理即得所需上界。

先取 $\delta<1/8$，再取足够小的固定 $\epsilon$。由 (3) 有 $(\mathbb E_\pi H)^2/\mathbb E H^2\ge c e^{c'L}$。把它代入 (1)，用 Cauchy–Schwarz，最后对 $i$ 求和即得结论。

这里的乘积检测量只用到无噪声的叶振幅。若先加入强度 $t\asymp 1/\chi_L$ 的弱信号和单位高斯噪声，浅旁枝所能传回的信息随其深度改变。[角后验递推](broadcast.md)量化了这个差别。
