# 用单链访问负矩与首停估计控制条件交点均值

**研究稿，待复核。** 三维最近邻零场铁磁 XY，取 $\beta=\beta_\chi$ 的全空间自由态。固定位置和端点取自由盒穷竭极限，再送远端至无穷，最后让观测半径增大。用[普通单端与桥的比较](bridgegain.md)的记号。普通链 $\gamma$ 从原点出发，按单份有向物理流连同外腿逐点独立均匀配对，不加辅助真空。其[任意方向的单端律](densityfree.md)下，取独立副本 $\gamma'$，记
$$
 \begin{gathered}
 |x|=|x|_\infty,\quad Q_R=\{x:|x|\le R\},\quad
 P(x)=\Pr(x\in\gamma),\quad N_R=|\gamma\cap Q_R|,\\
 D_R=\sum_{x\in\gamma\cap Q_R}P(x)
      =\mathbb E[\,|\gamma\cap\gamma'\cap Q_R|\mid\gamma\,],\qquad
 \mathcal P_R=\mathbb E D_R .
 \end{gathered}
$$
均按不同点计数。置 $z_x=e^{\mathrm i\theta_x}$，$G(x)=\langle z_0\bar z_x\rangle$，$K(x)=\langle z_0^2\bar z_x^2\rangle$，$g(r)=G(re_1)$，$k(r)=K(re_1)$，$X_R,\mathcal B_R,\mathcal K_R$ 分别为 $G,G^2,K$ 在 $Q_R$ 的和。不作四点 Wick 假设。

## 两个低尾界

记 $R\ge2$，$n=\lfloor\log_2 R\rfloor$，$B=\mathcal B_R$，$t\ge1$，$p=\Pr(D_R\le t)$。有
$$
                  \boxed{\quad p^4\le o(1)\,t B^3/n^4 .\quad}        \tag{1}
$$
小阶仅随 $R\to\infty$，对 $t$ 一致。特别是若沿无穷列 $B=O(n^{4/3})$，则 $D_R$ 随半径几乎处处趋于无穷。

第二个界采用[保留生存的三标记估计](kernelgain.md)的量。设 $\eta=1/1024$、$\delta=1/32768$，
$$
 \begin{aligned}
 a_i&=2^{3i/2}g(2^i), & A_i&=2^{-3i/2}X_{2^i},\\
 L_i&=\max_{0\le j\le i}2^{-\eta(i-j)}A_j,\qquad&
 V_i&=\max_{0\le j\le i}2^{-\eta(i-j)}2^{3j/2}\sqrt{k(2^j)},\\
 Q_i^*&=V_i/L_i,\qquad &m&=\lfloor\delta n/2\rfloor,\qquad q=Q_m^* .
 \end{aligned}
$$
则有常数 $C$ 仅依赖固定模型和上述数值，使
$$
                   \boxed{\quad p^7\le C\,t B^7 q^6/n^8 .\quad}       \tag{2}
$$
例如若 $Bq\le C_0 n$，则 $p\lesssim_{C_0}(tB/n^2)^{1/7}$。此条件包括 $\mathcal B_R\mathcal K_R\le C_1 n^2$ 的情形。确实由[平滑荷比 (1)](chargeratio.md)及几何求和，
$q^2\lesssim\mathcal K_{2^m}/\mathcal B_{2^m}$，再由[乘积下界 (1)](kernelgain.md)知 $q\lesssim \mathcal K_{2^m}/m\lesssim \mathcal K_R/n$，有界 $n$ 单独调整常数。此时 $\mathcal P_R\lesssim\mathcal K_R\lesssim n^2/B$ 由[混合泡图](mixedbubble.md)给出，故 (2) 在条件均值的期望量级给出一致的幂次低尾。

## 在低访问事件上求和

可设 $p>0$。记 $E=\{D_R\le t\}$，$f(x)={\bf1}_{Q_R}(x)\Pr(E,x\in\gamma)$，
$b_i=2^{-3i/2}\mathbb E[{\bf1}_E N_{2^i}]$，$0\le i\le n$。则
$$
           \sum_{i=0}^n b_i^2\le C\sum_x f(x)^2
                      \le C\sum_x f(x)P(x)\le Cpt .                  \tag{3}
$$
第一步按壳 $2^{j-1}<|x|\le2^j$ 分开，首壳取 $Q_1$。每壳用 Cauchy–Schwarz，$b_i$ 至多是各壳 $f$ 的二范数与 $C2^{-3(i-j)/2}{\bf1}_{j\le i}$ 的卷积。第二步用 $f\le P$，第三步用 $D_R$ 的定义。

由[访问负矩 (1)](inversevisit.md)取指数 $2/3$，在 $E$ 下用 Jensen 后再求和，有
$$
 p^{5/3}\sum_{i=0}^n b_i^{-2/3}
 \le \sum_{i=0}^n\mathbb E\left(\frac{2^{3i/2}}{N_{2^i}}\right)^{2/3}
 =o(B).
$$
另一方面由 (3) 及 Hölder，左侧至少为 $c\,p^{5/3} n^{4/3}/(pt)^{1/3}$。立方得到 (1)。

## 首停时同时保留两种上界

先记录[三标记估计 (2)–(3)](kernelgain.md)与平滑荷比的后果，
$$
              n\lesssim Bq,\qquad q\gtrsim 2^{-\delta n}.             \tag{4}
$$
第一式由 $1\lesssim A_i L_i Q^*_{\lfloor\delta i\rfloor}\lesssim A_i L_i q$ 在 $n/2\le i\le n$ 上求和，用 $\sum_{i\le n}(a_i^2+A_i^2+L_i^2)\lesssim B$。第二式用 $V_m\ge 2^{-\eta m}\sqrt{k(1)}$ 和临界红外给出的 $L_m\lesssim 2^{m/2}$。若 $B\ge 2^{n/1024}$，由第二式 (2) 右边已足够大。以下只需处理 $B< 2^{n/1024}$ 和充分大的 $n$。此时 $L_i\lesssim \sqrt B<2^{i/512}$ 对 $n/2\le i\le n$ 成立，故[三标记估计 (7)](kernelgain.md)所需的分支条件满足。

对 $n/2\le i\le n$ 有
$$
 p\le C A_i b_i+
 C\sum_{h=10}^i a_{i-h}\,
       \min\{2^{h/2}b_i,\ 2^{-h/6} A_i q\}.                          \tag{5}
$$
说明这一步如何同时使用[访问负矩 (2)–(3)](inversevisit.md)与[三标记估计 (10)](kernelgain.md)。置 $S=2^i$，在 $[S/8,S/4]$ 的整数中均匀取 $s$，对 $Q_s$ 的每个面各抽三份独立折叠参数，与普通链独立。沿链逐次试验生存，到面上必已有一次失败。固定 $R,i,s$，可沿[三标记估计](kernelgain.md)使用的纪录远端先取各盒热力学极限再送远端至无穷。事件 $E$ 只读 $Q_R$ 内的访问点集，按[访问负矩的有限球截断](inversevisit.md)收敛。故只要在有限盒中作分类并取各项的上极限，不需要无限体积的折叠参数。

固定首停的面和份。对深度 $d\le j<2d$，$d=2^{i-h}$，$10\le h\le i$，将 $j=0$ 并入 $d=1$。余下深度至少 $S/1024$。有以下两种界。

* 保留 $E$，给定整条链，每个可能停止点必须属于该份触面集。深部每点的触面概率至多 $C X_S/S^3$，给出 (5) 首项。对深度组 $d$，一个点只有在至多 $Cd$ 个镜距下属于该组，相应触面概率至多 $C g(d)$。对 $s$ 平均后，费用至多 $C(d/S)g(d)S^{3/2}b_i=C2^{h/2}a_{i-h}b_i$。点有重访时，触面集只检查一次。
* 丢掉 $E$，但保留首次到达停止点前同面另两份的生存。若 $d\ge S^{1/2}$，由[三标记估计 (10) 及六面求和](kernelgain.md)给出
$$
      Cg(d)S^2d(d/S)^{2/3}(X_S/S^3)Q_{\lfloor\delta i\rfloor}^*
            \le C A_i q\,2^{-h/6} a_{i-h}.
$$
  若 $d<S^{1/2}$，同文用入边前一次镜像差的费用为 $C A_i 2^{-h/2}a_{i-h}$，由于 $h>i/2\ge n/4$ 及 (4)，仍满足上一上界。

具体地，所引 (10) 的面从 $S/4$ 改在 $s$ 时，深度组体积仍为 $O(S^2d)$。加厚后点距原点仍在 $[S/16,S]$，辅助腿及两截断盒的半径不变。该文 (11) 的入边镜像差可用 $C(d/S)g(\lfloor S/64\rfloor)\lesssim(d/S)X_S/S^3$，因为镜像间距至多 $C d$，轴向距离至少 $S/16$，用[联合谱锥](../ward/flux/cone.md)逐步差分即可。其余的坏事件、留盒、三标记估计仅用上述距离的固定倍率比较和 $d\ge S^{1/2}$，常数对 $s$ 一致。故第二种估计亦可先对 $s$ 平均，再与第一种逐组取小。面和份数均固定，得到 (5)。

## 先在尺度上求和

记 $U=\sqrt{Bpt}$、$Y=Bq$。对 (5) 先在 $n/2\le i\le n$ 上求和。同一 $h$ 的两个上界分别求和再取小，由 (3) 和 Cauchy–Schwarz 得
$$
        np\le C U+C\sum_{h\ge0}\min\{2^{h/2}U,\ 2^{-h/6}Y\}
             \le C(U+U^{1/4}Y^{3/4}).                               \tag{6}
$$
最后在 $2^{2h/3}=Y/U$ 处分开几何和，若 $Y<U$ 则只用第二项。这样保留浅层幂次 $1/6$，不引入平滑时的指数损失。

若第一项承担至少一半，则 $p\lesssim Bt/n^2$，由 $p\le1$ 及 (4) 已得 (2)。否则 $n^8p^8\lesssim Bpt(Bq)^6$，约去一份 $p$ 即得 (2)。

这里临界性进入访问负矩、红外上界及三标记估计所需的临界反射下界、浅层镜像差和近腿控制。式 (1) 与 (2) 针对给定第一条普通链的交点条件均值，未控制第二条普通链实际相遇次数的低尾，也未得全尺度 $\mathcal B_R\lesssim X_R^2/R^3$。
