# 一份无标定正场的相邻比值

**原格等价判据，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。在[相邻比值判据](minimal.md)中连布置正场也去掉零场二点。下面的原格场 $H$ 完全由二进有理数和整数运算给出，$0\le H_x\le C(1+|x|)^{-2}$。所有观测只需同一份实际场下沿一条轴的均值。只看
$$
        b_n=\frac{\langle X_{2^{n+1}e_1}\rangle_H}
                       {\langle X_{2^n e_1}\rangle_H},\qquad X_x=s_x^1 .
$$
场支撑无穷时按有限支撑递增取极限。未证明实际序列的下述重现性质。

## 检验

[W](../normalization.md) 等价于
$$
 \boxed{\quad
    \forall m\ge1,\ \epsilon>0,\ \exists J,\ n_0,\quad
    \forall p,q\ge n_0,\quad
    \min_{0\le i,j<J}
           \max_{0\le r<m}|b_{p+i+r}-b_{q+j+r}|<\epsilon .
 \quad}                                                             \tag{1}
$$
只要求两段足够长的晚期读数中各有一小段相近，不要求事先对齐。也等价于双向平移聚点集 $\mathcal K_b$ 只有一个非空极小闭平移不变子集。若 W 失败，$\mathcal K_b$ 至少有连续统多个两两不交的极小集，每一个都与二进整数群上的加一作用拓扑共轭。若 W 成立，整个 $\mathcal K_b$ 与这一作用共轭。

## 整数布置

盒 $Q_l$ 用最大模。枚举所有有限表 $Y=(y_1,\ldots,y_k)$，其中 $k$ 正奇，$y_i$ 互异，在 $U=(1,2)^3$ 内且坐标是二进有理数。可按 $k$ 和公分母的最小二进指数之和排列，同和再按 $k$ 及坐标字典序。记为 $T_i$，$i\ge1$。对非零整数 $n$ 记 $\nu_2(n)$ 为二进赋值。

对 $j\ge12$，将 $T_{1+\nu_2(j)}$ 作为 $Y_j$，但若其长度超过 $j/4$ 或最小点距小于 $1/j$，就改用单点表 $((3/2,3/2,3/2))$。所得长度记为 $k_j$。每一固定表仍出现无穷多次。

每层 $n\ge12$ 置 $N=2^n$、$z_n=Ne_1$，在以下所有盒中给**同一强度** $2^{-2n}$ 的第一色场，其余位置不给场。

* 每层必放 $-z_n+Q_{N/32}$。
* 取 $j=\nu_2(n)$。若 $j<12$，不再放盒。否则取
  $$
       a=\frac{n/2^j-1}{2}\bmod 2^{k_j},\qquad
       J=\{i\in[1,k_j]:a\text{ 的第 }i\text{ 个二进位为一}\},
  $$
  从最低位起数。对 $Y_j=(y_1,\ldots,y_{k_j})$，增加各盒
  $$
       z_n+\operatorname{round}(R y_i)+Q_l,\qquad
       R=N2^{-j},\quad l=N2^{-3j},\quad i\in J .                    \tag{2}
  $$
  最近格点平手按字典序。

因使用 (2) 时 $n\ge2^j$，半宽为正整数。各盒互离，$z_n$ 不在施场支撑中。不同层的盒之间有固定比例的间距。第 $n$ 层支撑在 $N/2<|x|_\infty<2N$，所述 $H$ 的上界及 $H\in\ell^2$ 即得。输入没有依赖不动场或磁单位的数值。

## 在一个不动场上读出全部相位

证明中用 $A_s=(E_0 X_0 X_{s e_1})^{1/2}$。按[全尺度两点幂 (1)](../aperture/kernel.md)有 $1/2<\alpha\le\beta<3/4$，使
$$
      c(s/R)^\beta\le A_R/A_s\le C(s/R)^\alpha
                      \qquad (1\le s\le R).
