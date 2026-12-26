# 看到整面后的总变差尾与中心反演

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$，假定[标准柱曲率](../../os/vector/twist.md)一致有界。给定完整坐标半空间 $H$，取半径 $s\ge1$ 的格盒 $A$，中心为格点，间距 $R\ge10s$。记 $\mu$ 为盒内全部真角律，$\mu_H$ 为给定 $H$ 中全部真角后的盒内条件律，$\iota$ 为关于盒心的空间反演。则对任意 $p\ge1$，
$$
  \boxed{\quad
   \big\|\|\mu_H-\mu\|_{\rm TV}\big\|_p\le C p \sqrt{s/R},\qquad
   \big\|\|\mu_H-\iota_*\mu_H\|_{\rm TV}\big\|_p
                          \le C p^2 (s/R)^{3/2}.
      \quad}                                                        \tag{1}
$$
上确界均可在读完 $H$ 后选取。因此即使有 $e^m$ 个待选盒，在各自远端都已读取的样本上，同时的总变差估计也只须在右端将 $p$ 换成 $p+m$ 并增大常数。结论针对各对的原条件律，没有把 $e^m$ 个远端合成一个较大的条件集。

沿用[稀疏盒条件律](../locality/broad.md)的中间层密度。这次用两种范数。可积范数逐样本有界，平方可积范数只需在平均下有界。通过[环带抽取](weight.md)同时使用两者，无需对条件密度作水平截断。

## 局部量的平移和

令 $V$ 为实可分 Banach 空间，$\mathcal H$ 为连续嵌入 $V$ 的实可分 Hilbert 空间，$\|v\|_V\le\|v\|_{\mathcal H}$。设 $F$ 是支在 $Q_b$ 中的 $\mathcal H$ 值读数，$E F=0$，$E\|F\|_{\mathcal H}^2\le1$，$\|F\|_V\le1$。后一界也在相应有限自由盒上成立，因为有限支撑的真角边缘互相绝对连续。置 $L=8(1+b)$，$\tau_i$ 为原格中平移 $L i$，$i\in\mathbb Z^3$。

若 $F$ 中心反演奇，则对有限实权 $a$ 及 $p\ge1$，
$$
       \left\|\left\|\sum_i a_i\tau_i F\right\|_V\right\|_p
                                      \le C\sqrt p\|a\|_2 .          \tag{2}
