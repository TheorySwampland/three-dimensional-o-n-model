# 驻定测试的平移商与错开的中心空格

**研究推导待复核。** 取[省去中央一格的形式标签](../relative/lift.md)及[分离乘积](../relative/product.md)。设 $\mathcal A$ 为实有限维交换局部代数，剩余域实，$\mathfrak n^{m+1}=0$。使用 $\mathcal X=\mathcal S_\infty\otimes\mathcal A$，$\mathcal S_\infty$ 表全部有限矩和多项式权的交，见[各阶空间](../relative/graded.md#按阶的空间)。正阶插入假定在此空间且保留内部两色带符号置换对称性。$b>1$ 是奇数。记形式反向算子为 $\mathscr L$，实部为 $\mathcal L$，归一驻定泛函为 $\nu$。由[驻定相容](../relative/formal.md)，
$$
             \mathscr L\tau_{bx}=\tau_x\mathscr L,\qquad
             \nu\tau_x=\nu,\qquad \nu\mathscr L=\nu
                                             \quad(x\in\mathbb Z^3).
$$
以下建立带任意整数位置的一致差分上盖。关键有两处。一是先用**没有移动**的分离乘积和真实磁词证明形式平移保持全部能量下界。二是对同时出现的有限个格点作同一次平移，使每一条祖先路径都反复遇到未读子格。单点的任意路径确实可能从来不遇到空格。

## 平移在低能量商上的作用

写
$$
 \begin{gathered}
    \mathscr J_\lambda=J_\lambda\mathscr P_\lambda,\qquad
    \mathscr P_\lambda=\mathscr j_\lambda\mathscr J_\lambda,\qquad
    L_\lambda=b^{-\lambda}U_\lambda,\qquad
    \mathscr J_\lambda\mathscr L=L_\lambda\mathscr J_\lambda,\\
    \mathcal X_{\ge d}=\bigcap_{\lambda<d}\ker\mathscr J_\lambda .
 \end{gathered}
$$
$\mathscr J_0=\nu$，按常数归一。这些空间的正交性只在实部的球面能量中使用。对任意有限截止 $T$，$\mathscr J_{\le T}$ 表全部不超过 $T$ 的坐标，记其像为 $V_T$。有
$$
 \boxed{\qquad
    \mathscr J_{\le T}(\tau_a F)
         =\exp\left(\sum_{l=1}^3 a_l P_l\right)\mathscr J_{\le T}(F),
             \qquad a\in\mathbb Z^3 ,
        \quad P_l:E_\lambda\otimes\mathcal A
                         \longrightarrow E_{\lambda+1}\otimes\mathcal A .
   \qquad}                                                         \tag{1}
$$
$P_l$ 两两交换，超过截止或能量不存在的项为零，逐截止相容，且 $P_l U_\lambda=U_{\lambda+1}P_l$。特别 $\nabla_l=\tau_{e_l}-1$ 使每个能量下界提高一。

### 先排除向低能量泄漏

固定 $F\in\mathcal X_{\ge d}$，$a\in\mathbb Z^3$。若 $\tau_a F$ 有低于 $d$ 的坐标，取最低者 $\lambda$。真空因平移不变已排除。在非零向量 $u=\mathscr J_\lambda(\tau_a F)$ 中取首个非零 $\mathfrak n^p/\mathfrak n^{p+1}$ 分量，再取一个非零实坐标 $u_0$。以 $\Delta$ 表真磁层。取互异非零整数点 $y_i$ 和真磁标签 $v_i$，令 $M_i=\mathscr j_\Delta v_i$，$1\le i\le q$。有
$$
    \nu\left[(\tau_a F)\prod_i \tau_{b^k y_i} M_i\right]
        =\nu\left[F\prod_i \tau_{b^k y_i}(\tau_{-a} M_i)\right] .
                                                                    \tag{2}
$$
每个 $\tau_{-a} M_i$ 是内部反号奇，故所有低于 $\Delta$ 的坐标为零。这里仅用实部的[最低奇谱](../stress/fusion.md#只假定共形子列时)及投影的内部等变性。由[固定整数配置的乘积上盖](../relative/product.md)，右侧是
$O((1+k)^C b^{-k(d+q\Delta)})$。

左侧乘 $b^{k(\lambda+q\Delta)}$ 后，先把 $\tau_a F$ 换成 $\mathscr j_\lambda u$，高层余项指数趋零。取上述首个非零坐标，标记的正阶变化全消失，极限正是零阶的 $u_0(0)$ 与各 $v_i(y_i)$ 的物理核。这使用[真实乘积识别](../relative/product.md)，并允许任意有限能内态。故这个核在每个此类整数配置上为零。由零阶连续伸缩和互异点的连续性，对所有互异非零实位置也为零。球外磁词的循环性使 $u_0=0$，矛盾。得 $\tau_a\mathcal X_{\ge d}=\mathcal X_{\ge d}$，最后用到 $-a$。

### 生成元

在 $V_T$ 上有格平移表示 $T_a$，按能量向上三角。其每个实对角块是恒等。给一项直接证明。用[空格的球芽代表 (2)](../modulus/hole.md#固定小球中的精确代表)，对实 $u\in E_\lambda$ 有 $j_\lambda u=d_0^{-\lambda}\mathcal R(u_{d_0})$，其中 $u_s$ 是半径 $s$ 的球芽变量。由[物理能量读数 (4)](../modulus/label.md#从一格字母读到全部有限能带)和整数平移相容，在半径 $R$ 很大的球上算 $\lambda$ 坐标。缩回单位球，将半径 $d_0/R$、中心 $a/R$ 的球芽先给定同心半径 $1/4$ 的芽，得
$$
      J_\lambda(\tau_a j_\lambda u)
                =4^\lambda\Pi_\lambda^D[\tau_{a/R} u_{1/4}] .
$$
右端的平移是物理场上的平移。送 $R\to\infty$ 得 $u$，因为物理二阶平移强连续，先在光滑窗再用稠密性即可。

于是 $T_{e_l}-1$ 幂零，在实部是严格升层算子，形式剩余项严格升幂零阶。定义 $P_l=\log T_{e_l}$，各对数为有限和且两两交换。写 $L=\bigoplus_{\lambda\le T}L_\lambda$。由 $L T_{b e_l}=T_{e_l} L$，有 $L P_l=b^{-1}P_l L$。两个能层之间的方程在 $\mu\ne\lambda+1$ 时是非零实数倍恒等加幂零，故 $P_l$ 只有 $\mu=\lambda+1$ 的块。余下即 (1)。

## 任意有限点的同一次移动

记 $J_b=\mathbb Z^3\cap[-(b-1)/2,(b-1)/2]^3$，$\pi x$ 由 $x=b\pi x+d$、$d\in J_b$ 定义。对任意 $q$ 个点 $x_i$ 和深度 $k$，可取 $a\in J_{b^k}$，使每个 $x_i+a$ 的低 $k$ 位中每连续 $L_0=2q+2$ 位都包含相邻两个零位。确实从最低位起轮流给第 $1,\ldots,q$ 处各分配两位，循环执行，每次使该处的两位全为零。给定较低位后，平移中尚未给定的这两位可任取模 $b^2$ 的剩余类，已含加法进位。尾段不满两位时任取即可。

把任一条这样的路径写成位串 $d_1,\ldots,d_k$，最低位在先。对任一连续子段 $e_1,\ldots,e_s$，写
$$
              B_d=\mathscr L\tau_d,\qquad
              B_{e_s}\cdots B_{e_1}=\mathscr L^s\tau_z,\qquad
              z=\sum_{i=1}^s b^{i-1} e_i .
$$
下文用 $|\,\cdot\,|_u$ 记任一固定有限矩、固定多项式层权的范数，向上调整可包含有限组范数。结论是对 $d\ge0$，
$$
 \boxed{\quad
          |B_{e_s}\cdots B_{e_1}F|_u
                   \le C (1+s)^m b^{-ds}|F|_v
                      \qquad (F\in\mathcal X_{\ge d}) .
       \quad}                                                      \tag{3}
$$
$C,v$ 可以依赖 $q,d,u,\mathcal A$ 和固定输入势，和总长度、各位置及子段选择无关。此处 $d$ 作下界，$B$ 的下标为格向量。

### 实段的空格

先取实部，即每步用 $\mathcal L$。$s<L_0$ 时只有有限种运算。否则在最后 $L_0$ 位中有 $e_{j-1}=e_j=0$。第 $j$ 步删除的中央子树是边长 $b^{j-1}$ 的整盒，$z$ 距其中心至多 $(b^{j-2}-1)/2$。全部第 $s$ 层字母都不使用这座盒的初始字母，故在 $z$ 周围留出半径 $c_q b^s$ 的空隙。该位置在终端单位中位于 $Q_{1/2}$。

对支在 $Q_r$ 的实 $F$，满足全部低于 $d$ 的 $J_\lambda(F)=0$ 时，有
$$
                  \|\mathcal L^s\tau_z F\|_p
                \le C_{p,q,d}(1+r)^d b^{-ds}\|F\|_p,\quad 2\le p<\infty .
                                                                    \tag{4}
$$
若 $C_q(1+r)>b^s$，用收缩。否则从初始物理球面芽半径 $C(1+r)$ 传播到以 $z$ 为中心的空隙内球面芽，最后再条件于终端表。给定真场后两处私有数独立，内端实部的各低能坐标按**自己的中心**计算，正好为零。

说明这里的 $p$ 阶传播。单位球面芽上的同心传播 $T=e^{-(\log b)D}$ 是紧二阶 Markov 算子，见[面芽分隔与能带维数](../multiplication/uniform.md#结论)，每个固定能层都在所有有限阶空间内，见[球芽代表](../modulus/hole.md#固定小球中的精确代表)。取有限分箱条件平均 $Q_n$ 强趋恒等，紧性使 $Q_n T Q_n\to T$ 于二阶算子范数，两端的无穷范数至多一，插值给任意 $2<p<\infty$ 的算子范数收敛。故在各 $L^p$ 上仍然紧。若需要，可依次选分箱在 $T$ 的二阶单位球像的有限网格上逼近，用自伴性同时控制另一端。$L^p$ 嵌入 $L^2$，因此每个非零特征值和广义特征向量仍来自二阶空间。在低坐标共同核上扣去等于 $d$ 的有限秩谱投影，余谱半径严格小于 $b^{-d}$。由谱半径公式和投影半单性，有 $\|T^l\|\le C b^{-dl}$ 于该共同核。非整步部分仍是收缩。即得 (4)。

加层权时，用[固定输入的空间尾 (5)](../relative/reverse.md#固定输入的空间层尾)和[实矩版本](../relative/graded.md#反向指数收敛保留)，中心在终端单位中至多移动一格，故门槛仍可取 $C((1+r)^3+s+1)$。在门槛以前逐项用 (4)。为吸收 $s$ 的多项式，先把 $F$ 中恰在 $d$ 的分量分开。对于高于 $d$ 者可略提高 (4) 的指数。对 $d$ 层，也可以直接采用下段的统一做法。

对所有这类柱函数，半径 $c_q b^s$ 空隙内取同心固定比例球。以终端为单位，(4) 的条件均值在**先给定该球芽**时已经满足同一估计，球心在 $Q_{1/2}$，且球内实变量在终端表中有[后验空间尾 (5)–(6)](../modulus/label.md#后验的局部性)。故任意输出层权及有限矩，只需在 (4) 右侧换一个较高的 $p$。具体地，对任一球芽变量 $H$，$Z=E[H\mid A^{s}]$ 满足 $\|(1-\Pi_n)Z\|_1\le Ce^{-cn}\|H\|_2$，常数在这些均位于固定盒内的变量上一致。用 $\|(1-\Pi_n)Z\|_{p'}\le 2\|H\|_{p'}$、$p'>\max(p,2)$ 插值即可求和。在 $C_q(1+r)>b^s$ 的余下情形只用收缩及上段门槛，此时 $s$ 的幂由 $1+r$ 吸收。按[低能的柱右逆](../relative/lift.md#实部的二阶估计)逐层减去低能读数并求和，总减量为零。得到实部的 (3)，不带 $(1+s)^m$。

### 幂零分段

以 $Q$ 和 $Q_0$ 表分别投到 $\lambda<d$ 的形式投影及其实部。令
$$
              C=Q Q_0+(1-Q)(1-Q_0).
$$
它模 $\mathfrak n$ 为恒等，连续可逆，且 $QC=CQ_0$。由 (1)，每个 $B_e$ 保持 $\ker Q$。于是在 $\ker Q_0$ 上，$C^{-1}B_eC$ 等于 $\mathcal L\tau_e$ 加一项严格升幂零阶的连续算子。展开乘积，每项至多出现 $m$ 次这种变化，其余至多 $m+1$ 个实段各有上述上盖。空段直接按恒等处理。逐段调整输入范数至多固定次数，可能的位数有限。总项数至多 $C_m(1+s)^m$，损失的至多 $m$ 枚 $b^{-d}$ 吸收到常数。共轭回去即得 (3)。

## 任意整数位置的乘积和差分

设 $x_i\in\mathbb Z^3$，$q\ge2$，$\min_{i\ne j}|x_i-x_j|\ge R\ge1$，直径至多 $AR$。若 $F_i\in\mathcal X_{\ge d_i}$，则
$$
   \left|\nu\left[\prod_i\tau_{x_i} F_i\right]\right|
      \le C_A (1+\log R)^C R^{-\sum_i d_i}\prod_i|F_i|_v .          \tag{5}
$$
这里 $A$ 是固定的几何常数。若某些 $F_i$ 另作 $\nabla^{\beta_i}$，可把 $R$ 的指数再减 $\sum_i|\beta_i|$，$C,v$ 可随阶数改变。每个 $\mathscr j_{\lambda_i}u_i$ 作差分时，在任意截止内的各层由 (1) 直接给出。

证明时先将一处移到原点，取 $b^k\le R<b^{k+1}$，加上上文的共同平移。第 $l$ 步后位置为 $x_i^l=\pi^l(x_i+a)$，局部测试 $F_i^l$ 是相应的 $l$ 个 $B_e$ 乘积。每步把
$\mathscr L\prod_i\tau_{x_i^l}F_i^l$
换成 $\prod_i\tau_{x_i^{l+1}}F_i^{l+1}$。在最后固定个数的步以前，位置大小至多 $C_A b^{k-l}$，最小距离至少 $c b^{k-l}$。由[一步分离乘积](../relative/product.md)，任给 $N$，这一步的误差在 $\nu$ 所需范数下至多
$$
             C_{N,A} b^{-N(k-l)}
                   (1+l)^{qm} b^{-l\sum_i d_i}\prod_i |F_i|_v .
$$
剩余步及最终乘积用有界位置上的连续性即可。取 $N>\sum_i d_i$，用 $\nu\mathscr L=\nu$ 逐步相加，得到 (5)。由同一证明，若起始位置离原点至多 $AR$，在共同平移以后，左侧的 $\nu$ 可换成 $\mathscr L^k$ 并取任一固定输出范数，因 $\mathscr L^l$ 在这类范数上有一致的连续上盖。这个版本保留局部簇的全部输出信息。
