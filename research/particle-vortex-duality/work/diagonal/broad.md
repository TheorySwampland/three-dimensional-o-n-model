# 物理质量趋大时对每个动量的相对比较

**研究推导，待复核。** 在[缓慢增长的窗口](slow.md)合入[移动格动量](../lattice/coefficient.md)与[正裸质量的均化](resolvent.md)，得到一个保留格点色散的公式。它能读出趋于零的高频校正，还允许质量尺度进入乃至超过格点截止。取同一 GG 处方，固定 $e,d,\kappa$，先在每层取周期热力学聚点，$g=e\sqrt\epsilon,\ \epsilon=d5^{-N}$。$\mu=\epsilon\sqrt{t_N},\ \sigma=\mu^2/2$。

## 结论

令 $K^{(\sigma)}(p)$ 为[参数 $\sigma$ 的自由复标量角 Hessian (3)](polarization.md#自由标量的格步计算)。在第一基本胞令 $R=*d,\ \Lambda=4\sum_i\sin^2(p_i/2)$，$P$ 为无散投影，记
$$
        Q^{(\sigma)}(p)=
          \frac{R(p) K^{(\sigma)}(p) R(p)^*}{\Lambda(p)^2}.
$$
对任意 $t_N\to+\infty$，没有增长速率条件，有
$$
 \boxed{\quad
       \Gamma_N=(1+o(1)) K^{(\sigma)},\qquad
       P-\Sigma_N=(1+o(1))g^2 Q^{(\sigma)} .
       \quad}                                                        \tag{1}
$$
意思是各有一对带共同 $1\pm\delta_N$ 的半正定型界，$\delta_N\to0$，在全部 $p\ne0$ 本质一致。单侧律上的连续代表可逐点使用。$\Gamma_N$ 和 $\Sigma_N$ 分别为实际物质流及动能单位磁通的协方差。由[精确关系 (5)](symbol.md#从轴到所有格点动量)，两式等价。

记 $A_\sigma(k)=3+\sigma-\sum_i\cos k_i$，置
$$
      \Xi(\sigma)=\frac12\int_{[-\pi,\pi]^3}
                 \frac{\sin^2 k_1\sin^2 k_2}{A_\sigma(k)^4}
                                  \frac{d^3k}{(2\pi)^3}.
$$
则在单侧律上
$$
 \boxed{\quad
     1-U_{N,t_N\pm}\sim g^2\Xi(\sigma),\qquad
     \Xi(\sigma)\sim
     \begin{cases}
       1/(24\pi\sqrt{2\sigma}),& \sigma\downarrow0,\\
       1/(8(3+\sigma)^4),&\sigma\to\infty .
     \end{cases}
   \quad}                                                           \tag{2}
$$
若另满足[点单极刚度等式](saturation.md#结论)的裸质量条件，特别是 $\liminf\sigma>0$，在各层固定参数先送格步距离有
$$
  \frac{g^2}{4\pi^2 b^2}\lim_{|x|\to\infty}
              4\pi|x|\left(\frac{z_b(x)}{m_b}-1\right)-1
                       \sim g^2\Xi(\sigma),\qquad b\ne0 .          \tag{3}
$$
这里 $m_b$ 是该层同一整数荷的裸平台。**未**由此把 (3) 扩展到 (1) 的全部质量。

## 正裸质量离开零

先设 $\sigma\ge\delta>0$。按[反项首项](counterterm.md)，实际裸参数 $\nu=\sigma+O(g^2)$，$\lambda=\kappa g^2$，故 $\nu\ge\delta/2$。证明比 (1) 略强的
$$
   \left\|P-\Sigma_N-g^2Q^{(\sigma)}\right\|
                     \le C_\delta g^4 (3+\sigma)^{-4} .             \tag{4}
$$
固定 $\delta$ 后允许常数依赖 $e,\kappa,d$。下述闭路估计以 $A=3+\nu$ 记站点率。

[有停留时间的圈展开](hop.md#绝对连通展开)中，无相位的回退圈选零填面。其余无绕相位需至少四步。对 $\nu\ge\delta/2$，按该页 (5) 后的根树估计，只要标记一枚有相位的圈并乘任意固定次幂的长度，总和按单位体积至多 $C_\delta A^{-4}$。确实积分停留时间后只需
$$
             \sum_{l\ge4} l^C
              \left(\frac{3 e^{\theta\min(\nu,1)}}{3+3\nu/4}\right)^l
                                 \le C_\delta A^{-4}.
$$
直径与填面面积分别至多总长度的常数倍及平方，另乘总长度的任意固定幂也可由保留的指数余量给出。因而 [Hessian 的绝对行和](hop.md#行和) 至多 $K=C_\delta A^{-4}$。

用[预解式 (2)](resolvent.md#单频率的分解)的 $a=4\pi^2/g^2,\ B=V''(Z)$。以 $(E B)(p)$ 换 $\mathcal A(p)-aI$ 只付 $C K^2/a$。还能把 $(E B)(p)$ 换成 $V''(0)(p)$，代价至多 $C_\delta g^2 A^{-4}$。逐个连通项使用偶性和
$$
       1-E\cos(2\pi(S,Z))\le
                   2\pi^2 E(S,Z)^2\le C g^2\|S\|_2^2 ,
$$
$S$ 是所有填面的和。最后一步用[强凸方差界](marked.md#去掉随机预解式)，$\|S\|_2^2$ 只多总步数的四次幂。估计在有限环面的无绕项成立，先送体积再撤长度截断。

将 $\lambda$ 改为零，$V''(0)$ 的变化至多 $C_\delta\lambda A^{-4}$。一枚有相位的根圈自己的因子与一的差至多 $\lambda T_\omega^2$；含另一枚圈的绝对根树和，先在根处分支，至少一条树边。按[停留时间界 (5)](hop.md#绝对连通展开)，子树势能积分至多 $C\lambda T_\omega$，故非空子树和至多 $C\lambda T_\omega e^{h(\omega)}$，$h=\nu T_\omega/4$。所需长度幂仍可先提入各活动度，停留时间幂按率 $3+3\nu/4$ 的指数矩求和。由此得所述界，含无步圈。再将 $\nu$ 改为 $\sigma$，自由圈按长度 $l$ 的因子 $A^{-l}$ 求一次导，付 $C_\delta g^2 A^{-4}$。

限制到横向空间，零场自由 Hessian 就是 $(2\pi)^2Q^{(\sigma)}$。沿 $h=Rv$ 求两次导时只读闭路相位 $2\pi(j,v)$，可取 $v=R^*h/\Lambda$，见[一枚标记的公式](marked.md#结论)。因此
$$
       P(\mathcal A-a I)P
          =(2\pi)^2 Q^{(\sigma)}+O_\delta(g^2 A^{-4}).
$$
由 $\Sigma_N=a(P\mathcal A P)^{-1}_P$ 展开一次得 (4)。此外
$$
      Q^{(\sigma)}(p)\succeq \frac{P(p)}{8(3+\sigma)^4}.
$$
自由闭路每项为正，保留每个方片边界的两种方向，各有四个起点抵消 $1/l$，每步因子 $1/[2(3+\sigma)]$。故 (4) 给 (1)。当 $\sigma\to\infty$，六步以上总和为 $O((3+\sigma)^{-6})$，也给全频的方片首项。

## 裸参数可为负的情形

其余只须沿 $\mu\to0$。在 $|p|\le C\mu$，由[慢增长估计 (1)](slow.md#结论)与[自由极化的二次余项 (4)](polarization.md#自由标量的格步计算)，$\mu(P-\Sigma_N)/g^2$ 和 $\mu Q^{(\sigma)}$ 都与 $\Pi_1(|p|^2/\mu^2)P(p)/(|p|^2/\mu^2)$ 相差 $o(1)$。该系数在当前紧段上有正下界，得 (1)。

考虑 $|p|/\mu\to\infty$。对物质流用[质量序](symbol.md#从轴到所有格点动量)，上界取 $t=0$，由[移动动量的主项 (1)](../lattice/coefficient.md#结论)知为 $K^{(0)}(p)+o(|p|)$，因 $g^2/\mu\to0$。若 $|p|\to0$，则 $K^{(0)}(p)=|p|P(p)/16+o(|p|)$。下界比较质量取 $t'=\eta^2|p|^2/\epsilon^2$，$\eta>0$ 固定。$t'\to\infty$，最终 $t'>t_N$，故 $\Gamma_N$ 不小于该质量的单侧律。对后者应用[慢增长估计](slow.md#结论)，有
$$
       |p|^{-1}\Gamma_{N,t'}(p)=
                 \eta\,\Pi_1(\eta^{-2})P(p)+o(1).
$$
只需在原质量两份单侧律上逐点比较，因为它们有连续代表。$\eta\,\Pi_1(\eta^{-2})\to 1/16$，故原质量同样有 $1/16$。对自由 $K^{(\sigma)}$ 可用相同夹逼，按闭路逐项对 $\sigma$ 单调，低频下界用自由式 (4)。

若 $|p|$ 离开零，用 $\sigma'=\eta>0$ 取 $t'=2\eta/\epsilon^2$ 作下界，据 (4) 对应 $\Gamma_{N,t'}=K^{(\eta)}+o_\eta(1)$。在此频带 $K^{(\eta)}\to K^{(0)}$ 一致。可在[自由积分 (3)](polarization.md#自由标量的格步计算)去掉三个奇点的半径 $r$ 邻域，所去的积分至多 $C r$，因第二项的两奇点有固定间距，第一项分子二次消失。于是原 $\Gamma_N$ 与 $K^{(\sigma)}$ 都趋于同一无质量格核，在横向上由方片下界可改为相对比较。合并各列，先得两个端点的 (1)，再按序给全部周期聚点。

## 零动量读数

在 $p=\tau e_2$ 取自由 $K_{11}^{(\sigma)}$。写 $G=1/A_\sigma$，由[自由积分](polarization.md#自由标量的格步计算)及周期平移，
$$
        K_{11}^{(\sigma)}(\tau e_2)
           =\frac12\int \sin^2 k_1
               |G(k+\tau e_2)-G(k)|^2\,\frac{d^3k}{(2\pi)^3}.
$$
固定 $\sigma>0$，除以 $4\sin^2(\tau/2)$ 后送 $\tau\to0$，恰得 $\Xi(\sigma)$。由 (1) 得 (2) 首式。$\sigma$ 趋于零时用[自由极化 (4)](polarization.md#自由标量的格步计算)，其二次余项允许再送频率到零。另一端直接在积分内取极限。最后用[远距系数 (2)](saturation.md#结论)，(3) 左端为 $U_{N,t_N}^{-1}-1$，即得所述渐近。