$$
事实上[平方和系数定理](weight.md)及证明逐字适用于 $V$ 值量，只须把绝对值换为范数。其紧性前提指归一和的**范数**分布一致紧，无须在无限维空间中有紧集。证明中分组只用范数的三角不等式，反射 Cauchy 只用于事件，单点只需范数的指数平方矩。这里的紧性在 $\mathcal H$ 的二阶矩中得到，对任一正交基的各分量用[一次奇性的谱界 (3)](../../ward/parity.md#一次奇性与有界谱)再求和即可。

对一般 $F$ 有
$$
  \left\|\left\|\sum_i a_i\tau_i F\right\|_V\right\|_p
     \le C\sqrt p\left(\int_{\mathbb T^3}
       \frac{|\widehat a(t)|^2}{\sum_j|1-e^{\mathrm i t_j}|^2}\,dt\right)^{1/2}.
                                                                    \tag{3}
$$
取归一 Haar 积分。先分出中心奇部，用 (2) 即可。中心偶部与它的一次粗格平移之差关于两中心的中点为奇，支撑半径至多 $L/2+b$。其平移和仍有 (2) 的界。确实按每轴的下标模 $8$ 分色后，步长 $8L$ 可取支撑半径 $L-1$ 使用同一论证。

用粗格差分 $\partial_j$，令 $\Lambda=\sum_j\partial_j^*\partial_j$。取 $u_j=\partial_j(\Lambda+\delta)^{-1}a$，$\delta>0$，$\sum_j\|u_j\|_2^2$ 至多为 (3) 的积分。对每个 $\partial_j F$ 用上述估计后，把差分移回权表，即得以 $\Lambda(\Lambda+\delta)^{-1}a$ 替代 $a$ 的 (3)。这里 $u_j$ 绝对可和，因带质量格 Green 核有可和的随机游走级数。令 $\delta\downarrow0$，左端的随机和在 $\mathcal H$ 二阶均值下收敛到原和，因中心化局部量在粗格平移谱中无零频原子，由[任意块混合](../../continuity/maximal.md)逐分量应用即可。取子列用 Fatou 即得。下文的绝对可和权表可由截断传递，因 (3) 中倒数在三维可积。

## 预留热隙后的切向低通

先证明 (1) 中把总变差替换为 $\|E[F\mid H]\|_V$，第一式适用于一般 $F$，第二式适用于中心反演奇 $F$，并以 $b$ 替代 $s$。以第一坐标为时间，$H$ 是时间非正的半空间，$F$ 平移至其支撑最早在时间 $R$。由[整层分隔](../../ising-ii/plane.md)，写 $P=e^{-E}$ 为整层正转移。取 $M=\lfloor R/2\rfloor$，把 $F$ 给定第 $M$ 层的预测移回零层，记为 $v$。则
$$
 E[F\mid H]=P^M v,\qquad
       \|v\|_{L^2(\mathcal H)}\le C (L/R)^\alpha,
    \qquad
     \alpha=\begin{cases}
      1/2 &\text{一般},\\
      3/2 &\text{中心反演奇}.
     \end{cases}
$$
这是[有隙半空间估计 (2)](../../ward/parity.md#三类块)的逐分量和。若 $R/L$ 小于固定常数，直接用 $V$ 范数上界，下设 $R/L$ 充分大。允许在粗格上切向平移任意步及时间平移 $j$ 步，$|j|L\le R/8$，此时预测向量换成相应切向平移后的 $P^{M+jL}v$。

给定整数 $1\le k\le c R/L$，取 $\delta=kL/R$，对粗格切向平移取 Fourier 乘子 $\chi(t/\delta)$，其中 $\chi$ 光滑实偶，取值在 $[0,1]$，在单位方框内为一，在二倍方框外为零。粗格频率是原格频率乘 $L$ 后模 $2\pi$。由[原格谱锥](../../ward/flux/cone.md)，乘子非一处 $E\ge c_0\delta/L$。故若先将 $F$ 以该核作切向卷积再预测，其与原预测的 $L^2(\mathcal H)$ 距离至多 $C(L/R)^\alpha e^{-c_1 k}$。$P$ 的零谱部分在正时间均取零。

对一般 $F$ 到此即可。令 $Y_k$ 是卷积后的预测。(3) 中的积分至多 $C\delta$，因为对未截断的时间频率积分后切向奇性至多为 $C/|t_{\rm tan}|$。用条件 Jensen，
$$
                  \|\|Y_k\|_V\|_p\le C\sqrt{p\delta}.              \tag{4}
$$

## 奇部另沿时间平均

在奇部还要取得第三维平移和的增益。构造一组实系数 $w_j$，支在 $|j|\le R/(8L)$，使
$$
 \sum_j w_j Q(j)=Q(0)\quad(\deg Q\le2k),\qquad
                \|w\|_2\le C\sqrt\delta,\qquad
                \|w\|_1\le C\log(2k).                              \tag{5}
$$
取 $d=\lfloor R/(8L(k+1))\rfloor$，$c$ 选小使 $d\gtrsim R/(kL)$。对每个 $0\le a<d$ 分别以 $j=dn+a$，$-k\le n\le k$ 的 $2k+1$ 个节点在零处作 Lagrange 插值，最后对 $a$ 平均。这些节点组不交。令 $u=a/d$，第 $n$ 个系数的绝对值为
$$
       \frac{u\prod_{l=1}^k(l^2-u^2)}
                       {|n+u|(k-n)!(k+n)!}\le \frac{C}{1+|n|},
$$
在 $n=0,-1$ 分别先约去 $u,1-u$，零处按连续性。按组求和即得 (5)。

以 (5) 同时作时间平均和上节切向卷积，所得读数给定 $H$ 后仍写作 $Y_k$。有
$$
     \|Y_k-P^M v\|_{L^2(\mathcal H)}
            \le C(L/R)^{3/2}e^{-c_2k},\qquad
     \|\|Y_k\|_V\|_p\le C\sqrt p\,\delta^{3/2}.                    \tag{6}
$$
第一式的时间误差只需估计 $e^{-M E}|1-\sum_j w_j e^{-jL E}|$。在 $RE\ge k$ 时用 $M-|j|L\ge R/4$ 和 (5) 的一阶范数。在 $RE<k$ 时用 $2k$ 次 Taylor 多项式和余项 $e^{k/8}(k/8)^{2k+1}/(2k+1)!$。第二式在预测前用 (2)，三维系数的二阶范数由 (5) 和切向 Parseval 至多为 $C\delta^{3/2}$。

## 传回全部角记录

对一般情形用 (4)，对奇部用 (6)，各取 $p=k$。以 Markov 不等式对 $Y_k$ 用 $k$ 阶矩，对预测误差用二阶矩。于是存在 $C_*,c_*>0$ 使
$$
    \Pr\big(\|E[F\mid H]\|_V>
            C_* k^{\alpha+1/2}(L/R)^\alpha\big)\le C_*e^{-c_* k}.
$$
在 $k>cR/L$ 时阈值可使大于一。对尾积分得到所需各阶矩。

最后取 $\Gamma$ 为围绕 $A$ 的半径 $4s$ 的真格表。由[局部密度 (2)、(3)](../locality/broad.md#中间壳提供平方可积的局部读数)，有自由盒边缘 $q_A$，使
$$
      u(\Gamma)=d\mathcal L(s_A\mid\Gamma)/dq_A,
                     \qquad E\|u\|_{L^2(q_A)}^2\le C .
$$
具体地，只须在半径 $2s$ 删边比较两侧记录。该盒可取中心对称，因此 $q_A$ 不变于 $\iota$。用 $V=L^1(q_A)$，$\mathcal H=L^2(q_A)$，取 $F=u-Eu$ 并除以常数，$V$ 范数逐样本有界。由给定 $\Gamma$ 后的分隔，$E[u\mid H]=d\mu_H/dq_A$。取 $u(\Gamma)-u(\iota\Gamma)$ 则得到中心反演奇读数，其条件均值是两份盒律差的密度。将 $b=4s$ 及实际剩余热隙代入，即得 (1)。当两尺度之比有界时仍用总变差至多一。