$$
取[伸缩不动磁聚点](../comparison/fixed.md#从直臂到共形不动场) $P$，磁维数为 $h$，第一色以单位距离二点一归一。令 $\omega\in\mathbb Z_2$，这里 $\mathbb Z_2$ 指二进整数群，即互相相容的模 $2^j$ 余数列。对每个 $p\in\mathbb Z$，在物理尺度 $2^p$ 放本层的固定盒及 (2) 中选出的盒，不作格点舍入。计算 $j,a$ 时用 $\omega+p$ 代 $n$。若 $\omega+p=0$，约定只用固定盒。

先保留 $|p|\le M$。在 $P$ 中按[多盒钉扎 (2)](pin.md#结论)给这些盒第一色正向硬钉，取 $e_1$ 的第一色均值，再送 $M\to\infty$，称所得值为 $D_P(\omega)$。下面证明 $D_P$ 连续且有统一正上下界，并且
$$
 \left.
 \begin{gathered}
 n\to\infty,\quad n\to\omega\ \text{于 }\mathbb Z_2,\qquad
       \text{格距 }2^{-n}\text{ 的磁场趋于 }P
 \end{gathered}
 \right\}
 \quad\Longrightarrow\quad
             \frac{\langle X_{z_n}\rangle_H}{A_N}\longrightarrow D_P(\omega).
                                                                    \tag{3}
$$
这里格距极限指零场，未用已加场的收敛作为前提。

* 相对于第 $n$ 层，舍去所有相差超过 $M$ 层的盒，原格均值除以 $A_N$ 的误差至多 $C2^{-\alpha M}$，$M\ge4$。确实由[次可加与一盒上界 (3)](ambient.md#按相对尺度估计共同背景)，可把内侧所有场一次放大到半宽 $\lceil2^{-M}N\rceil$ 的硬钉，代价 $C A_N/A_{\lceil2^{-M}N\rceil}$。若内侧为空无需取整。外侧用[全正壁比较](../aperture/kernel.md#两阶接线)，代价 $C A_{\lfloor 2^{M-1}N\rfloor}/A_N$。同一界传到 $P$ 中的任意有限截取，因为可在同一条实现列分别放上全部指定的钉，不要求这列的 $n$ 实际产生那些余数。故 $D_P$ 有一致的尾界。
* 对固定 $p$，若 $\omega+p\ne0$，则 $n+p$ 的布置最终固定，除舍入外无变化。以 $1/N$ 作格距，所有保留层的实际场满足 $N^3 A_N 2^{-2(n+p)}\to\infty$。因此多盒钉扎极限适用，虽在 (2) 的小盒上强度小于 $l^{-2}$。若 $\omega+p=0$，相应的 $j\to\infty$。当 $p=0$，按 (3) 所引的一盒上界逐盒删除，归一总代价至多
  $$
      C j \frac{A_R^2}{A_l A_N}
                      \le C j\,2^{-(3\alpha-2\beta)j}=o(1).
  $$
  若 $p\ne0$ 固定，距离与 $N$ 可比，代价至多 $C_p j\,2^{-3\alpha j}$。先固定 $M$ 再放开，得 (3)。
* 在 $P$ 中只改第 $p$ 层的附加盒。对给定 $j=\nu_2(\omega+p)$，删去它们的代价至多
  $$
      Cj\begin{cases}
          2^{-jh},&p=0,\\
          2^{-(3j+|p|)h},&p\ne0 .
      \end{cases}                                                   \tag{4}
  $$
  确实由同一盒上界传到固定几何，物理距离 $d$、半宽 $l$ 的费用为 $C l^h/d^{2h}$。$p\ne0$ 时 $d\asymp\max(1,2^p)$。结合一致尾界即得相位连续性。
* 第零层的固定盒单独给出正下界。原格中可减弱至 $(N^3 A_N)^{-1}$ 的同向源，分子保留一次项，分母以 Wick 上盖，见[单盒下界](contrast.md#每盒只留一个系数)。上界由 (4) 和有限层固定盒的界，再加一致尾界。相同的正上下界适用于实际序列 $\langle X_{z_n}\rangle_H/A_N$，因第零层 $j$ 可变时仍有上面含 $3\alpha-2\beta$ 的界。

## 识别相位零点

对每个 $j\ge12$ 和 $J\subseteq[1,k_j]$，置
$$
     a_J=\sum_{i\in J}2^{i-1},\qquad
     \omega_{j,J}=2^j(1+2a_J).
$$
当 $j\to\infty$ 经由同一份 $Y_j=Y$、$k_j=k$ 时，记 $K_P(Y)$ 为第一色在 $0,y_1,\ldots,y_k$ 的连通矩。则
$$
 \boxed{\quad
    2^{(2k-1)jh}\sum_{J\subseteq[1,k]}(-1)^{k-|J|}
                      D_P(\omega_{j,J})
               \longrightarrow M_P^k K_P(Y).
 \quad}                                                             \tag{5}
$$
这里 $M_P>0$ 是[小盒的钉扎系数 (4)](ambient.md#同一个不动场的固有系数)。

确实诸相位都为 $0\bmod 2^j$。对 $0<|p|\le2^{j/2}$，$t=\nu_2(p+\omega_{j,J})=\nu_2(p)\le j/2$。选取附加盒所需至多 $t+1+t/4<j$ 位，因此这些层的全部场在 $J$ 变化时不变。更远的层删去时，(5) 左边总误差为 $O_k(2^{(2k-1)jh-\alpha\lfloor 2^{j/2}\rfloor})$。余下第零层的固定盒与其它层全作共同背景，都离 $e_1$ 至少 $1/4$。以 $e_1$ 为原点，在[任意有限远钉下的交错和 (7)](ambient.md#任意有限远钉下的交错和)中取 $R=2^{-j}$、$l=2^{-3j}$、$L=1/4$，立即得到 (5)。误差趋零只要求对固定 $Y$ 进行。

写 $\operatorname{osc}_j D_P(\omega)$ 为 $D_P$ 在 $\omega+2^j\mathbb Z_2$ 的振幅。则
$$
         \limsup_{j\to\infty} 2^{jh}\operatorname{osc}_j D_P(\omega)>0
                   \quad\Longleftrightarrow\quad \omega=0.          \tag{6}
$$
当 $\omega=0$，取同一份单点表反复用 (5)，因 $K_P(Y)=|y_1|^{-2h}>0$。若 $\omega\ne0$，第零层在这邻域内最终完全固定。余下各层若发生变化，对应赋值必至少 $7j/10$，否则所需位数严格小于 $j$。对两种布置都可用这一判断。按 (4) 对 $p\ne0$ 求和，振幅至多 $C j 2^{-21jh/10}$，即得 (6)。相位恰落在某一层的无限赋值时，该层附加盒为空。

## 极小集的分离

给定 $P$，令
$$
          \mathcal B_P(\omega)=2^{-h}\frac{D_P(\omega+1)}{D_P(\omega)},
        \qquad
          \Psi_P(\omega)=(\mathcal B_P(\omega+l))_{l\in\mathbb Z}.
$$
由 (3) 及[任意长的实际区间](../comparison/fixed.md#移动长窗内的原格场)，$\Psi_P(\mathbb Z_2)\subseteq\mathcal K_b$。事实上在各区间内部选适当的 $n$ 使 $n$ 在二进整数群中趋于任给 $\omega$，只须逐次令模数增加到某个仍小于区间半长的二幂。每一固定步同时有 $A_{2N}/A_N\to2^{-h}$。相位加一的每条轨道稠密，故像为极小紧集。若 W 成立，所有 $n\to\infty$ 列都可按相位抽取子列，像就是整个聚点集。

若 $\Psi_Q(\omega')=\Psi_P(\omega)$，把相同序列的前 $m$ 项相乘，$D_Q,D_P$ 有正上下界，先得 $h_Q=h_P$。再由稠密轨道和连续性，有固定 $c>0$ 使
$$
             D_Q(\varphi)=cD_P(\varphi+\omega-\omega')
                         \qquad\text{对所有 }\varphi\in\mathbb Z_2 .
$$
由 (6) 得 $\omega=\omega'$。再由 (5)，对任一固定 $k$ 的全部表，
$$
                  M_Q^k K_Q(Y)=c M_P^k K_P(Y).
$$
因此每阶第一色连通矩只差该阶共同正倍数。[同阶只知道比例也够](schedule.md#同阶只知道比例也够)给 $P=Q$。简述理由，二点已相同。四点中令两腿并合，剩余两腿用同一正窗积分，点裂后余项是两个二点之积的负两倍，严格非零，故四点共同倍数必为一。于是 $k=1,3$ 两式已给 $M_Q=M_P$ 和 $c=1$。其余每阶由稠密表、分离解析、无接触及[第一色重构](../screening/rebuild.md#结论)传递。

特别地，对 $P=Q$ 也得到 $\Psi_P$ 单射，因而是到像的同胚。若 W 失败，按[分层选择](../selection/level.md#轴迹判据后的简化)，不动场集或含非退化连通紧集，或其内在势值像含非退化区间，两者都至少有连续统多个点。故有相应多份互不相交的极小集。

最后由[有限段检验 (9)](minimal.md#不需要预设频率的有限段检验)，一份极小紧集的情形给 (1)，两份互不相交的极小集已违反 (1)。因为后者在某段固定有限坐标上即有严格正距，任意大的 $J$ 都可在各自的任意晚逼近段中实现。证明了所列等价判据。
