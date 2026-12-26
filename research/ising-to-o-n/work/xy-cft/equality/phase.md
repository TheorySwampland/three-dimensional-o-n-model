# 从横向板核到真磁空间的能量核性

**条件推导，待复核。** 三维自由 XY 在 $\beta_\chi$。沿[真实局域磁酉](../action/compact.md#与磁词及模形式的衔接)的收敛列，取真磁 Hilbert 空间 $\mathcal H$、时间正能量 $H$ 和真空 $\Omega$。假设在同一列上满足[横向核性](../action/rank.md#定理)所需的加权二进压强界，即对某个 $\alpha\ge0$，以 $a$ 为格距，
$$
     \sup_{m=2^j,\ 4\le m\le a^{-1}}
               (am)^\alpha \Pi_m \le C_0,\qquad
              \Pi_m=\log Z(m,m,m)-\mathsf p m^3 .
$$
这里 $Z$ 是全周期配分。可把 $a^{-1}$ 先增到固定倍数，改变常数即可，由周期单位体积压强的单调性。未假设磁场有共同尺度律。

## 局部向量的有效维数

令 $O$ 为任意有界开时空集，$M(O)$ 为[真磁局部代数](../modular/local.md)。设 $E_u=\mathbf1_{[0,u]}(H)$。对任意 $D>0$ 和 $u\ge1$，有正交投影 $P_{u,D}\le E_u$，满足
$$
    \boxed{\quad
       \log(1+\operatorname{rank}P_{u,D})\le C_{O,D}u^\delta ,
       \qquad
       \sup_{A\in M(O),\ \|A\|\le1}
          \|(E_u-P_{u,D})A\Omega\|\le e^{-Du},
       \qquad\delta=\frac{2+\alpha}{3+\alpha}<1 .
          \quad}                                                     \tag{1}
$$

取一张足够大的空间方形 $Q$，使 $O$ 的闭包落在[正速度局域实现可用域](../action/compact.md#与磁词及模形式的衔接) $O_c(Q)$。$M(O)$ 内每个收缩都可用支在 $Q$ 内的原格算子 $X_a$ 在磁空间上强实现，范数至多二。事实上酉可保范数，任意收缩可将实部与虚部分别写成一枚酉的实部。只须得到真空向量的强收敛。

### 按空间平移延拓

把 $Q$ 放在[横向板](../action/rank.md#定理)允许的小中心区，选其长度 $n\asymp a^{-1}$ 为规定形式，$an$ 可在一个预定的大常数和其两倍之间。对参数 $L\ge1$ 选择该文 (2) 的 $m_a\le\exp(C L^\delta)$ 个正规坐标。对坐标共同为零的收缩 $X_a$，横向板核范数至多 $Ce^{-cL}$。令 $H_a$ 为物理能量，$P_{y,a}$ 为主支物理动量，$h_a$ 为一附近的整格距倍数，$h_a\to1$。考虑
$$
 F_a(z)=\langle X_a\Omega_a,\,
             e^{-2h_a H_a}e^{izP_{y,a}}X_a\Omega_a\rangle .
$$
[全格谱锥](../action/regular.md#制备表)给一个统一的正宽水平带，$F_a$ 在其中全纯且模至多一。在一个足够远的固定实开区间的所有格点上，$|F_a|\le Ce^{-cL}$。确实，此时是两张支撑在 $y$ 方向严格分离的横向板，各含普通时间的一枚整数切口。把第二张板的切口时间移到 $2h_a$ 不改变其范数，第一张含伴随，只需[普通横向板界](../energy/plane.md#横向板只付原算子范数)。因而两者相乘即可。该处没有把坐标条件施加在两张板的乘积上。

现在先固定 $L$，沿任意进一步子列取正规族极限。格点变密，极限在该实区间上有相同小量。由二常数定理将该段作带内固定矩形的一条内割，零点所见的调和测度严格正，因此
$$
     \limsup_{a\downarrow0}\quad
       \sup_{\|X_a\|\le1,\ X_a\text{ 在坐标核中}}
                  \|e^{-h_a H_a}X_a\Omega_a\|\le C' e^{-c'L}.
                                                                       \tag{2}
$$
常数与 $L$ 无关；对上确界可逐格距取近最优项。无需让 $L$ 与 $a^{-1}$ 同时趋无穷。

### 同一有限维子空间

从坐标泛函的线性包选 Auerbach 基，取对偶测试收缩 $X_i$。对偶基存在于原格有界算子中，因为这些坐标是迹类泛函，Hahn–Banach 延拓到全迹类后仍保范数。将 $X_a$ 换成相应的坐标投影，至多损失 $m_a$ 倍范数，差在共同核内。故在超积中，所有 $\|X_a\|\le2$ 的向量
$[e^{-h_a H_a}X_a\Omega_a]$
距同一个至多 $\exp(C L^\delta)$ 维子空间至多为 $C''e^{-c''L}$。
取该子空间为各格点上的 $e^{-h_a H_a}X_i\Omega_a$ 线性包的 Hilbert 超积，因秩一致有界而仍有同一维数上界。对所选磁实现，其超积向量正为 $j e^{-H} A\Omega$。把上述子空间用 $E_u e^{H}j^*$ 映到磁空间，误差至多再乘 $e^u$。取 $L=C_D(u+1)$ 且 $C_D$ 充分大，所得像上的正交投影即满足 (1)。

## 只要求实时间有一个空档

给定 $\mathfrak A\subset M(O)$ 和另一个 von Neumann 代数 $\mathfrak B$，假设
$$
                [e^{itH}\mathfrak A e^{-itH},\mathfrak B]=0
                           \qquad (|t|<r),\quad 0<r\le1 .            \tag{3}
$$
这包括有正距的类空分离磁区域，即使两者投到时间零平面时的因果阴影相交。也允许第二个区域无界。还可直接取 $\mathfrak B=M(O^+)'$，其中 $O^+$ 包含 $O$ 的时间 $r$ 邻域。

真空配对有正规泛函的分解
$$
       \omega(AB)=\sum_j f_j(A)g_j(B),\qquad
       \log\Big(1+\sum_j(\|f_j\|\|g_j\|)^p\Big)
                        \le C_{O,p,\epsilon}r^{-(2+\alpha+\epsilon)}
                   \quad(p,\epsilon>0).                              \tag{4}
$$
$A\in\mathfrak A,\ B\in\mathfrak B$。对每个 $\epsilon$ 选一次分解即可同时允许所有 $p$。

选 $\delta<\beta<1$ 充分接近一，使 $\beta\delta/(\beta-\delta)<2+\alpha+\epsilon$。取偶实 Gevrey 阶 $1/\beta$ 的 $\chi\in C_c^\infty(-1,1)$ 在零附近恒一，置
$$
     h_r(E)=\frac12-\frac1\pi\int_0^1\chi(t)\frac{\sin(rtE)}{t}\,dt.
$$
当 $E\ge0$ 时 $|h_r(E)|\le C e^{-c(rE)^\beta}$。这是因为关于 $rE$ 的导数由分部积分有同类界，且函数本身在正无穷趋零。由 (3) 有
$$
       \omega(AB)=\langle A^*\Omega,h_r(H)B\Omega\rangle+
                      \langle B^*\Omega,h_r(H)A\Omega\rangle .         \tag{5}
$$
确实，$\omega(A e^{itH} B)=\omega(B e^{-itH} A)$ 在该空档成立。取正负 $t$ 之差，两个正弦项之和为零。可先将正弦积分下限改为任意正数，再由截断乘子的一致有界性和谱定理送至零。

用 $E_1$ 和 $E_{2^j}-E_{2^{j-1}}$ 切成能带。每一带 $u=2^j$ 上用 (1) 以 $D=1$ 作近似。为得到精确核展开，可在该带内再把用于近似的投影从 $P_{u,1}$ 依次换成 $P_{2u,1},P_{4u,1},\dots$，每次都投回原带。后者与前者之差作用在 $A\Omega$ 上时，范数至多 $2e^{-v}$，这里 $v$ 是前一次的截止。
每个差值映射的秩至多 $\exp(C v^\delta)$，在其像中取正交基给出正常向量泛函。首项秩至多 $\exp(Cu^\delta)$，无需尾部小量。对 (5) 中的 $A\Omega,A^*\Omega$ 都作此展开，在频带上另乘 $\|h_r(H)\|$。于是 (4) 的系数 $p$ 次和至多是常数乘
$$
          \sum_{u=1,2,4,\ldots}
                \exp\{C u^\delta-c p(ru)^\beta\}
               \Big(1+\sum_{v=u,2u,\ldots}e^{C v^\delta-pv}\Big).
$$
将第一指数中的负项留一半求和，余下部分作单变量极大值估计，得到 (4)。

## 互信息和有限测量

由 (4)，在 $\mathfrak A\bar\otimes\mathfrak B$ 上有一份正规态 $\widetilde\omega$，其在单张量上取值 $\omega(AB)$。确实，级数按正规泛函范数绝对收敛。在代数张量积上，乘法是星表示，故对平方非负。由有界强星逼近得正性。还存在正规态 $\varphi,\psi$ 和常数 $K$ 满足
$$
      \widetilde\omega\le K\,\varphi\otimes\psi,\qquad
                      \log K\le C_{O,\epsilon}r^{-(2+\alpha+\epsilon)}.
                                                                        \tag{6}
$$
先把 (4) 各项分实虚部、再取正负部分。舍掉负号项后得正张量上界 $\sum w_i\varphi_i\otimes\psi_i$，其中加权绝对值的平方根和受 (4) 控制。对两侧各按 $\sqrt{w_i}$ 平均并归一即可取 $K=(\sum_i\sqrt{w_i})^2$。

对两边的任意正规有限读数，即从任意两个有限矩阵代数分别映入两边的保幺完全正映射，所得联合态互信息至多 $\log K$。以 (6) 中的乘积态作参照，算子对数单调性给相对熵上界，而换成真实边缘乘积只会降低相对熵。

若 $\Omega$ 对两者的并循环，则 (4) 已直接给出 [Huang 第二版第 20 章的独立副本等距映射](https://hexagonmath.org/pdf/2612.02399v2)。简述构造，在 $\mathcal H\otimes\mathcal H$ 上以自伴迹类 $J$ 表示 $\widetilde\omega$，由 (4) 中的向量泛函也可直接取得。对 $|J|$ 作纯化得 $\zeta$。对代数张量 $X$，记 $\pi$ 为把两槽相乘的表示。因为
$$
             \|\pi(X)\Omega\|^2=\operatorname{Tr}J X^*X
                                    \le\|(X\otimes1)\zeta\|^2 ,
$$
有从 $(X\otimes1)\zeta$ 到 $\pi(X)\Omega$ 的压缩，正交补取零。其伴随的极分解给等距 $V$，满足
$(A\otimes B\otimes1)V=VAB$。
特别是 $F(Z)=V^*(Z\otimes1\otimes1)V$ 映入 $\mathfrak B'$，并固定 $\mathfrak A$。

对 $\mathfrak A=M(O)$、$\mathfrak B=M(O^+)'$，只要 $O$ 非空，真空已有该循环性。于是 $F$ 的值都在 $M(O^+)$。在 $\mathcal H$ 上以递增有限秩角落压缩 $Z$，补空间以角落内一个固定态填入单位，再用 $F$，给出经过有限矩阵的保幺完全正映射。这些映射在 $M(O)$ 上强星收敛到恒等。

此处只需 $O^+$ 内完整的真磁局域代数，不需假设它是某个时空补集的对易子。对时间图的小片，若直接采用其因果域内的真磁代数，(3) 可由任意固定的类空余量得到，不要求在原格先构造随空间位置变化的实时间酉。尚不能由此认定该代数等于所有微观图上读数的弱极限，也没有得到零余量处的信息收敛。
