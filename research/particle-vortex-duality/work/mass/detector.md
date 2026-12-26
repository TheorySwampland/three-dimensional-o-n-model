# 一枚真实磁通窗的正迹与阈下质量原子

**条件定理，研究推导待复核。** 使用[齐次点词扇区及其质量](packet.md#结论)，固定非零荷 $b$。取[深 Higgs 窗](tension.md#深-higgs-窗)，或在同列点词表示中假设 $m_b>0$ 及下文 (3) 的总荷收敛。设 $\mathscr K$ 为任一枚带正热隙的点单极在时空平移谱下的循环空间。也可取整个 $\mathcal H_b$。记 $H,P$ 为能量、二维动量，$Q(f)$ 是[时间零水平真磁通](../lattice/form.md#任意有限能量向量)，单位为 $2\pi$。$P_R$ 在本页指 $\mathscr K$ 内 $H\le R$ 的投影，在全空间上延零。

## 一个正迹条件

固定**一枚**实 $f\in C_c^\infty(\mathbb R^2)$，$\int f=1$。取 $R>m_b$，置
$$
     A_R=\operatorname{sgn}(b)\,P_R Q(f)P_R,\qquad
                    \mathcal N_R=\operatorname{Tr}(A_R)_+ .
$$
这里取自伴算子的正部，允许迹无穷。对所取空间按[质量分解](../radial/helmholtz.md#整个空间的抽象-lorentz-作用)记 $r(\mu)$ 为每个原子质量的重数。则
$$
 \boxed{\quad
  \mathcal N_R<\infty\ \Longrightarrow\
   \begin{cases}
    [m_b,R)\text{ 内只有质量原子，任意紧子段上个数及重数有限},\\[2pt]
    \displaystyle
      \frac{|b|}{4\pi}\sum_{\mu<R} r(\mu)(R^2-\mu^2)
                                      \le \mathcal N_R .
   \end{cases}
 \quad}                                                           \tag{1}
$$
特别 $m_b$ 必为**孤立的质量原子**。不要求 $Q(f)$ 在带内非负或具有核的点值。若只在点腿循环空间上检查，全部重数在此为一，不排除其它空间还有额外低谱。

条件只涉及带荷两点和中间一枚真实磁通的带内矩阵。它尚未从 GG 的局部板紧性推出。[有界局部读数到板的映射紧性](../lattice/compact.md#连续局部读数)与单个板在能带上的正迹有界是不同要求。适合检查的区间为
$$
            m_b<R<\min\{\tau_b,m_b+\gamma\} ,
$$
$\tau_b$ 为[两簇阈值](tension.md#至最小荷的分解)，$\gamma>0$ 为中性非真空 gap 的下界。这样的区间在实现最小非零质量的荷上必存在。证明 (1) 本身只用 $R>m_b$。若取整扇区而 $R$ 已超过某个正质量两簇和，则[谱加法 (2)](addition.md#结论)迫使 $\mathcal N_R=\infty$。

## 平移平均后只需正部

按[各质量的动量测度](../radial/helmholtz.md#球面读数给出实际的密度)，在 $\mathscr K$ 的有限能量部分可用 $d^2p$ 及动量纤维 $\mathfrak h(p)$，将壳测度的 $1/\omega_\mu(p)$ 乘入向量定标。令 $\mathfrak h_R(p)$ 为 $E<R$ 的纤维。$E=R$ 没有权，因为每个固定正质量上该切片的二维面积为零。若取点腿，用同页的单个制备结论，此时纤维为 $L^2$ 的质量区间
$$
                          \mu^2<R^2-|p|^2
$$
在点腿的质量测度下的空间。这里只有谱表示，不假定几何 Lorentz 对称作用在磁通局部代数上。

若 $\mathcal N_R<\infty$，写 $(A_R)_+=\sum_l t_l |u_l\rangle\langle u_l|$，$u_l$ 为单位向量，$t_l>0$ 可和。在各动量纤维定义
$$
                 B(p)=\sum_l t_l |u_l(p)\rangle\langle u_l(p)| .
$$
这是几乎处处有限迹的正算子，且 $\int\operatorname{Tr}B(p)d^2p=\mathcal N_R$。若 $\psi$ 是 $E<R$ 的向量且 $\|\psi(p)\|$ 本质有界，Plancherel 给
$$
     \int_{\mathbb R^2}\langle\psi,U(y)(A_R)_+U(-y)\psi\rangle\,d^2y
              =(2\pi)^2\int\langle\psi(p),B(p)\psi(p)\rangle d^2p .
                                                                    \tag{2}
$$
每一项用 $\langle u_l(p),\psi(p)\rangle\in L^2$，再按正项求和。

取[对数截断](../lattice/infinity.md#真空的对数截断) $0\le h_n\le1$，在每个紧集上最终为一，$\|\nabla h_n\|_2\to0$。需要的总荷式为
$$
           \langle\psi,Q(h_n*f)\psi\rangle\longrightarrow
                                       b\|\psi\|^2 .               \tag{3}
$$
只取下面指定的稠密测试族。用 $h_n(y)$ 对平移后的 $A_R\le(A_R)_+$ 积分，左边在 $\psi$ 上即 $\operatorname{sgn}(b)$ 乘 (3) 的左边，右边至多为 (2)。所以
$$
       |b|\|\psi\|^2\le(2\pi)^2\int\langle\psi(p),B(p)\psi(p)\rangle
                                                                 d^2p .
                                                                    \tag{4}
$$

## 可用的制备和分纤维

测试族为 $\psi=\chi(H,P)v$ 的有限和，$\chi$ 光滑紧支且支在 $E<R$，$v$ 取一枚正热隙点向量或严格正时间的有限点词及热磁通测试。整个空间时只需取可数稠密制备；可先取有界相位，或用多项式及其矩估计。说明所需两项性质。

1. $\|\psi(p)\|$ 本质有界。对 $v$ 的谱限到 $E<R$ 时，按[球面积分 (2)–(3)](../radial/helmholtz.md#各图的共同-helmholtz-解)在 $m_b\le\mu\le R,\ |p|\le R$ 上积分。取球半径充分大，每处选坐标投影最大的图，给正传播留共同余量。指数因子仅依赖 $R$ 和球半径。在各图的外区，$u_\mu$ 及其一阶导数由该图分解后的测度总变差乘固定常数控制，因多项式能量因子被剩余传播吸收。将各图总变差的质量推前之和取为有限支配测度，就有统一的可积上盖。$1/\omega_\mu(p)\le1/m_b$，故横动量边缘密度有界。
2. (3) 对深窗的这批制备成立。$h_n*f$ 仍在每个紧集上最终为一，梯度二范数至多 $\|f\|_1\|\nabla h_n\|_2$。先用[点词上的总荷和时间平移估计 (5)–(6)](../lattice/ward.md#耗尽到整个空间)于 $v$。该证明的真空四阶界只要共同中性隙，深窗按[逐层有隙估计](../diagonal/segment.md#停在较细高度)可用，单极与实际局部相位的反射平方由[固定实紧段的点律](../current/puncture.md#结论)控制。平移空间 $y$ 时在测试中把 $h_n*f$ 换成反移，差的二范数至多 $|y|\|f\|_1\|\nabla h_n\|_2$，梯度差至多 $2\|f\|_1\|\nabla h_n\|_2$。用[能量型界](../lattice/form.md#任意有限能量向量)和上述时间平移估计，得到时空平移差作用于 $v$ 时的范数界 $C_v(1+|y|+|s|)\|\nabla h_n\|_2$。$v$ 有正传播，故在型域。将 $\chi$ 写为平移的 Schwartz 加权积分即可。也可只对单点循环空间使用 (3)。

对这批向量可以再乘任意光滑紧支的动量函数。故由 (4) 局部化，逐点有
$$
                 (2\pi)^2 B(p)\ge |b| I_{\mathfrak h_R(p)}
                                  \quad\text{几乎处处}.             \tag{5}
$$
具体取可数个测试向量及其有理复线性组合，(4) 乘空间动量切口平方给逐点不等式。它们在几乎每一纤维张成稠密，因在整个 $E<R$ 直积分中稠密，若否可将正交补作可测投影取出非零正交向量。逐点 $B(p)$ 有界，故可闭包。于是
$$
                  |b|\int \dim\mathfrak h_R(p)\,d^2p
                                   \le(2\pi)^2\mathcal N_R .
$$
对任一 $R'<R$，在 $|p|^2<R^2-R'^2$ 中纤维包含整个 $\mu\le R'$ 的质量空间。后者必须有限维，故只有有限个有限重数质量原子。再逐质量积分圆盘面积得 (1)。

## 只用欧氏二点和三点的充分输入

在点腿循环空间中，可以用以下有限矩阵替换 (1) 的输入。取实光滑能量窗 $a(E)$，有紧支撑，在 $0\le E\le R$ 上为一。任取有限个正时间点向量 $v_j$，时空点任意。记
$$
    G_{ij}=\langle v_i,v_j\rangle,\qquad
    D_{ij}=\operatorname{sgn}(b)
            \langle a(H)v_i,Q(f)a(H)v_j\rangle .
$$
若对所有这些表
$$
        \operatorname{Tr}\Big[(G^{-1/2}D G^{-1/2})_+\Big]\le C       \tag{6}
$$
在去掉 $G$ 的核以后成立，则 $\mathcal N_R\le C$。确实 $G$ 的归一把矩阵变成有界自伴型在该有限维子空间的压缩；正部迹等于其中任意正交组的对角和的上确界。所有点制备的线性包在循环空间稠密，由正时间和实空间平移的联合变换唯一性即得。最后压到 $P_R$，保留上界。

每个固定表可只用欧氏读数取得。把 $a(H)$ 以 $e^{-sH}$ 的多项式一致逼近，$s>0$ 固定，$v_i$ 含正热隙，故在 $(1+H)^{1/2}$ 图范数仍收敛，$Q(f)$ 由上述型界传递。展开即两个点和一枚水平磁通，插在正间隔之间。$G$ 只需两个点。必须先按固定有限表取极限，不能在奇异的原点二点上直接积分。推导未给随表大小一致的 (6)。
