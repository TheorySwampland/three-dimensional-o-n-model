# 单条触面迹的容量与局部大重叠

**研究稿，待复核。** 取三维最近邻零场铁磁 XY，在自由磁化率阈值 $\beta_\chi$ 用自由态。对 $|x|=|x|_\infty$，$Q_r=\{x:|x|\le r\}$，置
$$
 \begin{gathered}
 G(x)=\langle s_0\cdot s_x\rangle,\quad g(n)=G(ne_1),\quad
 X_n=\sum_{Q_n}G,\quad A_n=X_n/n^3,\quad D_n=A_nX_n,\quad
 \mathcal B_n=\sum_{Q_n}G^2,\\
 W_n=ne_1+Q_{\lfloor n/8\rfloor}.
 \end{gathered}
$$
假设 W 指按方差定标的磁场各标度子列极限的四点均满足 Wick 分解。称 $g(n)\ge\kappa A_n$ 为合格，固定[坏尺度选择](rootbubble.md)中足够小的 $\kappa>0$。常数可以依赖模型、$\kappa$ 和下文固定的 $\delta$。

先固定 $n$，取关于 $x_1=0$ 对称的自由盒穷竭。在同一盒内取两份独立的[折叠真空](../sector/residue/fold-moment.md)，以 $p,q$ 分别标记两份中触面的迹。第一份在 $x$ 的各迹份额为 $L_p(x)$，是该迹在 $x$ 的接合对应的均匀单纯形坐标之和，$\Lambda_x=\sum_p L_p(x)\le1$。第二份用波浪号标明。用 $\mathbb E_i,\Pr_i$ 分别对第 $i$ 份取平均和概率。只在第一份中按窗内质量取一条迹，写
$$
 U_p=\sum_{W_n}L_p,\qquad
 \mathscr U=\mathbb E_1\sum_p U_p,\qquad
 \widehat{\mathbb E} f=\frac{\mathbb E_1\sum_p U_p f(L_p)}{\mathscr U}.
$$
零质量的迹略去。这样得到的 $\widehat{\Pr}$ 是对真空与一条迹的联合加权，分母是确定数。下文把 $L_p$ 限在 $W_n$ 内并在窗外补零，$L_p(F)=\sum_{x\in F}L_p(x)$。对非空有限集 $F$ 用[正容量](boxcapacity.md)
$$
 C_+(F)=\left(\min_{\mu\ \text{为}\ F\ \text{上的概率}}
                     (\mu,G\mu)\right)^{-1},\qquad
 (u,Gv)=\sum_{x,y}u(x)G(x-y)v(y).
$$
这里用全格自由态核，$C_+(\varnothing)=0$。

## 两个等价判据

在 W 下，以下三条等价。

1. 全尺度 $\mathcal B_R\lesssim D_R$。
2. 对每个固定 $0<\eta<1$，
$$
 \boxed{\quad
 \lim_{\varepsilon\downarrow0}\sup_{n\ \mathrm{合格}}
  \limsup_{\rm box}\widehat{\Pr}
  \left\{\exists F\subset W_n:\ L_p(F)\ge\eta U_p,\quad
             C_+(F)\le\varepsilon U_p/D_n\right\}=0 .
 \quad}                                                            \tag{1}
$$
3. 固定任意 $0<\delta<1/3$。对 $t\ge1$，$l_{n,t}=\lceil n t^{-\delta}\rceil$，令
$$
 \begin{aligned}
 Z_{pq}(F)&=\sum_{x\in F}L_p(x)\widetilde L_q(x),\qquad
 Z_p=\sum_q Z_{pq}(W_n),\\
 M_p(l;F)&=\max_{q,\ z\in W_n} Z_{pq}(F\cap(z+Q_l)),\\
 Y_p(t)&=\frac{tD_n}{A_n U_p}\Pr_2\{M_p(l_{n,t};W_n)\ge tD_n\}.
 \end{aligned}
$$
空的最大值为零。对每个固定 $\eta>0$，
$$
 \boxed{\quad
  \lim_{t\to\infty}\sup_{n\ \mathrm{合格}}
       \limsup_{\rm box}\widehat{\Pr}\{Y_p(t)>\eta\}=0 .
 \quad}                                                            \tag{2}
$$

(1) 完全去掉了第二份真空。相对[整份真空的条件尾判据 (7)](rootisolation.md)，(2) 固定一条带份额的迹就可以检验条件概率，$Y_p(t)$ 对所有这样的迹一致有界。以下证明还把 (1) 与 (2) 失败时的见证放在同一条迹的同一子集上。

## 定量结论

