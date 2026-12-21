# 预先指定的稀小终点集收不到后续驻留

**研究稿，待复核。** 取[停止后的驻留](../speed/residence.md)的三维临界自由 XY、相隔正距离的三个窗口 $A,B,D$、起点概率 $\alpha$、终点先验 $f$、普通桥概率及全部单尺度假设。$\alpha,f$ 的格点权为 $O(R^{-3})$。先取有限盒穷竭，再取 $R\to\infty$。用
$$
  a=X_R/R^3,\qquad b_*=\sqrt{K(Re_1)},\qquad m=R^3 b_*
$$
表示磁核、双荷及时间尺度。$b$ 单独表示真实终点。给任意到达步停止时刻 $\tau$，令 $C_\tau\subset B$ 是当时可判定的任意集合。未停时下列左侧读零。设 $U_\tau=\{y\in D:\operatorname{dist}(y,\gamma_{\le\tau})\ge\delta R\}$，$\delta>0$ 固定充分小。记 $T[U_\tau]$ 为从停止起在这个**当时尚未接近**的集合内的总时间，包括后来的一切返回。

## 结论

若逐样本有 $f(C_\tau)\le\eta$，则
$$
 \boxed{\qquad
     \mathbb E\left[\mathbf1_{\{b\in C_\tau\}}
                  \frac{T[U_\tau]}m\right]\le C\eta+o_\delta(1).
 \qquad}                                                           \tag{1}
$$
常数与 $\delta$ 无关，误差在固定 $\delta$ 以后统一于停止规则和集合。与[驻留 (2)](../speed/residence.md)合用，例如 $\mathcal B_\tau$ 取该文的坏终点集，则即使它含有全部终点后验质量的绝大部分，
$$
         \mathbb E\left[\mathbf1_{\{b\in\mathcal B_\tau\}}
                        T[U_\tau]/m\right]=o(1).
$$
事实上 $f(\mathcal B_\tau)\to0$ 依概率一致成立，取固定 $\eta$ 后用四阶矩舍去例外，再令 $\eta\downarrow0$。

以下还证明一种可在行进中反复选择终点的形式。给定任意一列到达步，令 $\pi_n^*(b)$ 为先验改成 $f_*=(f+\mathbf1_D/|D|)/2$ 时终点的后验概率，仍在同一条步列及其已知时间上计算。$M\ge1$，令
$$
     \sigma_b=\inf\{n:\pi_n^*(b)>M f_*(b)\}
$$
只取尚活着且未读本次停留的时刻，未触发读作无穷。这里可以把 $b$ 当作一个预选的标签定义停止规则，最后才在结果中代入真实终点。则
$$
 \boxed{\qquad
    \mathbb E\left[\mathbf1_{\{\sigma_b<\infty\}}
                    T[U_{\sigma_b}]/m\right]\le C M^{-3/4}+o(1) .
 \qquad}                                                           \tag{2}
$$
左侧仍用原来的 $f$ 作终点先验。(2) 可以沿任意 $M_R\to\infty$ 使用。两项结论不需要多质量链公式。

## 固定前缀

