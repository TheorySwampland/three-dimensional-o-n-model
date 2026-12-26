# 六条短方臂把单镜消失传到整张真壳

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta=\beta_\chi$。只假设[标准柱曲率](../../os/vector/twist.md)一致有界。以下去掉[单镜到完整外壳](../stress/gate.md)的匹配报告前提。无需磁场极限。核心是将原格内外之间的分隔层选在六条短方臂的中段。只切方臂的侧墙即可使六片完整分隔，侧墙又都在棱线的细管内。

用格步作长度，$Q_u=[-u,u]^3\cap\mathbb Z^3$。$Z_n$ 为支在 $Q_{o(n)}$ 内的有界实读数，上确界不必一致。记
$$
       p_s(Z)=E[Z\mid\partial Q_s],\qquad
       m_s(Z)=E^{\rm free}_{Q_{4s}}|p_s(Z)|,\qquad
       t_h(Z)^2=E[Z\,\theta_{y=h} Z] .
$$
第一项只用壳内核，最后一项用全格自由态，$y$ 为一根固定坐标轴，$\theta$ 为反射。结论是
$$
 \boxed{\quad
   \begin{gathered}
       \limsup_n m_{\lfloor\lambda n\rfloor}(Z_n)<\infty,\qquad
       t_{\lfloor\lambda n\rfloor}(Z_n)\longrightarrow0\\
       \text{对每个固定充分小的 }\lambda>0
   \end{gathered}
       \quad\Longrightarrow\quad m_n(Z_n)\longrightarrow0 .
        \quad}                                                      \tag{1}
$$
可沿任意趋于无穷的整数子列。复数版分别处理实虚部，$t_h$ 取反射共轭。

## 两次用到的细管删边

一批边位于固定条数、长 $O(n)$ 的线段的 $\gamma n$ 邻域中。所读点集 $D$ 距这些边至少 $c n$，$c>0$ 固定，$\gamma$ 充分小。记删前删后两份零场自由律为 $P_0,P_1$，允许已删其它任意边。则
$$
                    (P_0)_D\le e^\alpha(P_1)_D,\qquad
                    \alpha=C_c\gamma^{2\epsilon}                    \tag{2}
