# 仅用有限正场区间的无条件刚度上界

取[端点比较](endpoint.md)的三维最近邻 XY 与 $\beta=\beta_\chi$。齐次正场量均先取全格自由极限，记
$$
 M=M(h),\quad \chi=M/h,\quad \xi=\xi(h),\quad m=m_T(h),\quad
 Q=h M\xi^3,\quad H=(hM)^{-1/3},\quad v=1/(mH).
$$
取充分小的固定 $h_0>0$。令
$$
 A(h)=M(h)^3/h=\chi M^2,\quad
 N(h)=1+\sup_{h^3\le u\le h} A(u).
$$
以下保留两个实际的状态方程读数，没有预设它们有界。

## 结论

若 $0<h\le h_0$ 是长度比纪录，即 $v(h)\ge v(u)$ 对所有 $h\le u\le h_0$ 成立，则
$$
 \boxed{\quad
 v(h)\le C\big(1+Q(h)^{4/3}\big)\,N(h)A(h)^3 .
 \quad}                                                               \tag{1}
$$
因此设
$$
 D_R=1+\sup_{R^{-10}\le u\le h_0} A(u),\qquad
 U_R=1+\sup_{R^{-4}\le u\le h_0}Q(u),
$$
空区间的上确界取零。对原自由侧壁、固定端柱及化学势压强有
$$
 \boxed{\qquad
 \mathcal T_R\le C U_R^2 D_R^4,\qquad
 g_{\beta_\chi}(\mu)\le C |\mu|^3 U_{1/|\mu|}^2 D_{1/|\mu|}^4 .
 \qquad}                                                             \tag{2}
$$
压强式取充分小的非零 $|\mu|$。这里的 $D_R$ 是正场曲线上的上确界，与[长度比较](length.md)中的零场点积记号不同。特别地，若 $Q$ 一致有界，$M(h)^3/h\le C\log^{\gamma}(2/h)$，$\gamma\ge0$，则 $\mathcal T_R\le C'\log^{4\gamma}(2R)$。式 (1) 只在具体长度比纪录上调用 $Q$，无需知道比该点更小的场上的二阶矩。右侧的 $N(h)$ 也只需知道一个有限窗口。

## 位置计数只需有限距离

临界磁化下界和[铁磁核的二阶矩](length.md)给
$$
 A\ge c>0,\quad c\sqrt\chi\le\xi\le1/m\le C\chi,
 \quad \chi\le h^{-1},\quad m\to0,\quad \xi\to\infty.                  \tag{3}
$$
其中 $\chi\le C\xi^2$ 是零场点积红外上界及 $2K_h\le G$ 的直接结果。简写 $N=N(h)$。设
$$
 d=\lceil C_1\chi\rceil,