当前点为 $u$，剩余半径为 $p$。记 $\widetilde G,\widetilde H$ 为[前缀损失](../speed/prefix.md)中包括外端半径的核。先用 $f_*$ 作为终点先验，写 $L_*=\widetilde G_{u f_*}$，下面所有带星号的概率和期望都用此先验。由[驻留 (3)](../speed/residence.md#确定半径的比较)，对每个到了停止步的前缀有
$$
  \mathbb E_*[\mathbf1_{\{b\in C_\tau\}}T[U_\tau]\mid\mathcal F_\tau]
      =\frac1{2L_*}\sum_{y\in U_\tau,\ d\in C_\tau}f_*(d)\widetilde H_{u d}(y).
                                                                    \tag{3}
$$
从星号概率换回原概率并附加 $b\in B$，只需乘一个有界正常数，因两种总质量均与 $a$ 可比。

定义好位置为 $\widetilde G_{fy}\ge c a$，$c>0$ 固定充分小。在好位置，由同号三角式对终点 $d$ 及另一枚独立 $f$ 腿，
$$
 \widetilde H_{ud}(y)\widetilde G_{fy}
  \le \widetilde H_{uf}(y)\widetilde G_{dy}
                       +\widetilde H_{df}(y)\widetilde G_{uy}.
$$
任意 $d\in B$ 到 $y$ 距离都在固定倍率环带，故 $\widetilde G_{dy}\le C a$、$\widetilde H_{df}(y)\le C a b_*$。后式可用[逐腿反射](../../large-charge/pointmirror.md)及固定倍率比较。于是
$$
  \sum_{\substack{y\in D\\\text{好位置}}}
                     \frac{\widetilde H_{ud}(y)}{2m L_*}
     \le C\,Z_\tau + C,\qquad
  Z_\tau=\mathbb E_*[T_D^{>\tau}/m\mid\mathcal F_\tau].              \tag{4}
$$
第二项用 $\sum_D\widetilde G_{uy}\le2|D| L_*$。引入额外终点先验正是为了在任意前缀逐样本保留这个界。

## 未走到的小盒

由[未走到的终点小盒 (6)–(8)](../speed/residence.md#未走到的终点小盒)，在原来的 $f$ 先验下，除去概率 $o_\delta(1)$ 的事件，所有前缀和所有 $y\in U_\tau$ 同时为好位置。在所引页交换 $B,D$，将 (8) 中的目标平均换成 $f$ 即可。为说明一般 $f$ 的用法，取该页 $b=y$，$V=y+Q_r$，$r=c'\delta R$，原图中任何 $z\in V$ 都有 $G_{zf}\ge c'' a$。将 $\sum_{z\in V}\widetilde G_{yz}G_{zf}$ 中的第二个因子换成余图时，删去距 $y$ 不足 $\xi R$ 的点，损失至多 $C a X_{\lceil\xi R\rceil}$。其余点第一因子至多 $C_\xi a$。用 $f$ 的点权上界与[前缀总损失](../speed/prefix.md)，换回误差为 $o_{\delta}(X_r a)$，先选小的 $\xi$ 再取极限。所引页 (7) 按 $f$ 平均并用 Jensen，得到所需下界，常数不依赖 $\delta$。

计算左端时先逐样本只留下好位置，舍去部分在原概率下用 $T_D/m$ 的四阶界及上述一次性例外概率控制。此后换到星号概率。因此不需要对星号实验中可能靠近 $D$ 的两端单独调用未走到小盒的结论。$Z_\tau$ 在星号概率下有一致四阶界，由条件 Jensen 及[实际时间矩估计](../branch/chain.md#实际时间的幂)中同一分格论证得到。这里 $D$ 端可能和标记重合。也可直接对每对端点用[有限桥 (3)](../../large-charge/finitebridge.md)，以 $A$ 到 $B,D$ 的间隙控制端距。

现在对 (4) 乘 $f_*(d)$ 并在 $C_\tau$ 求和，由 (3) 即得 (1)。对 (2) 固定 $d$，用停止时刻 $\sigma_d$。星号实验下 $\pi^*_n(d)$ 为有界鞅，链结束后可直接给出终点，初始期望不超过 $C f_*(d)$，由起点与 $B$ 分离及总质量的下界可知。因此 $\Pr_*(\sigma_d<\infty)\le C/M$。在 (4) 对 $\sigma_d$ 取期望，先乘已触发的指标，用 Hölder 后上界 $C M^{-3/4}$。最后乘 $f_*(d)$ 求和。原概率下只舍去一次控制全部停止步的例外事件。此即 (2)。

## 全部位置的较弱版本

设 $q=b_*/a$。若不限制停止以前是否已接近所测位置，两式仍成立，但把右侧的主项分别换成 $C\eta/q$、$C/(M q)$，且无需小阶误差。事实上由同汇点次乘性，
$$
               \widetilde H_{ud}(y)
                       \le \widetilde G_{uy}\widetilde G_{dy}
                       \le C a\widetilde G_{uy}
                    \qquad(y\in D,\ d\in B).
$$
所以对所有位置求和可将 (4) 右侧换成 $C/q$，不再涉及 $Z_\tau$。在 $q\to0$ 时这项损失会影响固定阈值。尤其在穿越分隔带以后，(1)–(2) 没有控制回到已经靠近过的区域的时间。