$$
对某个固定 $\epsilon>0$ 成立，只须 $n$ 足够大。按[小接线严格幂](../smoothing/pin.md)和[把接线幂次平方的删边比较](../smoothing/strip.md#接线后删去远处小盒)，把边分给 $O(\gamma^{-1})$ 个半径 $O(\gamma n)$ 的小盒，逐盒至多付 $C_c\gamma^{1+2\epsilon}$ 的对数费用。这是原格零场的比较，没有给定 $D$ 后再取曲率。

还须允许一个 $Z_n$。设两图均含 $Q_{\lfloor n/4\rfloor}$ 的全部内部边，所删细管均在它以外，$H$ 为模至多一、只读 $Q_{\lfloor n/4\rfloor}$ 外的测试，其支撑与细管仍有上述间隔。则
$$
            \limsup_n|E_{P_0}Z_n H-E_{P_1}Z_n H|
                               \le C'_c\gamma^{2\epsilon}.          \tag{3}
$$
复述[六面开棱的加权删除 (3)–(5)](../stress/door.md)以说明常数。取 $s=\lfloor\lambda n\rfloor$，$s'=\lfloor\lambda n/32\rfloor$，$\lambda$ 充分小且固定，$J=\partial Q_s$。令 $B_G$ 是删去 $Q_{\lfloor s/2\rfloor}$ 穿界键的未归一因子，$v(J)=E_{P_1}[B_G\mid J]/E_{P_1}B_G$。两图给定 $J$ 的内核相同，且
$$
              |p_s(Z_n)|\le C m_{s'}(Z_n)v(J)\le C' v(J).
$$
确实在 $P_1$ 中对 $\partial Q_{s'},J$ 作[固定比例删边比较](../stress/volume.md#一张切口的代价)，删去 $Q_{4s'}$ 和 $Q_{\lfloor s/2\rfloor}$ 两道穿界键后，两个边缘独立，正是 $m_{s'}$ 所用自由盒边缘和 $v$ 倍原 $J$ 边缘。对 (2) 取 $D=J\cup\operatorname{supp}H$。另在预删 $G$ 的两图对 $G$ 的端点取 (2)，测试加回 $G$ 的正因子 $B_G^{-1}$，得
$$
              E_{P_1}B_G/E_{P_0}B_G\le e^\alpha .
$$
所以 $E_{P_1}v=1$ 且 $E_{P_0}v\ge e^{-\alpha}$，由共同上盖 $e^\alpha(P_1)_D$ 得
$$
             \int v\,|d(P_0)_D-d(P_1)_D|
                              \le2e^\alpha-1-e^{-\alpha}.
$$
这证明 (3)。全格版本先在大自由盒作此计算，再取自由极限，所有新增切口均有限。

## 中间的六个截面

先固定 $0<\delta<1/100$，令 $u=\lfloor n/2\rfloor$，$w=\lfloor\delta n\rfloor$。用 $i$ 枚举六根有向坐标轴，$x_i$ 指带符号的纵坐标，$x_{\perp i}$ 指另两坐标。定义方臂及十字形区域
$$
 \begin{aligned}
    L_i&=\{u<x_i\le u+8w,\ |x_{\perp i}|_\infty\le u\},\\
    D_*&=Q_u\cup\bigcup_i L_i,\qquad
    C_i=L_i\cap\{x_i=u+4w\},\qquad C=\bigcup_i C_i .
 \end{aligned}
$$
$D_*$ 的出边只有两类。外盖是从 $x_i=u+8w$ 向该轴正方向的边。侧墙是从各 $L_i$ 的横坐标边界沿横向向外的边，纵坐标为 $u+1,\ldots,u+8w$。$Q_u$ 的每条出边都通向一条方臂。

在 $Q_{4n}$ 的自由图上，**只删六臂的侧墙**，记删后律为 $P$。这些墙都在 $Q_u$ 的十二条棱的 $9w$ 邻域，离 $\partial Q_n$ 有统一正比例间距。按 (3)，
$$
       \limsup_n m_n(Z_n)
          \le C\delta^{2\epsilon}
              +\limsup_n\sup_{|H(\partial Q_n)|\le1}|E_P Z_n H| .    \tag{4}
$$
这里的常数与 $\delta$ 无关。删后由 $C$ 完整分隔核心与 $\partial Q_n$，且给定 $C$ 后的内部条件律与 $D_*$ 的自由律 $\pi$ 完全相同。将外盖也删掉，按固定比例删边比较 $P_C\le K_\delta\,\pi_C$，因为 $C$ 距所有外盖至少 $4w$。因此
$$
             \sup_{|H|\le1}|E_P Z_n H|
                 \le K_\delta\, E_\pi|E_\pi[Z_n\mid C]|              \tag{5}
$$
左边仍限于 $\partial Q_n$。$K_\delta$ 可以很大，下一步先固定 $\delta$ 证明右边趋零。

## 分别读取六臂

先证
$$
      \lim_{n\to\infty}\sup_{|g_i|\le1}
           \left|E_\pi\left[Z_n\prod_i g_i(C_i)\right]\right|=0      \tag{6}
$$
其中每个 $g_i$ 都允许依赖截面上的全部原格角。先在全格自由态中删外盖及各臂侧墙的绝大部分，只在每臂根部
$$
                    u<x_i\le u+\lfloor\eta n\rfloor
$$
暂不删侧墙，$0<\eta<\delta$ 固定。每臂已经删去的侧墙和外盖合称 $F_i$。特别是
$$
 \begin{array}{ll}
      x_i\ge u+\lfloor\eta n\rfloor+1,\quad
      |x_{\perp i}|_\infty\le u+1
           &\text{在 }F_i\text{ 的两端及 } C_i\text{ 上}.
 \end{array}                                                        \tag{7}
$$
因此每组 $(F_i,C_i)$ 在自己的纵轴与其余所有组、$Z_n$ 之间有宽度至少 $\eta n/2$ 的空隙。侧墙要归入**它所围的方臂**，不是按被切键的方向分组。

记 $b_i$ 为各自删 $F_i$ 的因子除以全格下各自的期望。对删边后图的 (6) 只需证明全格下
$$
                     E\left[Z_n\prod_i b_i g_i(C_i)\right]\to0 .
                                                                    \tag{8}
$$
总归一化分母 $E\prod b_i\ge1$，由余弦的 Ginibre 正关联沿各删边组强度积分得到。对固定数目、直径 $O(n)$、两两相距固定正比例的删边组，$E\prod b_i$ 也有统一上界，见[分隔删边组 (2)](../stress/door.md#隔开的删边组)。这些界保持到以下运动中的副本和镜像组。若有一枚或多枚互离的 $Z_n$ 且各自距删边组和其余读数有正比例间隔，先在每一枚的充分小固定比例壳取内核预测，依次切出相应四倍自由盒。这样绝对值每枚只付一份有界 $m_{\lfloor\lambda n\rfloor}$，其余归一删边因子的乘积矩仍有界。这里 $\lambda$ 可以依赖 $\eta,\delta$。

依[开面移动](../stress/door.md#同时移动六个开面和磁窗)实施下列切向平移。在两个横轴上，分别利用 (7) 的空隙，将其正负两组逐组沿 $y$ 正移约 $10n$。每次只改变 $y$，余下横轴间隙仍然保持。在 $y$ 负向组与其余组、$Z_n$ 间仍有空隙，把这一组沿第一横轴正移约 $10n$。再以新出现的横轴空隙将它沿 $y$ 正移约 $10n$。现在六组全部在 $y\ge n/3$。用 (1) 左侧的反射范数和 Cauchy，末位置的期望一致趋零。另一侧的反射平方中 $g_i$ 均可去掉取绝对值，故由上述删边组界一致有界。

每次移动的终点可在 $[10n,11n]$ 内任取，所有空隙均保留。沿一次移动所用切面的法向保留正比例空隙，两侧的反射平方按上段的分组界估计。由[切向谱锥](../../ward/flux/cone.md#联合谱的下界)，配对作为切向平移量除以 $n$ 的函数在固定复条带有一致有界延拓，实轴在相应格点处取真值。故终点一段区间上的一致消失传回起点，否则取反例序列和正常族子列，稠密终点格值使极限恒零。逐次逆序传回即得 (8)，包括按 $n$ 任意选取的 $g_i$。

最后补删根部剩余的侧墙，$D_*$ 从全格中分离出来。剩余各段位于十二条棱的 $2\eta n$ 邻域，离所有 $C_i$ 至少 $2w$。由 (3)，固定 $\delta$ 后补删的代价至多 $C_\delta\eta^{2\epsilon}$。先送 $n$ 再令 $\eta\downarrow0$ 得 (6)。

## 从六枚分别测试到任意联合测试

在 $\pi$ 中，每臂另取截面 $W_i=L_i\cap\{x_i=u+2w\}$。在 $x_i=u+w$ 与下一层间切断各臂，令 $q_i$ 为所得第 $i$ 臂外段的自由律。记 $p_i$ 为 $q_i$ 在 $W_i$ 上的边缘，$K_i(z_i,dc_i)$ 为给定 $W_i=z_i$ 的 $C_i$ 律。按最近邻分隔，在 $\pi$ 中给定所有 $W_i$ 后，各 $C_i$ 也按相同的 $K_i$ 条件独立，且不再依赖内部。

考虑有号测度 $\nu_W=E_\pi[Z_n;\,(W_i)_i\in\cdot]$。在充分小的 $\partial Q_{\lfloor\lambda n\rfloor}$ 换内核预测，再同时切四倍盒和上述各臂。按固定比例删边比较，对预测取绝对值即得
$$
                    d\nu_W=f\,\prod_i dp_i,\qquad
                               \|f\|_\infty\le C_\delta .            \tag{9}
$$
具体地，$\partial Q_{\lfloor\lambda n\rfloor}$ 及六枚 $W_i$ 距所有新增切口有至少 $c_{\lambda,\delta}n$ 的间隙。删后七个边缘相互独立，首项积分恰为 $m_{\lfloor\lambda n\rfloor}(Z_n)$。

在 $q_i$ 上再切 $u+3w$ 与下一层之间的横截面。记两侧的 $W_i,C_i$ 新边缘为 $p'_i,\mu_i$，则
$$
             p_i(dz_i)K_i(z_i,dc_i)\le
                        C_\delta p'_i(dz_i)\mu_i(dc_i).
$$
故算子 $T_i g(z_i)=\int K_i(z_i,dc_i)g(c_i)$ 从 $L^2(\mu_i)$ 到 $L^2(p_i)$ 有一致 Hilbert–Schmidt 界。确实核 $k_i=dK_i/d\mu_i$ 满足 $k_i\le C_\delta dp'_i/dp_i$，而 $\int k_i\,d\mu_i=1$，所以 $\int k_i^2\,dp_i\,d\mu_i\le C_\delta$。这里每个固定格距的边缘密度均严格正，估计未使用密度的统一正下界。也见[两种参考律之间的分解](../../ising-ii/compact.md#不同参考律之间的分解)。

令 $\mu=\bigotimes_i\mu_i$。于是
$$
     E_\pi[Z_n;\,(C_i)_i\in d\mathbf c]=g(\mathbf c)d\mu,\qquad
                g=(\bigotimes_i T_i^*) f,\qquad
                       \|g\|_\infty\le C'_\delta .                  \tag{10}
$$
末式由 (9) 和 $\int p_i K_i\le C_\delta\mu_i$。分别将 $T_i^*$ 截到前 $N$ 个奇异值，算子范数误差至多 $C_\delta/\sqrt N$。故 $g$ 在六个对应输出空间的张量积外的二阶范数至多 $C_\delta/\sqrt N$，由 (9) 及六项望远镜得到。每格可各选一组标准正交基。每个基张量系数是 $g$ 与六个二阶单位函数之积的配对。逐个把这些函数截到模长 $M$，因 $\mu$ 为乘积且 (10) 有一致上确界，误差至多 $6C'_\delta/M$。截断后由 (6) 每个系数趋零，先固定 $M$ 送 $n$，再令 $M\to\infty$。这对所有随格距变化的基均成立。固定 $N$ 只有至多 $N^6$ 个系数，故令 $N\to\infty$ 即得
$$
               E_\pi|E_\pi[Z_n\mid C]|=\|g\|_{L^1(\mu)}\to0 .
$$
使用 (4)、(5)，最后 $\delta\downarrow0$，证明 (1)。

## 任意幂的传递

在同一柱曲率前提下，对任意 $Z$ 支在 $Q_r$，$r\ge1$，任取 $\alpha>0$，
$$
      \boxed{\quad m_L(Z)\le C_\alpha
       \left[(r/L)^\alpha m_r(Z)+
                  \max_{2r\le h\le L}(h/L)^\alpha t_h(Z)\right],
                                 \qquad L\ge2r .\quad}              \tag{11}
$$
这里 $h$ 只需整数。正是[单镜传递定理 (1)](../stress/gate.md#从一张镜面到完整外壳的任意幂比较)，现在无需匹配报告。

若 (11) 失败，沿反例列选 $n\in[r,L]$ 最大化 $n^\alpha m_n(Z)$。由 $m_s(Z)\le C m_r(Z)$ 对 $s\ge r$ 成立（先取内核预测，再在四倍 $r$ 处切盒比较），必有 $n/r\to\infty$。以 $Z_n=Z/m_n(Z)$ 归一。每个固定 $0<\lambda<1$，最大性给 $m_{\lfloor\lambda n\rfloor}(Z_n)\le C_\lambda$。又因反例比值无界，$\max_{2r\le h\le n}h^\alpha t_h(Z)=o(n^\alpha m_n(Z))$，故对应单镜范数趋零。这与 (1) 和 $m_n(Z_n)=1$ 矛盾。
