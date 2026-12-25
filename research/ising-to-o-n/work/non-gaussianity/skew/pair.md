# 两段共同接入的磁质量在缩小的窗内给出相交局部时

**研究推导，待复核。** 采用[新添一段的磁质量](marginal.md#结论)的全部假设及极限次序。先固定 $n,\delta$ 取共同格距极限，再让 $n\to\infty$，$\delta^{-1}\le n^a,\ n\delta\le a\log n$，$a$ 固定。用[两段共同吸收](../arrival/second.md#结论)的 $J_{ij}$，它是两条独立参考布朗桥占用 $L_i,L_j$ 的相交局部时。用普通磁单位 $u_A$，换回该页的单位须乘 $\sqrt\delta$。

## 结论

取实数 $0<s<1$，记
$$
 \begin{aligned}
      B_{ij,k}&=\sum_{A:\ i,j\in I_A,\ |I_A|=k}u_A,\qquad
      B_{ij}(s)=\sum_{k\ge2}(1-s)^{k-2} B_{ij,k},\\
      c'_k&=[z^{k-2}](1-z)^{-3/2}.
 \end{aligned}
$$
$K$ 为固定紧区，$\eta_r$ 为非负光滑紧支近似单位，母窗支在单位球。$p=G f$。对 $0<r\le1,\ n r\ge1$，有
$$
 \boxed{\quad
    \frac1{\sqrt n}\mathbb E\sum_{i<j}
       \left\|\eta_r*
          \left(B_{ij}(s)-\frac{p^{-3}J_{ij}}{(2ns)^{3/2}}\right)
                                      \right\|_{L^1(K)}
              \le C_{s,K}\,(\log(2n))^2(nr)^{-1/8} .
        \quad}                                                      \tag{1}
$$
常数允许依赖 $a,f,\eta$。特别当 $n r/(\log n)^{16}\to\infty$，对任一固定 $k\ge2$，
$$
    \frac1{\sqrt n}\mathbb E\sum_{i<j}
       \left\|\eta_r*
           \left(B_{ij,k}-\frac{c'_k p^{-3}J_{ij}}{(2n)^{3/2}}\right)
                                      \right\|_{L^1(K)}
                         \longrightarrow0 .                         \tag{2}
$$
令 $D_{ij}=\operatorname{supp}J_{ij}$，空集距离为无穷。则
$$
     \boxed{\quad
        \frac1{\sqrt n}\mathbb E\sum_{A:\ |I_A|=k}
         u_A\left(\left\{y\in K:\,
            \max_{i<j,\ i,j\in I_A}\operatorname{dist}(y,D_{ij})
                                                  >2r\right\}\right)
                      \longrightarrow0 .
            \quad}                                                  \tag{3}
$$
涉及底块的求和按[段编号集](single.md#结论)聚合后取极限。(3) 用到的是每一对段的**实际相交**，并非仅仅贴近两条轨迹。没有认定 $k\ge3$ 时存在共同的相交点。

## 共同大项附近的高斯估计

先取 $h$ 非负光滑，支在中心位于 $K$、半径 $r$ 的球内，$|\partial^\gamma h|\le C r^{-|\gamma|}$，$|\gamma|\le2$。令 $e_i$ 为相互独立的 Bernoulli 变量，参数 $s$，独立于全部底表、补开试验及底表公平号。按[两次抽号 (3)](marginal.md#同一底表的两次抽号)，置
$$
       S=\{i:e_i=1\},\qquad
       X=\Psi_S=Y+\sum_{A:I_A\cap S\ne\varnothing} d_A,\qquad
                          d_A=(1-\sigma_A)u_A .
$$
对每个固定 $n$，先将所有确定表的场和每个编号集下的 $d_A$ 之和取共同极限。用 $\mathcal F$ 记抽取 $e_i$ 以前的资料，包含这些场及带号读数和各段占用。以下先以 $d_A$ 代替 $u_A$，所得系数加上标 $\sigma$。最后用两次相反符号的平均。

写
$$
      m=\sqrt{2ns},\quad W=X-mp,\quad u=h/p,\qquad b=\log(2n).
$$
对 $0<l\le r$，下列估计使用 $s$ 的任一固定紧子区间，$\|\cdot\|_j$ 为第 $j$ 阶平均范数，
$$
 \begin{aligned}
    \|W_l(y)\|_4&\lesssim l^{-1/2}\sqrt b,\\
    \|P(W)(\eta_{l,y}/p)\|_4+
        \|P(Y)(\eta_{l,y}/p)\|_4&\lesssim l^{-1} b,\\
    \|(P(W)-P_l(W))(u)\|_2&\lesssim r^2\sqrt{l/r}\, b,\\
    \|W(h)\|_2+\|Y(h)\|_2&\lesssim r^{5/2}\sqrt b .
 \end{aligned}                                                       \tag{4}
$$
平滑可另用对称核，这里取对称。$y$ 在稍大固定紧区。$P(W)$ 仍以原牛顿场方差定心。

说明 (4) 的矩界。按[单轴支配 (4)](marginal.md#磁场的共同大项)，每个确定 $S$ 上，$Q_S=X-X(f)p$ 的高斯线性尾和二次型指数尾至多多付 $C n^{C_a}$，可先按 $S$ 平均。取尾和一的较小值后积分，故线性和二次型的任意固定阶范数分别只多 $\sqrt b,b$。按[磁场大项 (5)](marginal.md#磁场的共同大项)，$X(f)-m$ 也只有 $O_j(\sqrt b)$。具体对 $t\ge b$，除去概率 $C n^{C_a}e^{-c t}$，两份二次余量和底场的 $|Y(f)|^2$ 至多 $Ct$，而 $\sum_i e_iL_i(f/p)$ 与 $ns$ 的差至多 $C(\sqrt{nt}+t)$，由独立性及每份占用的固定指数矩。开根时用 $X(f)\ge Y(f)$，若 $t\ll n$ 排除负根，若 $t$ 可比或大于 $n$ 则直接用模的上界。对尾积分即得。于是 (4) 前两行和末行由普通牛顿尺度、$W=Q_S+(X(f)-m)p$ 及 Hölder 给出。第三行对 $Q_S$ 的中心部分用[平滑误差 (7)](marginal.md#在两个半径之间取平滑)，新增的平滑线性误差范数至多 $C b\,r^{5/2}(l/r)^2$，确定空间窗的误差至多 $C b\,r^3l^2$，都可吸收。

## 二阶只对命中本盒的段对作投影

由 (3) 的平方差恒等式，作为分布有
$$
      m p W=P(Y)+\sum_i e_i L_i-\tfrac12 m^2 p^2-P(W).
                                                                    \tag{5}
$$
用 $W^0$ 表去掉右边最后一项再除以 $mp$ 所得的场。它对各 $e_i$ 是仿射的。由 (4) 在半径 $l$ 的单位质量窗上使用，
$$
 \begin{aligned}
    \|W_l^0(y)-W_l(y)\|_4 &\lesssim n^{-1/2}l^{-1} b,\\
    \|P_l(W^0)(u)-P_l(W)(u)\|_2
                   &\lesssim r^3 n^{-1/2}l^{-3/2} b^2
                                  \qquad(nl\ge1).
 \end{aligned}
$$
平方代换用两因子的四阶矩。固定
$$
                         l=r(nr)^{-1/4} .
$$
连同 (4) 即得
$$
           \|P(W)(u)-P_l(W^0)(u)\|_2
                          \lesssim r^2 b^2(nr)^{-1/8}.              \tag{6}
$$

取 $\mathcal I$ 为轨迹碰到同心半径 $3r$ 球的段集。各段独立，命中概率至多 $C r$，由普通布朗运动的球命中概率、起点密度和从首次命中后积分终点权的有界势给出。因此 $\mathbb E|\mathcal I|^2\le C(nr)^2$。取任意 $\mathcal F$ 可测 $|a_{ij}|\le1$，置
$$
    \zeta_i=(e_i-s)/(s(1-s)),\qquad
                Z=\sum_{i<j,\ i,j\in\mathcal I}a_{ij}\zeta_i\zeta_j .
$$
由条件正交性 $\|Z\|_2\le C_s nr$。在 (5) 乘 $uZ$ 积分并对分色取条件期望。$W$ 的二阶系数为 $-B_{ij}^{\sigma}(s)$，只须对集合命中指示在第 $i,j$ 两枚作混合差。$P_l(W^0)$ 的相应系数为
$$
        m^{-2}J^l_{ij}(h),\qquad
       J^l_{ij}(h)=\int\frac{h(y)}{p(y)}
                L_i(\eta_{l,y}/p)L_j(\eta_{l,y}/p)\,dy .
$$
取 $a_{ij}$ 为条件误差的符号，(6) 和 Cauchy 给
$$
  \mathbb E\sum_{i<j,\ i,j\in\mathcal I}
    \left|B_{ij}^\sigma(s)(h)-m^{-3}J^l_{ij}(h)\right|
                       \lesssim \sqrt n\, r^3 b^2(nr)^{-1/8}.       \tag{7}
$$
只留本盒的段对使测试的二阶范数为 $O_s(nr)$。

该式中可将 $J^l_{ij}(h)$ 换成 $J_{ij}(h/p^3)$。事实上 $p^{-1}L_i$ 的二次占用密度恰为 $2G(x-y)$，见[两段相交的核](../arrival/second.md#结论)。两条段独立，故平滑误差的二阶矩至多 $C r^4(l/r)$。具体展开平方，得到在 $u(x)u(y)$ 下 $4G(x-y)^2$ 与同一核单端、双端卷积后再平方的组合。两点距离至多 $C l$ 时用 $C G^2$，更远处用 $C l^2|x-y|^{-4}$，积分得所需界。两份交量都要求该对在 $\mathcal I$ 内，概率至多 $C r^2$，用 Cauchy 得一次绝对误差至多 $C r^3\sqrt{l/r}$。乘 $m^{-3}$ 再对全部段对求和，费用与 (7) 同阶。

## 以总量恢复其余段对

令
$$
           V(s)=\mathbb E\sum_{A:I_A\ne\varnothing}
                     d_A(h)[1-(1-s)^{|I_A|}] .
$$
此处只用普通的非负系数。由 (4) 及 $X-Y$ 的表达式，
$$
        |V(s)-\sqrt{2ns}\int h p|\le C_s r^{5/2}\sqrt b
$$
在 $s$ 的紧子区间上一致。其四阶导数在那里至多 $C_s V(1/2)$，因为 $k^4(1-s)^{k-4}$ 有界于 $k\ge4$，且 $d_A$ 非负。用步长为 $c_s(nr)^{-1/8}$ 的中心二阶差，$c_s>0$ 固定且足够小，得到
$$
 \begin{aligned}
    \mathbb E\sum_{i<j} B_{ij}^\sigma(s)(h)
      &=-V''(s)/2\\
      &=\frac{\sqrt{2n}}{8 s^{3/2}}\int hp
              +O_s\big(\sqrt n\,r^3\sqrt b (nr)^{-1/4}\big).
 \end{aligned}
$$
另一方面 $\mathbb E J_{ij}(h/p^3)=\int hp$，故目标总量为
$\binom n2 m^{-3}\int hp$，只差可忽略的 $1/n$ 相对项。所有 $\mathcal I$ 以外的段对目标为零，实际量非负，故由总量减去 (7) 已算的部分，余项至多同阶。这样 (7) 的估计适用于全体段对。以两次相反的 $\sigma$ 平均，得 $B_{ij}(s)$ 的同式。取 $h(y)=\eta((z-y)/r)$，除以 $r^3$ 再对 $z\in K$ 积分，证明 (1)。这里的检验窗 $\eta$ 不必与二阶逼近中的平滑核相同。

## 提取固定接入数

令 $z=1-s$，把 (1) 中两边按 $z$ 展开。两份系数都为非负测度。在 $z=1/2$ 处卷积后对全部段对求和、对 $K$ 积分再除以 $\sqrt n$，其期望一致有界，由已证总量式及目标均值即可。故在 $0<z\le1/4$ 从 $z^d$ 起的尾部在相同的平均范数中为 $O_d(z^d)$。从常数项开始，将已比较的低次系数减去，除以相应幂后先令 $n\to\infty$ 再令 $z\downarrow0$，得到 (2)。

最后若一对编号在某个位置的 $2r$ 内没有 $D_{ij}$，则该位置的磁质量经 $\eta_r$ 平滑后只在目标卷积恒为零的区域出现。将 (2) 用于稍大紧区，以正性求和全部坏对即得 (3)。这项结论没有把半径推进到严格小于段数倒数。
