# 高荷球态在小角片上的真空逼近

**条件定理，研究推导待复核。** 采用[球面真荷的上确界](../current/boundary.md#球面最低层的上确界)的假设，$h=\Delta$，$\mu$ 为连续磁场的普通概率律。令
$$
         \mathcal V_J=\operatorname{span}\{\Omega_j:|j|\le J\},
                   \qquad J\ge1.
$$
各 $\Omega_j$ 取单位球面真磁芽的二阶实现。对任一单位态 $v\in\mathcal V_J$ 定义 $d\mu_v=|v|^2d\mu$。设 $\mathcal A_s(x)$ 为欧氏球 $B(x,s)$ 内的磁记录，$x\in S^2$。存在固定 $\alpha>0$，
$$
    \boxed{\qquad
        \sup_{\|v\|=1,\ v\in\mathcal V_J}
              \|\mu_v-\mu\|_{\mathrm{TV},\,\mathcal A_s(x)}
                      \le C\min(1,(\sqrt J\,s)^\alpha).
    \qquad}                                                         \tag{1}
$$
若 $F$ 为该球内有界读数，乘法后压回球面芽，再投到 $\mathcal V_J$，则所得算子与 $(E_\mu F)1_{\mathcal V_J}$ 相差至多 $C\|F\|_\infty(\sqrt J\,s)^\alpha$，用极化即可。对球内有时间宽度的测试，这里明确使用同一张球面上的 $|v|^2$ 增权。只有切面可读的测试直接给两端荷态间的算符插入。

记 $G(x,y)=|x-y|^{-2h}$，球面上
$$
          F_j(x,y)=\langle O_j(0) Z(x)\bar Z(y)\bar O_j(\infty)\rangle .
$$
有
$$
 \begin{aligned}
     G(x,y)&\le F_j(x,y)
                \le C\big(G(x,y)+(1+|j|)^h\big),\\
     0\le F_j(x,y)/G(x,y)-1
             &\le C (\sqrt{1+|j|}\,|x-y|)^{\alpha/4}
                   \qquad (|x-y|\le(1+|j|)^{-1/2}).                \tag{2}
 \end{aligned}
$$
这些上界不依赖近临界的角分辨率。与单个固定荷下的短边展开相比，(2) 在 $\sqrt{|j|}\,|x-y|\to0$ 的全部尺度都给真空主项。

## 正间隙删边与相对熵

令 $\kappa>1/2$ 取[小接线到远壳 (1)](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md)的指数。取大数 $L$，$Ls$ 足够小。球面上选 $n\asymp (Ls)^{-2}$ 个中心，彼此相距至少 $10 Ls$。在每个中心半径 $s$ 的小球里取同样的读数，按转动把球心和读数一同搬去。

在原格对第 $i$ 个中心删去一圈半径约 $\sqrt L\,s$ 的方盒跨边，保留盒内自由图。对全部读数的边缘，[任意记录删边 (9)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意记录与删边集合)给原律相对删后律的密度至多 $e^{C L^{-\kappa/2}}$。事实上把切口全部端点与全部读数作两组。在已删图上，内部只须把半径 $O(s)$ 接到半径 $\asymp\sqrt L s$，外部只须把半径 $O(\sqrt Ls)$ 接到半径 $\asymp Ls$ 或更远。用[相对角压强](../../../ising-to-o-n/work/lee/phase/angle.md#定理)、Rayleigh 及小接线界即可，已经删过的其它盒不增加费用。对单个读数单独删一次也有同一估计。

在连续律中先固定单个有界连续磁窗函数，并取上述 $n$ 个旋转副本。沿子列使各模型的自由盒读数律收敛到 $\nu_i$。可先限制读数在紧区间上，设 $P$ 为真空联合律，$P_i$ 为其边缘。逐盒删边和单盒删边分别给
$$
               P\le e^{Cn L^{-\kappa/2}}\bigotimes_i \nu_i ,
                 \qquad P_i\le e^{C L^{-\kappa/2}}\nu_i .           \tag{3}
$$
这里没有把自由盒的乘积直接换成真空边缘的乘积。因各最低层是标量且有[上确界 (5)](../current/boundary.md#球面最低层的上确界)，
$$
           D(\mu_v\Vert\mu)\le\log\|v\|_\infty^2\le C J.
$$
令 $P^v$ 为相应联合读数律。由数据处理及相对乘积参考的熵分解，
$$
                     \sum_i D(P_i^v\Vert\nu_i)
                         \le C J+ C n L^{-\kappa/2}.               \tag{4}
$$
两种全场律均为旋转不变，$P_i^v$ 全相同，$P_i$ 也全相同。取一枚 (4) 最小的指标，以 Pinsker 和 (3) 第二式得
$$
         \|P_1^v-P_1\|_{\mathrm{TV}}
                \le C\big(\sqrt J\, Ls+ L^{-\kappa/4}\big).
$$
由有界连续磁窗函数的逼近传到全部事件，取 $L=(\sqrt J\,s)^{-4/(4+\kappa)}$，便可用 $\alpha=\kappa/(4+\kappa)$。非小参数区直接付一。

## 小片二阶矩与角核

令 $X_s$ 为球面上弦距小于 $s$ 的球冠内 $Z$ 的面积平均再乘 $s^h$。对 $0<s<c$ 有
$$
               \|X_s\|_{L^2(\mu_v)}^2\le C (1+Js^2).               \tag{5}
$$
用固定大 $L$。先取在稍大球中用薄层逼近的实部或虚部，截在高度 $K$。在每个自由盒读数律下都有共同的 $E_{\nu_i}e^{c |X_s|^2}\le C$，由自由盒的二点增边、普通 Wick 及磁二点在球面可积。具体可用非负的物理体窗逼近球冠，各次先固定 $s$ 和厚度送格距，零场磁矩展开的非负相同方向项可由全空间的同窗矩控制。极限方差乘 $s^{2h}$ 有界，常数对薄层一致。于是将 (4) 对应的最小一项用于熵的变分不等式，得到 (5)。撤去截断和薄层时 $v$ 在每个固定 $J$ 下有界，故可用真空磁迹的普通二阶收敛。

对 $v=\Omega_j$，在切面上配对恰为 $F_j$，由两端芽条件化及二点可积。$F_j$ 只依赖角距，交换两点不变，故第一条下界由[双副本乘积不等式](../../../ising-to-o-n/work/infrared/charged.md#证明)应用于 $j(0-\infty)$ 与 $x-y$ 而得。它随弦距不增。确实把两枚高荷固定在通过原点的镜面上，$x,y$ 在同侧时，折叠的差向开迹若有两条都到镜面，可将抵达镜面的一条翻向而反射对应的一枚普通点。由[单份折叠 (3)](../../../ising-to-o-n/work/sector/fold.md#有限图的折叠参数)，反射后的核只保留这一部分。给定 $x,y,y'$ 在单位球面且 $|x-y|\le |x-y'|$，取 $y,y'$ 的垂直平分面即得。若需有限的无穷远端近似，可沿此平面送远。

令 $u=|x-y|$，在 (5) 取 $s=c\min(u,(1+|j|)^{-1/2})$，则冠内两点距离均不超过 $u$。单调性给 (2) 首行上界。对 $s\le c(1+|j|)^{-1/2}$ 再按[带背景的 Wick 界 (3)](../../../ising-to-o-n/work/xy-cft/endpoint/insert.md#带背景的费用)，用 (2) 首行在冠内积分，得 $E_{\mu_v}|X_s|^4\le C$，此处仍取 $v=\Omega_j$。固定 $j$ 可先以同一球面的两端投影和普通磁迹逼近多重积分，$v$ 有界，碰撞集按真空的四阶可积核去除。于是 (1) 和 Cauchy 给
$$
       0\le E_{\mu_v}|X_s|^2-E_\mu|X_s|^2
                                  \le C(\sqrt J\,s)^{\alpha/2}.
$$
在此处取 $J=1+|j|$。若 $u$ 在相应小参数区，取 $s=4u$。冠内一对点的距离在 $[(1-\epsilon)u,u]$ 的面积概率至少 $c\epsilon$，$0<\epsilon<1/4$，可只取首点在中央半冠。此区中 $F_j$ 至少为 $F_j(u)$，而 $G$ 至多为 $(1+C\epsilon)G(u)$，区外 $F_j-G\ge0$。故比值偏差至多
$C\epsilon+C(\sqrt J\,u)^{\alpha/2}/\epsilon$，优化即得 (2)。剩余参数区由首行补足。
