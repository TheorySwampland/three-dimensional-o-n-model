# 条件 Lee–Yang 乘积中不能有方差逃向零权重

**研究推导，待复核。** 假设 W 和[可积二荷纪录](README.md#模型与假设)，在[重现窗](recover.md)的共同子列上。这里允许 $1\le k<N$，包括只留下一个 Ising 符号的情形。和[子窗幂界](window.md)相比，以下结论不给速率，但能去掉即使与大权重共存的全部高斯因子。

## 结论

令 $v\ge0$ 光滑紧支，$0\le U\le v_R$，可依赖整张振幅表。读条件图零场单轴乘积
$$
 Z_a^U(t)=\langle e^{tM(U)}\rangle_a
    =\prod_{j\ge1}(1+\lambda_j^U t^2/2),\qquad
 \lambda_1^U\ge\lambda_2^U\ge\ldots\ge0,\quad
 \sum_j\lambda_j^U=C_a(U),\quad\sum_j(\lambda_j^U)^2=D_a(U).
$$
每个有限图的磁读数有界，乘积无额外高斯因子。记 $\limsup$ 为先送偶周期体积再沿子列送 $R$。则
$$
 \boxed{\quad
  \lim_{m\to\infty}\limsup\mathbb E
              \sup_{0\le U\le v_R}\sum_{j>m}\lambda_j^U=0.
 \quad}                                                              \tag{1}
$$
所以从条件零点权重和总方差取任何共同分布极限时，几乎必然总方差等于极限权重之和。在[交错乘积 (3)](../../traceaxis/tilt.md#与普通源相同的交错)中，极限额外指数 $a$ 只能是零。这里给出了总质量的控制，单是首根权重能保持正底不够。

## 随场强下降的条件响应

先在有限图给定表及主窗 $U$。定义关于探针 $f$ 的线性型
$$
 H_t(f)=\frac{\langle M(f)e^{tM(U)}\rangle_a}{t Z_a^U(t)},\qquad
 H_0(f)=C_a(U,f).
$$
对每个非负 $f$，有 $0\le H_t(f)\le H_s(f)\le H_0(f)$，$0<s\le t$。确实用上引两侧交错，$H_t(f)/H_0(f)$ 为 $\prod_j (1+\mu_j t^2/2)/(1+\lambda_j^U t^2/2)$，$\mu_j\le\lambda_j^U$，零协方差处可由连续逼近或分离分量处理。特别
$$
            H_t(U)=\sum_j\frac{\lambda_j^U}{1+\lambda_j^U t^2/2}.    \tag{2}
$$
这些事实只对**给定表**的方向使用。不会把对表取平均后的量再当作单一乘积。

## 有一列细网格使加权二次矩有界

取 $F(r)=\int_{|y|\le r}G(y)^2\,dy$。存在 $\theta<1$ 及任意小二进 $r$ 使 $F(r/2)\le\theta F(r)$。否则取 $2^{-(3-2\rho)}<\theta<1$，反复迭代与 $F(r)\lesssim r^{3-2\rho}$ 矛盾。在这样的网格上，[小格构造](recover.md#在每个小格中只取一个坐标)中
$$
             F(r)\lesssim r^3G(r/2)^2\lesssim r^3 c^2 .
$$
末步取母密度中心的一小球即可。以下都取这些网格。任给固定非负光滑紧支测试 $u$，以它代替重现窗中的 $v$，记 $w_i=\int_{B_i}u$，$A_r=\sum_i w_i d_i(\phi_i)_R$，$d_i=D_R(\phi_i)/(\alpha c)$。关键是
$$
      \limsup\mathbb E\sum_i w_i d_i^2 C_a(v_R,(\phi_i)_R)
                  \lesssim_{u,v}1.                                 \tag{3}
$$
因 $d_i$ 只读振幅，每项除去 $w_i$ 可直接传到联合极限，成为
$$
               \frac{\mathbb E[D(\phi_i)^2 X(v)X(\phi_i)]}
                       {\alpha^2 c^2}.
$$
由[分解 (2)](recover.md#所用的联合极限)及高斯缩并，分子为
$$
  \mathbb E D(\phi_i)^2\,G(v,\phi_i)
  +2\alpha^2\iint \phi_i(y)\phi_i(z)(Gv)(y)G(y-z)(G\phi_i)(z)\,dy\,dz .
$$
第一项由 $r^{-3}F(r)\lesssim c^2$ 和有界的 $Gv$ 控制，第二项由 $\|G\phi_i\|_\infty\lesssim c$ 控制。故 (3) 成立。这一步若仅用 $C_a(v_R,(\phi_i)_R)\le\sqrt{C_a(v_R)C_a((\phi_i)_R)}$ 会损失一个发散的因子。

## 换序只用正响应

要证明对每个如上 $u$，
$$
            \lim_{t\to\infty}\limsup\mathbb E
                      \sup_{0\le U\le v_R} H_t(u_R)=0.              \tag{4}
$$
只需正整数 $t$。若不成立，选图列、$t_j\to\infty$ 和相应的 $U_j$ 保持期望正底。有限图上最大值由连续性可按可数逼近选择。取对角列时只涉及可数个固定测试的物理矩，故可同时要求所用的全部固定矩收敛。取 $n$ 充分大，令 $J=\mathbf1_{\{C_a(v_R)\le n\}}$。删去 $J=0$ 的部分仍有正底，因为 $H_t(u_R)\le C_a(v_R,u_R)$ 的二次矩以及 $\mathbb E C_a(v_R)$ 有界。

现在保持这份 $U_j$，对所有固定正整数 $s$，连同一个固定的非负光滑窗 $w$，取进一步子列使
$$
       P_s=\lim_j\mathbb E J H_s(u_R),\qquad
       B_s=\lim_j\mathbb E J H_s(w_R)
$$
存在。$w$ 选到在所有有关网格上 $\sum_i w_i\phi_i\le w$。两个数列非负递减，$P_s$ 有一致正底。下证矛盾。

* 固定 $s$ 时，以 $J e^{sM(U)}/Z_a^U(s)+1-J$ 换测度。密度二阶矩至多 $e^{2ns^2}$，在 $J=0$ 时未倾斜，条件磁均值为零。由 Cauchy 和[重现估计 (1)](recover.md#有限维随机窗)，
$$
 \limsup_j |\mathbb E J H_s(u_R-A_r)|\lesssim_s e^{ns^2}r^{2-\rho}.
$$
* 固定 $r,t$ 时，用同样的密度及[有限维费用 (3)](window.md#有限维观察的费用)，熵至多 $2nt^2$。于是
$$
 \limsup_j |\mathbb E J H_t(A_r)|
       \lesssim r^{2-\rho}(\sqrt n+r^{-3/2}/t).
$$
* $t\ge s$ 时，$H_s-H_t$ 是正线性型，且在非负探针上至多为 $C_a(v_R,\cdot)$。用权重 $J w_i(H_s-H_t)((\phi_i)_R)$ 作 Cauchy，结合 (3)，得
$$
       \limsup_j \mathbb E J|(H_s-H_t)(A_r)|
                               \lesssim (B_s-B_t)^{1/2}.
$$

三式合用，按 $j\to\infty$、$t\to\infty$、$r\downarrow0$ 的顺序得 $P_s\lesssim (B_s-B_\infty)^{1/2}$。再送 $s\to\infty$ 即矛盾，证明 (4)。这也给出为何需要正探针的比较。单独两次使用改变测度估计不能这样交换网格与场强。

## 从响应到谱尾和零场表上的似然

取 $u=v$。由 (2) 及 $H_t(U)\le H_t(v_R)$，对每个 $m\ge1$，
$$
       \sum_{j>m}\lambda_j^U
          \le H_t(v_R)+\frac{t^2 C_a(v_R)^2}{2(m+1)} .
$$
固定 $t$ 送 $m\to\infty$ 再送 $t\to\infty$ 即证 (1)。另外，对于沿所选列任意趋于无穷的场强 $T$，
$$
        \mathbb E\sup_{0\le U\le v_R}\frac{\log Z_a^U(T)}{T^2}
                         \longrightarrow0 .                        \tag{5}
$$
事实上对 $T\ge t$，在 $[0,t]$ 上对数导数用 $sC_a(v_R)$ 控制，在 $[t,T]$ 上用 $sH_t(v_R)$ 控制。这里及以下若按对角列使用，周期须按所用物理极限取充分大。

对确定性 $U=v_R$，令 $d$ 为物理单色相对亏损，$C_0(v_R)\to\sigma^2>0$。若 $T\to\infty$ 且 $T^2d\to0$，则物理配分满足 $\log\mathbb E_a Z_a^U(T)/T^2\to\sigma^2/2$，用[实源乘积的二次及四次界](xy.md#实场给出的有限图尺度)即可。以 $\pi_0$ 表原振幅律，$\pi_T$ 表物理实场后的振幅律，于是
$$
    \boxed{\quad T^{-2}\log\frac{d\pi_T}{d\pi_0}
       \ \longrightarrow\ -\sigma^2/2\quad\text{于 }L^1(\pi_0).
           \quad}                                                   \tag{6}
$$
这确定了反向相对熵的首项，并迫使两份振幅律的总变差距离趋于一。这里的 (5)、(6) 都在零场表上作平均。[条件零点判据](../trace/score.md#对数似然的自适应误差)需要的是在实场后的表上控制似然上尾及曲率，(6) 没有给出该控制。
