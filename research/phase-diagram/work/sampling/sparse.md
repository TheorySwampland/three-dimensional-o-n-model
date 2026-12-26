# 任意点集上的全自旋输运

研究推导，待复核。三维最近邻单位球面铁磁，固定有限 $N\ge2$，$\beta>0$，$m_*(\beta)=0$。记 $\pi$ 为平移不变零场态。只对这份参考律使用[平移不变态分类](../../input/README.md#哪些温度必须分清)。下文与 $\pi$ 比较的概率完全任意。

假定齐次场下的每点增压满足 $H(t)\le C t^{1+\alpha}$，$0\le t\le1$，其中 $0<\alpha\le1$。所有分量数可用[弱场幂界](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#结论)取 $\alpha=1/125$，XY 可用[同温度比较](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/circle.md#结论)取 $1/33$。$N\ge4$ 时[两项方差差额](../center/deficit.md#给定记录后同一点的两个方差缺口)允许 $\alpha=1/22$。令
$$
       \theta=\frac{\alpha}{1+\alpha},\qquad
       a=\frac{2\theta}{5},\qquad
       b=a\theta,\qquad c=\frac{b}{4-3a}.
$$

## 结论

取非空有限集 $S\subset\mathbb Z^3$、$n=|S|$，令 $S_\ell$ 为最大范数 $\ell$ 邻域，$Q_\ell=[-\ell,\ell]^3\cap\mathbb Z^3$。对 $S$ 上任意概率 $\lambda$，置
$$
    d=D(\lambda\Vert\pi_S),\quad \delta=d/n,\qquad
    W_H=\inf\mathbb E\sum_{i\in S}\mathbf1_{\{s_i\ne s'_i\}},
$$
下确界取 $\lambda,\pi_S$ 的一切耦合，不相等按整根向量是否相同计算。则对每个整数 $\ell\ge2$，
$$
 \boxed{\quad
 \frac{W_H}{n}
     \le C\left[\ell^{-\theta}
                  +\left(\frac{|S_{\ell+2}|}{n}\right)^{(1-a)\theta}
                       \delta^b\right].
 \quad}                                                        \tag{1}
$$
常数不读点集。特别地，
$$
 \boxed{\qquad
      W_H/n\le C\delta^c,\qquad
      S=Q_R\ \Longrightarrow\
               W_H/n\le C\left(R^{-\theta}+\delta^b\right).
 \qquad}                                                       \tag{2}
$$
取 $\ell=\lceil \delta^{-a/(4-3a)}\rceil+1$，用 $|S_{\ell+2}|\le Cn\ell^3$，就得第一式。第二式取 $\ell=\max(2,R)$。$\delta=0$ 或 $\delta\ge1$ 时直接成立。

这将[整盒耦合](../../../ising-to-o-n/work/uniform-phase-diagram/center/hamming.md)延伸到任意稀疏集。在整盒情形，参考对象是实际全格边缘，因而当 $d$ 小于表面积阶时仍能改进。与[独立种子的办法](../interface/code.md)不同，这里无需整场的局部独立随机数编码，也无须各坐标振幅联合满足格条件。

## 在指定位置加场

将 $\lambda$ 按密度 $d\lambda/d\pi_S$ 延拓为全格概率 $\Lambda$，相对 $\pi$ 的熵仍为 $d$。以下只需证 $0<d<n$。写 $s_i=(z_i,T_i)$，$r_i=|T_i|=\sqrt{1-|z_i|^2}$。取 $U=S_{\ell+2}$，$v=|U|$。由[逐点棋盘比较](../anisotropy/range.md#增压与一个行列式)，
$$
       \log\pi\exp\left(\pm h\sum_{i\in U}T_i\right)
                          \le v H(h)\le C v h^{1+\alpha},\quad 0<h\le1 .
                                                               \tag{3}
$$
确实先在能放下整个 $U$ 的偶环面上作该比较，再将边长送到无穷。任一周期聚点为 $\pi$，各点的场或为零或为同一个有符号实数。这里的 $v$ 不用换成外接盒体积。

取 $h=(d/v)^{1/(1+\alpha)}$，用 $\Pi^h$ 表示 $\pi$ 在 $U$ 上加 $hT$ 后的归一倾斜。熵不等式及 (3) 给
$$
       D(\Lambda\Vert\Pi^h)+D(\pi\Vert\Pi^h)\le C d .
$$
由[单符号投影的二次输运 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/center/transport.md#结论)，投影到 $z_U$ 后可用点权 $h$。这一步只在 $U$ 内需要正场。为说明极限，有限环面的 $z_U$ 边缘及其倾斜边缘均弱收敛。对连续非负密度乘该倾斜边缘再归一，二次输运界由紧性及熵积分连续传到极限。一般有限熵密度先截断再用有界连续函数在 $L^1$ 中逼近，熵也可同时逼近。由数据处理和平方距离开方后的三角不等式，可把 $\Lambda,\pi$ 的两份 $z_U$ 耦合到
$$
    v^{-1}\sum_U\mathbb E|z_i-z'_i|^2\le C(d/v)^\theta,\qquad
    v^{-1}\sum_U\mathbb E|r_i-r'_i|\le C(d/v)^a.                    \tag{4}
$$
第二步用[近零振幅截断 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/center/hamming.md#一沿被略去的轴加场)，在 $r'_i=(d/v)^{\theta/5}$ 分段。$\pi$ 的单点是球面均匀律，在零振幅附近有有界密度，包括 $N=2$。

## 正边界符号的平均

对固定全格振幅 $r'$，在 $i+Q_j$ 作符号 Ising，边强 $\beta r'_k r'_l$，内场 $t r'_k$，直接外邻符号全为正，保留实际外邻振幅。记中心符号均值为 $m_{i,j}^+(t)$。则
$$
    \boxed{\qquad
       \mathbb E_\pi\,r'_i m_{i,j}^+(t)
                         \le C(j^{-\theta}+t^\alpha)
                 \qquad(j\ge1,\ 0\le t\le1/2).
           \qquad}                                               \tag{5}
$$
取 $B=Q_{\lfloor j/2\rfloor}$。对 $x\in B$，缩到 $B$ 并固定正外号只增大 $x$ 处的均值，因 $B\subset x+Q_j$。由平移不变性可先对这些 $x$ 平均。因此左侧至多为 $B$ 上全正外号的对数场增压的平均导数，按每点计。

具体地，用 $\sigma_B^+$ 表示给定振幅后的零场正外号核。条件于整张 $z'$ 及 $B$ 外自旋时，原符号核与它的对数密度比绝对值至多 $C j^2$，只须改穿边的场。故对 $0<u\le1$，
$$
   \mathbb E_\pi\log\sigma_B^+\exp\left(u\sum_B r'_x\sigma_x\right)
            \le C j^2+\log\pi\exp\left(u\sum_B T_x\right)
            \le C(j^2+|B|u^{1+\alpha}),
$$
第一步用 Jensen。左边关于 $u$ 凸且在非负实轴非负，取 $u=\max(2t,j^{-1/(1+\alpha)})$ 的割线就证得 (5)。这里没有把 $\pi$ 下的条件平均换成任一边界下的上界。

## 只在内区比较符号

沿用 (4) 的耦合，各自按相应条件律补齐 $U$ 外全自旋。给定两张投影及外部后，记两份内部符号条件律为 $\eta$ 和 $\sigma'$，其中 $\sigma'$ 为 $\pi$ 一侧的 Ising 核。另设 $\sigma_*$ 把 $\Lambda$ 一侧的条件 Ising 核内振幅换为 $r'$，仍取 $\Lambda$ 一侧的外自旋。条件相对熵链式法则和逐边改振幅的对数密度比给
$$
       \mathbb E D(\eta\Vert\sigma_*)
                      \le d+C\sum_U\mathbb E|r_i-r'_i|
                      \le C v^{1-a}d^a.                            \tag{6}
$$
这里比较的中间律是原 $\pi$ 在第一份投影与第一份外部下的符号条件律。由于 $\Lambda\ll\pi$，其有限区条件核可直接使用。保留第一份外部避免了对整个 $U$ 的穿边数收费。

令 $V=S_1$，$A(\sigma)=\sum_{i\in V} r'_i\sigma_i$。对符号表上的任意测试 $F$，设
$$
          |F(\sigma)-F(\tau)|\le\sum_{i\in V} r'_i|\sigma_i-\tau_i|.
$$
则 $A\pm F$ 均递增。令 $P_u^+$ 为第二份振幅及第二份外邻振幅下，外号全正、整个 $U$ 加场 $u r'_i$ 的核。为同时压住两套外场，在这里将 $U$ 的直接外邻振幅全部提升为一。相反的核 $P_u^-$ 同时反转外号与场。对 $0\le u\le t$，$\sigma'$ 以及 $\sigma_*$ 乘 $e^{uF}$ 后归一所得的律，都被夹在 $P_t^-$ 与 $P_t^+$ 之间。确实相对于上核的密度递减，相对于下核的密度递增，用上下核的 FKG 即可。因 $A+F$ 递增且 $P_t^-A=-P_t^+A$，两律对 $F$ 的期望相差至多 $4 P_t^+ A$。将对数矩母函数的导数从零积到 $t$，得
$$
        \eta F-\sigma' F\le t^{-1} D(\eta\Vert\sigma_*)+4 P_t^+ A .
$$
对 $i\in V$，$i+Q_\ell$ 连同直接外邻都在 $U$，故缩盒后 $P_t^+\sigma_i\le m_{i,\ell}^+(t)$，此时外邻振幅是 $r'$ 的实际值。以有限距离输运对偶、(5)、(6) 得一份条件符号耦合，使
$$
   \mathbb E\sum_{i\in V} r'_i|\sigma_i-\sigma'_i|
                  \le C[t^{-1}v^{1-a}d^a+n(\ell^{-\theta}+t^\alpha)] .
                                                               \tag{7}
$$
符号空间有限，可逐表取可测最优耦合。加上 (4) 的长度差及投影差得到同样的全自旋弦长和上界。取 $t=(v^{1-a}d^a/n)^{1/(1+\alpha)}$，若超过 $1/2$ 则 (1) 由平凡界成立。

## 使自旋完全相等

在 $S$ 上先更新偶点，再更新奇点。每次将一整个独立集按各自给定其余自旋的条件律重抽，不改变任一边缘。对 $\Lambda$ 这一侧先与同一外部下的 $\pi$ 核耦合。该核为单点乘积，逐次揭示用条件熵链式及 Pinsker 所付的不等点数期望至多 $\sqrt{nd/2}$。再与第二份外部下的 $\pi$ 核逐点最大耦合，每点费用至多为邻点弦长和的常数倍。第一次更新后，每个更新点的新弦长至多为不等指标的两倍，故第二次费用仍由原 $V$ 上的弦长及 $C\sqrt{nd}$ 控制。两次以后取 $S$ 边缘即得 (1)。

特别地，对 $S$ 上单点变化至多一的有界可测测试 $F$，由 (2) 取条件到偏差事件后的律，
$$
      \pi\{|F-\pi F|\ge un\}\le2\exp(-c_0 n u^{1/c}),\qquad 0<u\le1 .
$$
这是对整份稀疏样本的结论，仍允许其它 Gibbs 态在该集上对 $\pi$ 付出线性相对熵。
