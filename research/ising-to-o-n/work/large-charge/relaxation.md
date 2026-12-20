# 从中性硬端的松弛时间得到逐荷能量下界

取零场铁磁 XY 的有限连通自由截面 $B$，采用[原时间一步传递](../lee/spectrum.md)。层内边各计半权，时间边为同一正强度。记 $K$ 为转移核，$\lambda_q$ 为整体旋转荷 $q$ 扇区首值，$\psi_0$ 为正单位真空，$E_q=\log(\lambda_0/\lambda_q)$，$m=E_1>0$。记 $\Delta_{0,+}$ 为荷零、关于 $\omega\mapsto-\omega$ 偶的空间中第一激发相对真空的能量，若无则为无穷。对整数 $l\ge2$ 写
$$
 Z_l(\varphi)=K^l(\mathbf0,\boldsymbol\varphi),\qquad
 t_l=-(\log Z_l)''(0),\qquad
 B_q(l)=\frac{\int e^{-\mathrm i q\varphi}Z_l(\varphi)\,d\varphi/(2\pi)}
                 {\lambda_0^l\psi_0(\mathbf0)^2}.
$$

## 全部荷的比较

存在绝对常数 $c>0$，对任意上述截面、任意 $l\ge2$ 及全部非零整数荷，令
$$
             S_l=l+\sqrt{l t_l/\Delta_{0,+}},
$$
则
$$
 \boxed{\qquad
 \frac{E_q}{|q|}\ge c\left[m+
          \frac1{S_l}\log(1+m S_l |q|)\right].
 \qquad}                                                              \tag{1}
$$
这里可对 $l$ 取最优值。不含截面点数的对数。在 $m S_l |q|\le1$ 有 $E_q\asymp m q^2$，反向用[双副本曲率上界](quadratic.md)。即使 $m S_l$ 很小，进入大荷区后仍有对数增益。[固定端二次窗](quadratic.md)也能给出这一小荷区的二次比较，本页同时控制窗外的能量。

更一般地，对任意整数 $N\ge2$，只要
$$
                    \log B_0(N)\le m N/2,                              \tag{2}
$$
即可以 $N$ 代替 (1) 的 $S_l$。这里仅测到硬端在中性子空间内的一个谱矩，允许低能量但小权重的中性激发。

## 中性谱矩到两倍长度的曲率

首先由[硬端谱矩 (3)–(4)](../lee/spectrum.md)及角反射不变性，
$$
 B_0(n)\ge1,\qquad \sum_q B_q(n)\le \exp(2\log(2)t_n),\qquad
 B_j(n+s)\le e^{-sE_j}B_j(n).
$$
$B_0$ 的真空项恰为一，角反射奇的连续特征函数在 $\mathbf0$ 为零。因而
$$
 B_0(n+s)-1\le e^{-s\Delta_{0,+}}(B_0(n)-1).                            \tag{3}
$$
若 (2) 成立，利用 $B_1(N)\le B_0(N)$ 得
$$
 \frac{B_1(2N)}{B_0(2N)}\le e^{-Nm/2}.
$$
将两个端面各接成一个自由角，上式左边正是其点积。由[两标签比较](../lee/phase/angle.md) $t\le 2G/(1-G)$，可知
$$
                    t_{2N}\le 2/(e^{Nm/2}-1)\le 4/(Nm).                \tag{4}
$$

说明 (2) 的一个统一选取。取 $N=\lceil C_0 S_l\rceil$，$C_0\ge8$ 为充分大的绝对常数。由[固定端串联](slab.md)，在原截面
$t_{\lfloor N/2\rfloor}\le C l t_l/N$。在 (3) 中从 $\lfloor N/2\rfloor$ 走到 $N$，得到
$$
     B_0(N)-1\le \exp(C l t_l/N-N\Delta_{0,+}/2)
                        \le \exp(-N\Delta_{0,+}/4).
$$
无穷隙时余项直接为零。若 $Nm\ge2$，此式已够。若 $Nm<2$，则 $lm\le2/C_0$。此时必有 $l t_l m\ge c_1$。确实，[中间层接线](bracket.md)给 $B_1(l)/B_0(l)\ge e^{-lm}$，再用两标签反向界 $t\ge G/(2(1-G))$ 即得。故
$$
      (N\Delta_{0,+})(Nm)\ge C_0^2 l t_l m\ge C_0^2 c_1.
