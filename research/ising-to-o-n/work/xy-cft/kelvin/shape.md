# 混色镜奇磁矩保留所有小端点标签

**研究推导，待复核。** 三维最近邻零场 XY 在 $\beta_\chi$ 的自由态。将[混色镜奇](multicolor.md)及[完整磁探针](probe.md)中的小端从各腿有界测试的乘积换成任意平方可积的联合权。关键是先把**给定折叠绝对值后的有号余项**整体平方，再对两个独立副本的内积插值。无需给点腿本身的二阶矩定标。

## 格点结论

沿用前文的 $Q_r,M,G,A_r,a=a(r,R),t=r/R\le1/16,N=1+\log(1/t),L_R$。在 $Q_r$ 上取均匀概率测度 $\nu$。写
$$
  \Gamma=\max\left(1,\left(\frac1{|Q_r|}\sum_{u\in Q_{8r}}
                         \frac{G(u)^2}{A_r^2}\right)^{1/2}\right),
   \qquad K_m=\sqrt{m!},\qquad D_m=K_m\Gamma^{m/2}.
$$
对固定实分量表 $(c_1,\ldots,c_k)$，每色均出现偶数次，置
$$
             P_\xi=\prod_{i=1}^k A_r^{-1/2}s_{\xi_i}^{c_i},
                      \qquad \xi\in Q_r^k.
$$
非空词有
$$
 \boxed{\quad
   \|E[((1-M)P_\xi)H]\|_{L^2(\nu^k)}
     \le C^{k+j} D_k\,a t\,N^5(1+N/k)^{k/2}
       \begin{cases}
         \|H\|_2,&\text{远半空间},\\
         K_j L_R,&\text{大磁窗}.
       \end{cases}
      \quad}                                                       \tag{1}
$$
第一行 $H$ 是任一距原点 $R$ 的坐标半空间上的平方可积函数，取 $j=0$。第二行 $H$ 是 $Q_R$ 上的 $j$ 枚磁腿之积，每腿可任取内部单位方向和绝对值不超过 $R^{-3}A_R^{-1/2}$ 的权，允许包住小端。把对数因子换成 $C_\epsilon^k t^{-\epsilon}$ 也成立。

普通中心化版本将 $(1-M)P_\xi$ 换成 $P_\xi-EP_\xi$，只要求总腿数为偶，右侧去掉 $t N^5(1+N/k)^{k/2}$ 和 $L_R$。确实[偶磁词配对](../../os/cluster.md)至少有两条跨边。大磁窗一端先积分，跨边各付 $C\sqrt a$。远半空间先作反射平方，跨边各付 $Ca$，最终开根。每条小端内部二点边的 $L^2$ 费用至多 $\Gamma$，在反射平方中用 Cauchy 分开原侧与反射侧的内部边。每侧内的配对边各用不同标签，故各边费用相乘。下文将重复这一计数。

## 条件符号的张量下界