假设 W，沿合格尺度 $n\to\infty$ 且 $\rho=D_n/\mathcal B_n\to0$。简写 $A=A_n$，$D=D_n$，$B=\mathcal B_n$。有固定 $a>0$，使对 $t=a/\rho$、$l=l_{n,t}$，充分大的 $n$ 和随后充分大的自由盒，至少有固定正数的 $\widehat{\Pr}$ 概率选到如下的迹 $p$。写 $U=U_p$，则
$$
 U\le C X_n,\qquad (L_p,G L_p)\le C B U,\qquad Y_p(t)\ge c .
                                                                    \tag{3}
$$
存在 $F\subset W_n\cap\{L_p>0\}$，只依赖 $L_p$ 和第二份的分布，在抽取第二份之前即可确定，使
$$
 \begin{gathered}
 L_p(F)\ge c U,\qquad
 c B\le \sum_{|y-x|\le 2l}G(x-y)L_p(y)
      \le (G L_p)(x)\le C B\qquad(x\in F),\\
 \boxed{\qquad
  C_+(F)\asymp U/B,\qquad
  \Pr_2\{M_p(l;F)\ge c' B\}
               \asymp A C_+(F)\asymp A U/B\le C\rho .
 \qquad}                                                           \tag{4}
 \end{gathered}
$$
这里 $c'>0$ 是固定常数。概率针对第二份的**同一条迹**在某一个小盒内的大重叠。普通命中事件可能更大。

## 条件矩与正向推论

在合格尺度的深窗内，由[位置比较](../infrared/scale.md)及[深窗估计](rootbubble.md)，对 $x,y\in W_n$ 有
$$
 b_x=\mathbb E_2\widetilde\Lambda_x
       =G^{\rm box}(x,x')\asymp A,\qquad G(x-y)\ge cA ,
$$
$x'$ 为镜像。后一式也直接来自 $|x-y|_1\le 3n/4$。所有比较对固定 $n$ 的充分大盒成立，起始盒大小可以依赖 $n$，常数一致。由[触面二点 (8)](../sector/residue/fold-moment.md)，
$$
 J(x,y)=\mathbb E_2\sum_q\widetilde L_q(x)\widetilde L_q(y)
 \le \mathbb E_2\widetilde\Lambda_x\widetilde\Lambda_y
 \le C(A^2+A G(x-y))\le C' A G(x-y).
$$
故 $\mathscr U\asymp X_n$。给定第一份的任意一条迹，有
$$
 \mathbb E_2 Z_p\asymp A U_p,\qquad
 \mathbb E_2 Z_p^2\le C A (L_p,G L_p),\qquad
 0\le Y_p(t)\le C .                                                 \tag{5}
$$
同时对第一份使用同样的 $J$，得
$$
 \begin{aligned}
 \widehat{\mathbb E} U_p
   &=\mathscr U^{-1}\sum_{x,y\in W_n}J(x,y)\le C X_n,\\
 \widehat{\mathbb E}\frac{(L_p,G L_p)}{U_p}
   &=\mathscr U^{-1}\sum_{x,y\in W_n}J(x,y)G(x-y)\le C B .
 \end{aligned}                                                     \tag{6}
$$
这里用 $W_n-W_n\subset Q_n$。

若有全尺度比较，则 (1) 括号内的事件使
$$
 (L_p,G L_p)\ge \frac{L_p(F)^2}{C_+(F)}
                  \ge \eta^2 U_p D/\varepsilon ,
$$
因为 $G\ge0$ 且可用 $L_p|_F$ 归一化试验容量。由 (6) 事件概率至多 $C\varepsilon/\eta^2$。对 (2)，由 (5) 的二矩，
$$
 Y_p(t)\le C\,\frac{(L_p,G L_p)}{tD U_p},\qquad
 \widehat{\mathbb E}Y_p(t)\le C B/(tD)\le C'/t .
$$
这两个正向推论都不需要 W。

## 从大重叠事件选出一条迹

在 W 下沿定量结论中的合格尺度。置 $Z=\sum_p Z_p$，由[最大重叠 (3)](rootbubble.md) 取 $c_0>0$，使
$$
 \Pr(E)\asymp\rho,\qquad E=\{Z\ge c_0 B\}.
$$
按[小盒集中 (6)](rootisolation.md)，取 $a=c_0/2$，$h=tD=aB$，则
$$
 \mathbb E[Z-\max_p M_p(l;W_n)\mid E]
         \le C D(n/l)^3\le C' B\rho^{1-3\delta}=o(B).
$$
这两条输入也可先取盒下极限或上极限，再把常数放宽用于充分大的盒。于是
$$
 \Pr\{\max_p M_p(l;W_n)\ge h\}\ge c\rho .
$$
关键是按 $U_p$ 选迹后，条件概率的归一化恰好消去这个权重。由并集界
$$
 \widehat{\mathbb E}Y_p(t)
  =\frac{h}{A\mathscr U}\mathbb E_1\sum_{p:U_p>0}
                \Pr_2\{M_p(l;W_n)\ge h\}
  \ge \frac{ch\rho}{A\mathscr U}\ge c_1>0 .
$$
用 (5) 的一致有界性，得到 $\widehat{\Pr}\{Y_p(t)\ge c_1/2\}\ge c_2>0$。再由 (6) 丢去至多 $c_2/2$ 的概率，可以同时满足 (3)。

## 在抽取第二份之前确定子集

固定满足 (3) 的 $p$。对第二份的每个 $q$，在 $W_n\cap(z+Q_l)$，$z\in W_n$ 中选取使 $Z_{pq}$ 最大的盒窗交集 $C_q$，平局按固定次序。令 $T_q=\mathbf1_{\{Z_{pq}(C_q)\ge h\}}$。定义
$$
 d_x=\frac{1}{b_x}\mathbb E_2
       \sum_q T_q\mathbf1_{\{x\in C_q\}}\widetilde L_q(x)
                  \qquad(x\in W_n).
$$
则 $0\le d_x\le1$，且
$$
 \sum_x L_p(x)b_x d_x
   =\mathbb E_2\sum_q T_q Z_{pq}(C_q)
   \ge h\Pr_2\{M_p(l;W_n)\ge h\}\ge c A U .                          \tag{7}
$$
当 $T_q=1$ 且 $x\in C_q$ 时，$C_q\subset x+Q_{2l}$，所以
$$
 h b_x d_x\le
 \sum_{|y-x|\le2l}L_p(y) J(x,y)
 \le C A\sum_{|y-x|\le2l}G(x-y)L_p(y).
$$
取
$$
 F=\{x\in W_n:L_p(x)>0,\ d_x\ge c_3,\ (G L_p)(x)\le C_3B\}.
$$
在 (7) 左侧删去 $d_x<c_3$ 的代价至多 $C c_3 A U$。由 (3)，删去 $(G L_p)(x)>C_3 B$ 的代价至多 $C A U/C_3$。取固定小 $c_3>0$ 和大 $C_3$，剩余量至少 $c_4 A U$。这就给出 (4) 的质量和两侧势估计。

以 $L_p|_F/L_p(F)$ 试验容量，再用 (3)，得 $C_+(F)\ge cU/B$。反向对任意支于 $F$ 的概率 $\mu$，由 $G$ 作为自旋相关核的半正定性，
$$
 cB\le(\mu,G L_p)
      \le (\mu,G\mu)^{1/2}(L_p,G L_p)^{1/2}
      \le C(\mu,G\mu)^{1/2}(BU)^{1/2}.
$$
故 $C_+(F)\le C U/B$。此处没有要求逆核的非对角元具备符号。

还需把势的高值转回同一盒内的大重叠概率。(7) 限到 $F$ 的结论是
$$
 \mathbb E_2\sum_q T_q Z_{pq}(C_q\cap F)\ge c_4 A U .
$$
另一方面 $\mathbb E_2\sum_q T_q\le \mathbb E_2 Z_p/h\le C A U/B$。因此丢掉所有 $Z_{pq}(C_q\cap F)<c'B$ 的项，只要固定 $c'>0$ 足够小，仍剩至少 $c_4 A U/2$。令 $H=\{M_p(l;F)\ge c'B\}$，则
$$
 c_4 A U/2\le \mathbb E_2[Z_p\mathbf1_H]
          \le (\mathbb E_2 Z_p^2)^{1/2}\Pr_2(H)^{1/2}
          \le C(ABU)^{1/2}\Pr_2(H)^{1/2}.
$$
所以 $\Pr_2(H)\ge c A U/B$，上界由 (5) 的一矩直接得到，证毕。

## 反向推论与缺口

若全尺度比较失败，取 $\mathcal B_R/D_R\to\infty$。由[坏尺度选择](rootbubble.md)，从 $R$ 开始倍增至首次 $X_{2n}\ge(3/2)X_n$，在此之前每步 $D$ 下降。临界下界 $X_s\gtrsim s$ 保证停止，新增壳上 $G\le g(n)$ 保证合格。故得到上述 $\rho\to0$ 的合格列。(3) 在 $t=a/\rho\to\infty$ 否定 (2)，而 (4) 在 $\varepsilon=C\rho\to0$ 否定 (1)，两者均取充分小的固定 $\eta>0$。这给出各自的反向推论。临界性还经[单对大重叠下界](rootbubble.md)进入 (7) 前的选迹步骤。

因此，若能独立排除一条按质量选出的迹把正比例质量放在 $C_+(F)=o(U_p/D_n)$ 的集合上，便能由 (1) 和[平方泡图的推论](rootbubble.md)得到非高斯子列。仅用 (6) 时，(1) 内概率上界仍含 $\mathcal B_n/D_n$。本文未证明该一致排除，也未得到扭转刚度上界。