$$
在 $0<x<2$ 上有 $\exp(-C_0^2 c_1/(4x))\le x/2$，只要 $C_0$ 充分大。因此 $\log B_0(N)\le B_0(N)-1\le Nm/2$。这是小一荷隙时无需另加 $\log(1/m)$ 的原因。

## 角分布全尾

任意长度 $d\ge2$ 都有如下加强版的[固定端下界 (1)](bracket.md)，
$$
                 d E_q\ge c |q|\log(1+|q|/t_d).                        \tag{5}
$$
只需证 $q\ge1$。写 $t=t_d$，$P_j=B_j(d)/\sum_i B_i(d)$，由接线只需下界 $\log(P_0/P_q)$。当 $t\ge1$ 且 $q\le C_2 t$，直接用所引固定端下界 $c\min(q^2/t,q)$，这里 $C_2$ 是下文选定的绝对常数。

对 $q\ge C_2 t$，利用[两端角乘积](../lee/phase/angle.md)给出的
$\sum P_j e^{u j}\le e^{t(\cosh u-1)}$，取 $u=\log(q/t)$，有
$$
             \log(P_0/P_q)\ge q\log(q/t)-q/2+\log P_0 .
$$
$P_0\ge c/\sqrt{1+t}$，因为方差是 $t$ 且各项不超过 $P_0$。因此 $\log P_0\ge-C-t/2$。取 $C_2$ 充分大即可吸收后两项。最后若 $t<1$ 且 $q<C_2 t$，则 $q<C_2$，$t>1/C_2$。由 $P_1/P_0\le 2t/(1+2t)\le2/3$ 与整数荷凸性，有 $dE_q\ge qdE_1\ge q\log(3/2)$，同样足够。至此 (5) 对所有荷成立。接线比较的极限先固定 $d,q,B$，将 $a$ 个长度 $d$ 的柱串起来并把中间接面接线，取 $a$ 次根再送 $a\to\infty$。

取 $d=2N$，合并 (4)、(5) 和 $E_q\ge m|q|$ 即得 (2) 下的结论。对上述 $N\asymp S_l$ 便得到 (1)。

## 题设的近线性窗

回到 $\beta_\chi$，$B=B_R$，取 $l=2R+2$、$T=\mathcal T_R$，写
$$
             b=R E_1(R),\quad d=R\Delta_{0,+},\quad
             U=1+\sqrt{T/d}.
$$
对所有 $R$ 和 $q\ne0$，有
$$
 \boxed{\qquad
     R E_q(R)/|q|\ge c[b+U^{-1}\log(1+bU|q|)] .
 \qquad}                                                              \tag{6}
$$
如果在一列截面有某个 $J\ge1$ 满足 $R E_J/J\le A$，就有
$\log(1+bJ)\le C A U$。特别在发散的曲率纪录上，由[真实谱窗 (1)、(6)](../lee/spectrum.md)可取 $J\asymp T$、$A$ 为绝对常数。因此存在模型常数 $C_3,C_4$ 使
$$
    bT\le C_3\qquad\text{或}\qquad
    \boxed{\quad R\Delta_{0,+}\le C_4 T/\log^2(2+bT).\quad}             \tag{7}
$$
第一支在大纪录上实际是 $bT\asymp1$，因 $lm$ 小时已证 $l t_l m\ge c_1$，不小时 $bT\gtrsim T$。第二支允许 $b$ 趋零而 $bT$ 增大，不要求全格二点非接触。若 $b\ge b_0>0$，与[软端阈值 (4)](threshold.md)可同时用，得到
$$
 R\Delta_{0,+}\le C_{b_0}\min\left\{
     \frac{T}{\log^2(2+T)},\frac{\log(2R)}{\log(2+T)}\right\}.            \tag{8}
$$
(1)–(6) 本身不需要临界性。后两式利用原柱纪录的近线性窗。对照有序相，$b$ 可以很小，(6) 的对数不会无条件给出固定荷增益。

若在临界点 $\liminf_R b>0$ 且 $\liminf_R d/T>0$，则 (6) 对每个固定正整数荷给
$\liminf_{R\to\infty} R E_q(R)/q\ge c'\log(1+q)$，最后才令 $q\to\infty$。更一般地，第二个条件可换成存在 $2\le N_R\le C R$ 满足 (2)。本文没有从 $\beta_\chi$ 推出这些附加条件，也没有排除 (7) 的任一支。