在有限镜像自由盒，令 $Z_\alpha,T_\beta$ 为[折叠正词](multicolor.md#给定绝对值后的下界)，参数各自带有限概率测度。下标 $-$ 表负部，右侧的 $L^2$ 范数均按全部所列参数的乘积测度取，撇指独立副本。对任意偶数 $b\ge4$ 有
$$
 \boxed{\quad
 \begin{aligned}
 \big\|(E[Z_\alpha(T_\beta-ET_\beta)])_-\big\|_2
    &\le \|E Z_\alpha\|_2^{1-2/b}
             \|E[Z_\alpha Z_{\alpha'}]\|_2^{1/b}\\
    &\hspace{5mm}\cdot
        \left\|E\prod_{i=1}^b(T_{\beta_i}-T'_{\beta_i})\right\|_2^{1/b}.
 \end{aligned}
 \quad}                                                             \tag{2}
$$
事实上，给定全部折叠绝对值 $\mathcal D$ 后设 $z_\alpha=E[Z_\alpha\mid\mathcal D]$，$w_\beta=E[T_\beta\mid\mathcal D]-ET_\beta$。由条件符号正关联，左侧不超过 $\|E[z_\alpha w_\beta]\|_2$。将此数平方，取独立副本 $(\widetilde z,\widetilde w)$，得到
$$
            E[\langle z,\widetilde z\rangle\langle w,\widetilde w\rangle].
$$
第一内积非负，一阶矩为 $\|E Z_\alpha\|_2^2$。其二阶范数为 $\|E[z_\alpha z_{\alpha'}]\|_2$，由同一条件正关联至多为 $\|E[Z_\alpha Z_{\alpha'}]\|_2$。插值得 $b/(b-1)$ 阶范数。对于第二内积，$\langle w,\widetilde w\rangle$ 正是 $\langle T-T',\widetilde T-\widetilde T'\rangle$ 给定两份绝对值后的条件期望，此处两份带撇的自旋另取独立样本。由 Jensen，$b$ 阶矩至多为 (2) 最后一项中张量范数的平方。用 Hölder 再开根即得 (2)。所有输入已只含无条件磁矩，故可取自由穷竭。

取 $T_\beta$ 为 $n$ 条同色腿的乘积，在中心 $y$ 的 $Q_r$ 中的位移为 $\beta\in Q_r^n$，取小端单位。$n$ 为正偶数。允许对词取镜偶部，再在边长 $l$ 的三维格盒中等权平均中心。则
$$
     \left\|E\prod_{i=1}^b(T_{\beta_i}-T'_{\beta_i})\right\|_2^{1/b}
               \le C^n D_n b^{n/2}\min(1,r/l).                      \tag{3}
$$
对所有中心先固定位置，用[双副本消去 (1)](../concentration/parity.md#双副本差)。每组至少两条跨边。两个中心距为 $D$ 时相应二点的标签平方范数至多为 $C\Gamma\min(1,r/(1+D))$。$D\le4r$ 用定义，较远时用[滑动红外](../../infrared/scale.md)。所有边都用互异的标签。先逐匹配对张量取平方范数，再对中心积分，用[每组一根箭头](../concentration/parity.md#以二点矩阵控制中心化和)，即得 (3)。镜偶部可把中心测度改为原盒和镜像盒的等权和，逐腿位移同时反射不改范数。对该测度，核 $\min(1,r/(1+D))$ 的行平均及平方平均开根仍是 $O(\min(1,r/l))$。单中心用 $l=1$。

## 正探针和三块费用

写 $p+n=k$ 为两色次数。用 $A_\alpha(x)$ 表示 $x+\alpha_i$ 上的 $p$ 条第一色腿之积，$B_\beta(y)$ 为 $y+\beta_i$ 上的 $n$ 条第二色腿之积，均用小端单位。设 $M$ 反射第一坐标。先取非负的联合权 $f(\alpha,\beta)$，$\|f\|_2\le1$。定义
$$
 \begin{split}
  W &= \int f(\alpha,\beta) A_\alpha(-r e_1) B_\beta(r e_1)
                                \,d\nu^p d\nu^n,\\
  \widetilde W&=M\mathcal R W,\qquad S=(1-M)(W+\widetilde W),
 \end{split}
$$
$\mathcal R$ 为内部转角 $\pi/2$，在此 $\mathcal R^2=1$。$\widetilde W$ 仍有第一色在负侧、第二色在正侧，只交换两色的次数、反射标签并交换相应权的参数。$S$ 是折叠正词，且 $\mathcal R S=MS=-S$。

取远半空间时先以第二坐标为时间，令 $H_*=\Theta_R S$，$h=N_R(S)$，假设 $h\ge D_k a t$。当小于此数时已足够。取大磁窗时，$H_*$ 用[大窗两半的正词](probe.md#把大端留在原处)，对应每色各偶的分量展开项。两种情形都满足 $MH_*=\mathcal R H_*=-H_*$。置
$$
       (D,D_0)=
       \begin{cases}
          (h,D_k),&\text{远半空间},\\
          (K_j L_R,K_j),&\text{大磁窗}.
       \end{cases}
$$
写 $A_\alpha^\circ=A_\alpha-EA_\alpha$，$A_\alpha^\pm=(A_\alpha\pm M A_\alpha)/2$，反射同时作用于中心与位移。$B$ 同理。对 $x,y\in Q_{R/16}$，$d=y_1-x_1\ge r$，令
$$
     V(x,y)_{\alpha,\beta}
               =E[A_\alpha^\circ(x) B_\beta^\circ(y)H_*].
$$
以下各范数在位移标签上取。对 $x_1\le-r$ 的 $Z_\alpha=A^-_\alpha(x)H_*$ 及交换两侧两色的情形，有
$$
 \begin{aligned}
      \|V(x,y)\|_2 &\le C^{k+j}D_k\,aD\, r/d,\\
      \|V(x+u e_1,y+u e_1)-V(x,y)\|_2
                    &\le C^{k+j}D_k\,aD\,\frac{|u|}{R}\frac rd,\\
      \|E Z_\alpha\|_2
                    &\le C^{k+j}D_p\,aD\,\frac{|x_1|+r}{R},\\
      \|E[Z_\alpha Z_{\alpha'}]\|_2
                    &\le C^{2(k+j)}D_p^2 D_0^2 .
 \end{aligned}                                                       \tag{4}
$$
前两式假设 $p,n>0$，不限制两中心与镜面的相对位置。

* 大磁窗的前两式用[三块配对及薄片](probe.md#三块之间的配对)。每个小端内部边取 $L^2$ 费用 $\Gamma$，不同小端间可用 $C\Gamma r/d$。大窗的腿先积分，带薄片时多得 $C L_R |u|/R$。各匹配的标签仍互异。
* 远半空间用[两中心化词的换向](../mirror/pair.md)。在反射平方中至少两条跨面边、共至少四条跨组边，仍可先用各跨面边的逐点费用 $Ca$，再按 (1) 后的 Cauchy 分开面两侧。由[谱锥平移](../mirror/window.md#位移与代价)得到位移费用。两中心的时间坐标不必相同。
* 第三式用[双镜式 (2)](../concentration/point.md#双镜不等式)，第二镜取在 $w=|x_1|+r$。把 $A_\alpha$ 镜像后全在第二张面的负侧，故可把镜奇差上盖成两条平移 $w$ 的差。大磁窗仍用薄片，远半空间仍用谱锥，中心化单词只需普通跨组配对。此处一般不能将 $MA_\alpha(x)$ 当成 $A_\alpha(Mx)$。
* 最后一式只用普通 Wick。在远半空间，$H_*$ 两次出现，各有自己的一整张独立积分标签表。先把两份 $f$ 用 Cauchy 移出，再逐边估计，所有二点的标签平方范数均不超过 $C\Gamma$。同一形状的各次反射也分别保测度。大磁窗先将两份探针的所有大腿积分。以上计数用 $(2m-1)!!\le C^m K_m^2$ 和二项式上界，分开各组阶乘只付指数常数。

## 整体推开

令 $U$ 为 $\|V(x,y)\|_2$ 在两种颜色次序、$x_1\le-r,y_1\ge r$ 及上述中心范围内的最大值。取 $|x_1|\le C d$ 的 $Z_\alpha$，另一色取正侧 $B$ 或 $B^+$ 在边长 $l$ 的盒内平均。因 $aD d/R\gtrsim t^8D_0$，用 $b=2\lceil 2+N/k\rceil$ 及 (2)–(4)，得
$$
   \big\|(E[Z_\alpha(T_\beta-ET_\beta)])_-\big\|_2
       \le C^{k+j}D_k\,aD\,\frac dR
                       (1+N/k)^{k/2}\min(1,r/l).
$$
$D_p D_n\le D_k$，$t^{-16/b}\le e^{Ck}$。采用 $l\asymp d/N^4$，在 $d\le C r N^4$ 时取单中心。上式右侧可统一取
$$
               E_* = C^{k+j}D_k\,aD\, t N^4(1+N/k)^{k/2}.           \tag{5}
$$

在 $d>C r N^4$ 时，居中构形两中心各轴移动 $c d/N^4$，仍有
$$
                    \|\Delta V\|_2\le C N^{-2} U+C E_* .             \tag{6}
$$
取[中心移动](multicolor.md#从位置平均回到原点)及[切口插值](probe.md#先切去大端的一条薄片)的相同区间。大磁窗切去厚度 $c_1 d$ 的薄片，按 (4) 前两式所用的三块估计，误差至多 $C^{k+j}D_k\,aD t$。复盘上反射 Cauchy 的界可以在标签 $L^2$ 中取 $C^{k+j}D_kD_0$。确实每次只在一条宽 $c_2 d$ 的空隙处切开，每张小标签表完整留在一侧。两侧的反射范数分别按 (4) 的计数取标签平方平均，凡跨反射面的边由空隙给出逐点界，其余按两侧各自的内部匹配用 Cauchy。大窗的腿仍先积分。远半空间时 $H_*$ 同在一侧，亦可先以 Cauchy 提走其 $f$。中心化带出的普通均值项同样估计。由此用次数 $O(N)$ 的插值多项式逼近，误差 $C^{k+j}D_kD_0 t^{12}$。Markov 导数界对每个单位对偶方向使用，故 (6) 第一项常数与标签维数无关。

对 $2r\le d<R/256$，共同平移到 $x_1=-m,y_1=m+\rho$，其中 $m=\lfloor d/2\rfloor,\ \rho\in\{0,1\}$。由 (4) 费用至多 (5)。将 $V$ 写成
$$
     E[A^- (B^+-EB)H_*]+E[(A^+-EA)B^- H_*].
$$
独立平均两中心，在两个加项中分别使用 (5)，由 (6) 还原整个 $V$，得到
$$
                   \|V_-\|_2\le C N^{-2}U+C E_*.
$$
再令 $y'=y+2m e_1$，则
$$
    V(x,y')_{\alpha,\beta}-V(Mx,y')_{M\alpha,\beta}
          =2E[A^-_\alpha(x)(B_\beta(y')-EB_\beta(y'))H_*].
$$
在 $y'$ 上平均，用 (5)。左侧第二项按 (4) 先平移回 $(x,y)$ 的邻域，再用 (6) 还原，第一项直接用 (6)。小 $d$ 时无须平均。因 $\alpha\mapsto M\alpha$ 保测度，
$$
             \|V(x,y)_+\|_2
                 \le \|V(x,y')_+\|_2+C N^{-2}U+C E_* .
$$
这是正部的递推，前一项系数为一。每次居中并推开至多 $C N$ 次达到 $d\ge R/256$，由 (4) 得端点界。合并负部得 $U\le C N^{-1} U+C N E_*$。$N$ 充分大时可吸收，余下用 (4) 即可。

回到 $\pm r e_1$，用 (4) 的第三式处理均值项，因 $M H_*=-H_*$，$E[A_\alpha H_*]=E[A^-_\alpha H_*]$。因此 $|E[S H_*]|\le C N E_*$，单色时直接用第三式。远半空间有 $h^2=E[S H_*]$，消去 $h$ 即得 $N_R(S)$ 的所需上界。

最后取 (1) 左侧的任意单位对偶权，按[折叠支配](../mirror/window.md#折叠支配)将每个点标签分别折到指定半侧，并对联合权取绝对值。第一色的位置换成法坐标 $-|\xi_i^1|$，第二色换成 $|\xi_i^1|$，再相对于各自中心记位移。每个标签最多两个原像，所以推前权的二阶范数至多 $2^{k/2}$。按此数归一即可取作 $f$。对于大磁窗直接在两端同时折叠。对于远半空间先折叠切向反射平方，再对每张固定联合权用[法向递推](../mirror/fixed.md#法向和半空间)，起始处普通二阶范数至多 $C^k D_k$，由两份权上的 Cauchy 及 Wick 得出。最后用反射 Cauchy，证明 (1)。

## 连续场

对协方差为 $\delta_{ij}|x-y|^{-q}$、$1<q=2\Delta<3/2$ 的无接触磁场聚点，取 $R=1$，$r=s$，$P_\xi$ 换为
$$
                \prod_{i=1}^k s^\Delta\Phi^{c_i}(s\xi_i)
$$
的矩密度，$\nu$ 为 $Q_1$ 上的均匀概率测度。(1) 和普通版本成立，取 $a=s^q,t=s$，$\Gamma,L_R$ 都换成只依赖于 $q$ 的常数。无需原格二点平方收敛。

具体地，先在连续参考盒按等边分割，每枚点腿换成该格内的平均。每个固定分割的折叠及 (2) 由原格的有限磁矩极限得到，交换左右时使用对称分割。积分护界只在极限场中取。任意两腿的分格二点矩阵都是相应平方可积核的条件平均，其标签平方范数有统一界。分开中心及切去薄片所用的行和分别由距离和 $q<2$ 保证，位置平均先用有限表再取积分。复延拓用连续反射正性及谱锥，或先在固定间隙下由格点插值取极限，见[幂律场的切口](probe.md#连续场及指数测试)。所有费用与分割无关。递增分割到点标签，按平方可积对偶即得所述核及上界。