$$
取固定 $C_1$ 使 $d\ge 1/m$。对 $10\xi\le r\le d$，在[实场远端估计 (5)](cluster.md)中用 $r'=\lfloor r/5\rfloor$，取
$$
 u=(A/N)^{1/4}(\xi/r')^{3/2}.
$$
由 $N\le1+h^{-3}$ 及 $r'\le C\chi\le C\xi\sqrt\chi$，有 $u\ge c h^{3/2}\ge h^2$ 对充分小 $h$ 成立，且 $u\le1$。故 $M(uh)/M(h)\le (Nu/A)^{1/3}$，得到只在半径 $\lfloor r/5\rfloor$ 以外按该文定义的一臂读数
$$
 d_{r'}\le C (N/A)^{1/4}\sqrt{\xi/r}.
$$
相应地，在实际吸收过程的时刻 $n$，
$$
 \Pr(|Z-z_n|>r\mid\mathcal F_n)
 \le \frac C{\ell_n}(N/A)^{1/4}\sqrt{\xi/r}
 \qquad (10\xi\le r\le d).                                         \tag{4}
$$

取预定的 $B>1$，设 $\varepsilon=c_B/A$，$s=\lceil K_B \xi\sqrt{N A^3}\rceil$。常数 $c_B>0$ 充分小，$K_B$ 充分大，故 $\varepsilon\le1/2$、$s\ge 10\xi$。若 $ms\ge c_2$ 对某固定小 $c_2>0$ 成立，则
$$
 v\le C_B Q^{1/3}\sqrt{NA^3},
$$
已给 (1)。以下可令 $ms<c_2$，故 $s\ll d$，所需的固定小比例可事先选定。

按[端点位置计数](endpoint.md)从 $\ell_n\ge\varepsilon$ 的时刻选择中心 $x_i$，新中心距前一中心大于 $12s$。对相邻中心距离截为
$D_i=\min\{|x_{i+1}-x_i|,d\}$。
当 $12\le l<d/s$ 时，(4) 和下一中心的条件终点律给出
$$
 \Pr(\sigma_{i+1}<\infty,\ D_i>ls\mid\mathcal F_{\sigma_i})
      \le C(c_B\sqrt{K_B})^{-1} l^{-1/2}.
$$
下一个中心出现时的判断也只用到半径 $ls/2\le d$ 的估计。若 $c_B\sqrt{K_B}$ 足够大，如该文的条件指数矩论证，给定 $Z_1\ge t$，以趋一概率有
$$
 k+\sum_{i<k}\log(1+D_i/s)\le12mt,\qquad
 \#\{n\}\le C\chi mt .
$$
这里先定 $h,t$ 后送有限自由盒穷竭，最后令 $t\to\infty$。去掉截断多出的对数和至多
$$
 \sum_{i<k}|x_{i+1}-x_i|/d\le \#\{n\}/d\le C mt ,
$$
因为相邻中心之间用掉互不重合的时间段。故不截断的取整位置列表数仍至多 $e^{C_* mt}$，其中 $C_*$ 与 $B$ 无关。这个截断使 $h^3$ 以下未知的场曲线不影响 (1)。

## 选择缓变轮廓

仍按[端点比较 (8)–(10)](endpoint.md)，在高磁化中心附近保留 $h$，其它位置用 $Bh$，轴向坡长 $l=\lfloor\lambda/m\rfloor$，$\lambda$ 充分小且固定。低磁化位置每步代价至多 $C_B M^2\varepsilon$，其它位置由远处增场给 $C_B M^2 d_s$。由 (4) 前的实场估计（取 $r=5s$）有 $d_s\le C/(A\sqrt{K_B})$。故总开路代价至多
$$
 C_B \chi M^2 (\varepsilon+d_s)mt
       \le C_B (c_B+K_B^{-1/2})mt\le mt .
$$
先取 $c_B$ 小，再取 $K_B$ 大即可。由 (3)，当 $h$ 充分小且 $ms<c_2$，取 $c_2$ 足够小，非恒定层的总数至多 $t/4$。于是有一组列表与终点 $z_1\ge t$，按该文 (9) 和[缓变配分代价](smoothfield.md)，
$$
 -(C_*+2)mt-o(t)\le \log K_a(0,z)
 \le -m_T(Bh)t/2+C_B mt\,\rho s^2 m .
$$
其中 $a$ 为实际非齐次场。注意 $\rho=hM\xi^2$，因而
$$
           \rho s^2 m\le C_B Q^{4/3} NA^3/v .
$$
对长度比纪录有 $m_T(Bh)/m\ge H(h)/H(Bh)\ge B^{1/3}$，因为 $M$ 不减且 $Bh\le h_0$。取 $B$ 使 $B^{1/3}>2(C_*+3)$，再按前述顺序定常数，送 $t\to\infty$ 即得 (1)。$Bh>h_0$ 或 $h$ 尚不足够小时，固定正场紧区间可调大常数覆盖。

## 纪录外的应用

对充分小的 $|\mu|$，取 $m_T(h)=2|\mu|$。由 (3) 和 $\chi\ge c h^{-2/3}$ 得 $h\ge c|\mu|^3$。在 $[h,h_0]$ 取 $v$ 的最大点 $h'$，其存在性用[正场连续性](../lee/slit.md)，它满足 (1)。设 $R=1/|\mu|$，充分大时 $h'\ge h\ge R^{-4}$，且 $(h')^3\ge R^{-10}$。由[屏蔽式](length.md)，
$$
 \frac{g_{\beta_\chi}(\mu)}{|\mu|^3}
 \le C \frac{Q(h)}{m_T(h)\xi(h)}
 = C Q(h)^{2/3} v(h)
 \le C U_R^{2/3}(1+U_R^{4/3})D_R^4.
$$
这给 (2) 第二式。对足够大的刚度纪录取 $m_T(h)=c_*/R$，仍有 $h\ge c/R^3$，由[刚度纪录的正场归约](length.md)同样得到 (2) 首式。非纪录使用此前的最大值和 $D_R,U_R$ 不减。该步使用的正是题设自由侧壁的格点转移算子。

临界点用于 (3) 的磁化下界及点积红外上界。本文没有证明 $U_R,D_R$ 一致有界。本结果在它们缓慢增长时无需另加尺寸对数。
