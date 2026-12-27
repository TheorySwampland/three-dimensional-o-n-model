# 一条普通桥迹上的初图二荷

研究推导，待复核。三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，在[周期磁化率首次发散点](../../input/README.md#哪些温度必须分清)先取充分大偶周期。沿用[真迹的五次和](../../../ising-to-o-n/work/non-gaussianity/fock/five.md)的联合测度。令
$$
 z_i=s_i^1+\mathrm i s_i^2,\quad
 b_d^2=\langle z_0^2\bar z_{d e_1}^2\rangle,\quad
 p=\limsup_{d\to\infty}\log_d(d^3 b_d),\quad \lambda=3-p .
$$
$b_d$ 在该温度的周期热力学极限取值。以下假定 $p<6/5$，包括 $p=9/8$。不另要求普通磁上指数或 Wick 极限。

## 结论

在有限图上先抽第一平面平方振幅 $a_i=|z_i|^2$，按这张表的条件角图读一条点端预定的**未归一**普通角桥 $P$。令 $V$ 为它的去重迹。固定整数 $b\ge1$，用 $a^{ij}$ 表示将 $i,j$ 周围距离不超过 $b$ 的振幅全升到一。置
$$
                 B(i,j)=\langle z_i^2\bar z_j^2\rangle_{a^{ij}} .
$$
固定 $L\ge1$ 和 $M,\epsilon,\eta>0$，桥端在 $Q_{R^L}$。写 $V_0=V\cap Q_{R^L}$。除去热力学上极限为 $O(R^{-M})$ 的联合质量，对每个 $D\ge1$ 及边长 $O(D)$ 的格盒 $F$ 同时有
$$
 \boxed{\begin{aligned}
    &\sum_{\substack{i,j\in V_0\cap F\\D\le|i-j|_\infty<2D}}
                 B(i,j)^{\,s_*}\le R^\epsilon,
                         \qquad s_*=\frac{3p}{3-p}<2,\\
    &\sum_{\substack{i,j\in V_0\cap F\\D\le|i-j|_\infty<2D}}
                 B(i,j)^2\le R^{-\xi}\qquad(D\ge R^\eta),
 \end{aligned}}                                                     \tag{1}
$$
其中 $\xi>0$ 允许依赖 $\eta,L,M,p$。不要求桥留盒，可预增 $M$ 支付多项式总权的端窗混合。这里用的是走桥**以前**的角二荷，位置需要在同一条桥迹上。因而与[整个格盒的二荷平方和](../../../ising-to-o-n/work/non-gaussianity/newton/cycle.md)所需条件不同。

## 二荷偶极的三次合并

用 $C(H)$ 表任意确定振幅表上整数角荷的期望，每一枚标签含对应半径。对两份中性表 $H,E$ 有
$$
       C(H) C(E)^3
          \le C(H+E)^{3/4} C(H-3E)^{1/4}.                           \tag{2}
$$
先取不含标签半径的单位角矩 $c$。由[双角和差](../../../ising-to-o-n/work/non-gaussianity/slow/angle.md#有限图)，
$\log c(H+jE)-j^2\log c(E)$ 在整数 $j$ 上凸。用 $-3,1$ 间的弦在零点的值即得。可先使所有振幅严格正，再用连续性。乘回半径时右侧各保留整份 $H$，每枚 $E$ 腿右侧使用的总次数为 $3/2$，至多为左侧的三。

取两座异侧距离与 $D$ 同阶的子胞，边长 $h,l\le C D$。取充分大的固定二幂 $m$，两侧分别列出 $m$ 个位置，配成 $(i_j,k_j)$。胞长大于固定常数 $C_{m,\alpha,b}$ 的一侧要离其余同侧位置及两个固定桥端至少 $\alpha$ 倍该侧胞长，称为计费侧。小胞长的一侧允许重复，不计费。可只处理 $D$ 充分大。

先证原表的
$K(i,j)=\langle z_i^2\bar z_j^2\rangle_a$。取 $H_0$ 充分大使 $H_0s_*>6L+10$，仅留 $K(i_j,k_j)\ge R^{-H_0}$。给定 $\rho>0$ 和充分大的二幂 $m$，在一串足够长的分离样本中，总能抽出 $m$ 对及符号 $\sigma_j$，使
$$
         \prod_j K(i_j,k_j)\le R^{C_0} C_a(E),
                    \qquad E=2\sum_j\sigma_j(i_j-k_j),              \tag{3}
$$
且按桥首访次序排列所有计费位置，$E$ 的符号相邻相同处至多 $3\rho m+2$ 个。$C_0$ 依赖 $\rho,H_0$，不依赖 $m,\alpha$。确实在[首访次序选字](../../../ising-to-o-n/work/non-gaussianity/newton/walsh.md#如何抽到合格的字)中只用一张表，输入用 $2(i_j-k_j)$ 作一枚，单表的[交织不等式](../../../ising-to-o-n/work/non-gaussianity/splice/word.md#有限图上的选字)不变。

## 分离矩

固定位置、首访次序及号。给定 $a$，记按此次序访问计费位置的桥质量为 $W$。如[五次和的切法](../../../ising-to-o-n/work/non-gaussianity/fock/five.md#把五份初图二点合入一次访问)，在每处删首次入步。出腿在该处取 $E$ 的号，第一处入腿也用该号，每段两端异号。至多 $3\rho m+2$ 个例外以外，每个计费处有两条与 $E$ 同号的腿，其中入腿在一格邻点。于是 $W\le C_m\sum_H C_a(H)$，$H$ 遍历所得的有限组角表。这里先保留各段的共同扣量，给出号后才放开指定搭档。

令 $s=s_*$，$\gamma=s/3<1$。对每个 $H$，按 (2) 有
$$
      C_a(H) C_a(E)^s
        \le C_a(H)^{1-\gamma}
              C_a(H+E)^{3\gamma/4} C_a(H-3E)^{\gamma/4}.
$$
在正常计费点，右侧三份角表的净荷绝对值分别为 $2,4,4$。用 Hölder 分别对原振幅积分，各自接回一张物理图。按指定配对[移回邻点腿](../../../ising-to-o-n/work/non-gaussianity/returnpath/offset.md#按指定配对移动一步)，处内自配可最后读，仍有至少相应净荷数的外接腿。由[二荷的分离费用 (2)](../../../ising-to-o-n/work/non-gaussianity/returnpath/slow.md#结论)，每处 $j\ge2$ 条外腿可取该侧分离半径的 $-j\lambda/2$ 次幂，允许损失任给小幂。合计衰减幂为
$$
                 \lambda(1+\gamma)=3 .
$$
故遍历位置、次序、删步邻点、号，在 (3) 和冲突数要求成立且各位置在迹上时，
$$
     \sum_{\rm 位置}\int\prod_{j=1}^m K(i_j,k_j)^s
                    \lesssim_* R^{C_1+C_2 L\rho m}.                \tag{4}
$$
积分含桥。两侧位置数至多为 $C_m(hl)^{3m}$，已与相应衰减抵消。小侧只付固定常数。$C_1$ 含 $sC_0$ 及常数个例外，不随 $m,\alpha$ 增长；$C_2$ 可取绝对常数。星号表示在固定全部参数后可乘任给小正幂。

## 同时控制所有小胞

只需二进距离及固定倍数格网，每一档的盒对可用固定多个相隔可比 $D$ 的初始胞对覆盖。若 (1) 首行对 $K$ 超界，至少有一对初始胞在截断后仍有 $cR^\epsilon$ 的和。令 $\tau=\epsilon/(10L)$，在这两胞的全部二进子胞对中最大化
$$
              (hl)^{-\tau}\sum_{i,k}K(i,k)^s ,
$$
只取迹上的位置及截断后的项。极大处实际总和至少为 $R^{\epsilon/2}$。以该处各项归一为抽样质量，独立抽取所需长列。任一侧相对宽度 $\delta$ 的小胞边缘概率至多 $C\delta^\tau$，由极大性及格网覆盖。当 $m$ 和长列长度确定后再取 $\alpha$ 充分小、$C_{m,\alpha,b}$ 充分大，所有计费位置均满足分离要求的概率至少一半，包括避开两桥端。于是直接独立抽 $m$ 对能满足 (3) 和冲突数要求且分离的概率有只依赖固定参数的正底，对长列中选取的下标组求并即可。故其未归一权重和至少为 $c_m R^{m\epsilon/2}$。与 (4) 对比，先取 $C_2 L\rho<\epsilon/8$ 再取 $m$ 充分大，支付所有格胞、子胞对和预给的例外幂。这证明原表第一行。

## 升高固定邻域

固定任一盒及距离档，记两种核的第一行和为 $Z_B,Z_K$。对任意固定正整数 $k$，
$$
                       \int Z_B^k\le C_{k,b}\int Z_K^k .            \tag{5}
$$
这里条件于**桥步列**，已对实际停留时间积分。给定该步列，令 $v_i$ 为访问次数。依[访问时的 Beta 积分](strand.md#任意两端)，原振幅密度乘桥质量后，除去与振幅无关的常数，为
$$
       \prod_i \left[(1-a_i)^{(N-2)/2-1} a_i^{v_i}\,da_i\right]
               Z_{N-2}(1-a)\int Z_2(az)\,d\gamma_v(z),
$$
其中 $\gamma_v$ 在 $v_i>0$ 处为独立的 $\operatorname{Beta}(1,v_i)$，其余 $z_i=1$。因此给定任意固定多个点以外的振幅，这些点都满足 $a_i\ge1/2$ 的条件概率一致有正底。两份配分只改有界多颗星，$a_i^{v_i}$ 对此限制有利。

在 (5) 展开的每项中，将这 $k$ 对的全部邻域同时升到一。由角图 Ginibre，各 $B$ 均可用此表相应核上控。将这些点同时限制在 $[1/2,1]$ 后，升高核与原核相差有界倍，由[固定标签的星上重数](../../../ising-to-o-n/work/switch/visit/mark.md#余荷固定时的边占用矩)或[有限点升半径](../contraction/annulus.md#一根长度很短的边如何支付远处的多次标记)。迹上指标不变。逐项得到 (5)。已证的原表首行对任意例外幂有效，又 $Z_K\lesssim R^{6L}$、桥总质量有界，故 $\int Z_K^k\lesssim R^{k\epsilon/2}$。取 $k$ 充分大，用 (5) 及 Markov 对所有盒同时得第一行。

最后，在相距至少 $R^\eta$ 的点上，一致有 $B(i,j)\le R^{-\sigma}$，$\sigma>0$ 可随 $L,M,\eta$ 变小，例外质量仍为 $O(R^{-M})$。事实上对每对取整数 $n\ge1$，[双角幂次](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)及同一局部比较给
$$
     \int B(i,j)^{n^2}
           \lesssim_n \langle z_i^{2n}\bar z_j^{2n}\rangle
           \lesssim_* |i-j|_\infty^{-n\lambda}.
$$
第一步先按常数上控给定 $a$ 的桥总质量，末步仍用二荷分离费用。先取 $n\lambda\eta>M+6L+3$ 再取 $\sigma n^2<1$ 即可求并。用第一行取 $\epsilon'<(2-s_*)\sigma/2$ 得第二行。
