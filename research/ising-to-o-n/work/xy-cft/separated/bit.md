# 稀疏表中一枚符号的条件概率导数

**条件定理，研究推导待复核。** 取[临界删点表](critical.md)的同一磁场前提。即三维自由 XY 在 $\beta_\chi$ 的非高斯伸缩协变磁场子列，$1/2<\Delta<1$，二点为 $\delta_{ab}|x-y|^{-q}$，$q=2\Delta$，并假设标准柱曲率的固定比例删边比较。采用[挖球表](sparse.md#删点) $D=q$，$\alpha=3-q$。下面的等价检验只涉及一个给定方向，每个保留点只答一位符号，同时注明独立选取的题号。无需连续数据或对数据微分。

## 十个有界问题

固定非负径向 $\psi\in C_c^\infty(B_{1/16})$，积分一。固定光滑概率密度 $k(u,s)$，$u\in\mathbb R^3,s\in\mathbb R$，关于 $u$ 径向，支在 $|u|,|s|<1/8$。取固定充分小的 $t>0$。对内部坐标 $c=1,2$，设
$$
 Z^c(u,s)=e^{\Delta s}\Phi^c(\psi_{u,e^s}),\qquad
 B^{0,c}=\int k(u,s)\sin(t Z^c(u,s))\,du\,ds .
$$
以 $p_a(x)=e_a$、$d(x)=x$ 表示平移和伸缩速度，定义
$$
 B^{a,c}=\mathcal D_{p_a}B^{0,c}\quad(1\le a\le3),\qquad
 B^{4,c}=\mathcal D_d B^{0,c} .
$$
$\mathcal D_v$ 和[稀疏表的运动](sparse.md#一组固定形状与一个条件)相同。十个 $B$ 都是以确定权重对同一正弦求积分，平移和伸缩的权重分别为
$$
          -\partial_{u_a} k,\qquad
          -\operatorname{div}_u(uk)-\partial_s k .
$$
这是对窗位置及对数宽度分部积分得到的。所有固定次相似微分也有确定上界。单位特殊共形微分只需固定阶矩，代入 $K_e$ 测试导数并用 $|\cos|\le1$ 和 Wick 即得。各窗支在单位格内部。

取 $\tau>0$ 使 $\tau\max_{a,c}\|B^{a,c}\|_\infty\le1/2$。在 $x_i=hi$ 放 $X_i^{a,c}=D_{x_i,h}B^{a,c}$。保留点各自独立抽题号 $(a,c)$，十题等概率。给定真场后独立回答
$$
             \Pr(\epsilon_i=\pm1\mid a,c,\Phi)
                           =\frac{1\pm\tau X_i^{a,c}}2 .
$$
以 $Y_i=(10/\tau)\epsilon_i e_{a,c}$ 编码题号与符号，恰有 $E[Y_i\mid\Phi]=X_i$。题号与磁场独立并明示。字母表共有二十项，$Y_i^a$ 表第 $a$ 槽的二维向量。

## 一阶检验

固定单位方向 $e$。给定保留表，对根 $i$ 取[半径 $M$ 的子表](sparse.md#一组固定形状与一个条件) $J=J_{i,M}$。对全部信号作共同特殊共形微分，即在各积分内把磁场换成 $\Phi+z\mathcal D_{K_e}\Phi$。写 $P_{J,z}$ 为所得字母的联合概率，取
$$
          L_{i,M}=h^{-1}\left.\partial_z\log P_{J,z}
                (Y_i\mid Y_{J\setminus\{i\}})\right|_{z=0}.          \tag{1}
$$
数据固定，条件概率由两个严格正的有限表概率相除。只在零点的真实律上要求有某个 $\rho>q$ 使
$$
   \boxed{\qquad
   \frac1{|\Lambda_N|}\sum_{i\in\Lambda_N}
       E[|L_{i,M}-L_{i,M/2}|\mid b_i=1]\le C M^{-\rho},
                       \qquad 2\le M\le4N\text{ 为二幂}.
      \qquad}                                                       \tag{2}
$$
则全磁场有初级共形律。反之，共形时各 $L_{i,M}$ 都为零。尚未在临界模型验证 (2)。

在固定表上，各题概率及导数可用原格磁窗计算，速度只读 $-\operatorname{div}(K_e f)+(\Delta/3)\operatorname{div}K_e f$ 的确定测试。有限个 $u,s$ 积分可先用普通求积，固定几何的光滑测试在紧参数上有一致的各固定阶磁矩。故可先取格距极限再撤求积，或用控制收敛直接取极限。字母概率有固定正下界。这样 (2) 左端由原格上的有限记录给出。

## 逐格删去的恒等式

取[稀疏探针乘积](sparse.md#运动恒等式) $F_N$，读取这里的 $Y^0$，仍只用支撑互离的光滑测试。记 $p_i(Y_i)$ 为给定真场下字母概率。对 $\sigma(x)=v+\lambda x$，置
$$
         W_i=h\mathcal D_\sigma\log p_i(Y_i),\qquad
         Z_i=\sum_{a=1}^3\sigma_a(x_i)Y_i^a+h\lambda Y_i^4.
$$
两者逐点有界，在单位坐标下各为 $\sigma(x_i),h\lambda$ 的线性组合。$\partial_i F_N$ 表对第 $i$ 点第零槽的多项式线性系数，因支撑互离，$F_N$ 在该点至多一次。给定磁场，
$$
   E[W_i\mid\Phi]=0,\qquad
   E[W_i Y_i^0\mid\Phi]=h\mathcal D_\sigma X_i^0=E[Z_i\mid\Phi].
$$
故 $Z_i\cdot\partial_i F_N-W_i F_N$ 给定磁场和其余字母的平均为零。

令 $S_J=\partial_z\log P_{J,z}|_0$，$J_*$ 为全保留表。则 $L_{i,M}=h^{-1}(S_{J_{i,M}}-S_{J_{i,M}\setminus i})$。写 $g_{i,1}=L_{i,1}$，$g_{i,M}=L_{i,M}-L_{i,M/2}$。用 $\circ$ 表给定保留表后减均值，有
$$
   \boxed{\quad
      \lambda E[\mathcal D_{K_e} F_N(X)]
          =\sum_M E\sum_i b_i
             [g_{i,M}Z_i\cdot\partial_i F_N-(g_{i,M} W_i)^\circ F_N].
        \quad}                                                      \tag{3}
$$
左侧以信号替换字母。先固定保留表，全域相似不变给 $E[\sum_i b_i W_i\mid Y_{J_*}]=0$，所以
$$
 E\sum_i b_i S_{J_*}(Z_i\cdot\partial_i F_N-W_i F_N)
       =E\sum_i b_i S_{J_*} Z_i\cdot\partial_i F_N
       =h E[\mathcal D_{K_e}\mathcal D_\sigma F_N(X)].
$$
最后一步先在各测量点独立平均字母。由相似交换子，右侧为 $h\lambda E[\mathcal D_{K_e} F_N(X)]$。利用刚才的条件零均值，可在左端逐格从 $S_{J_*}$ 减去 $S_{J_*\setminus i}$。而 $E\sum_i b_i L_{i,4N} W_i=0$，故可逐项中心化。除以 $h$ 并望远镜即得 (3)。

## 位置导数与近段对数

单位 $B^{0,c}$ 为反号奇，且
$$
         \gamma_a(B^{0,c})=d_t\delta_{ac},\qquad
          d_t=t\int k(u,s)e^{\Delta s}\,du\,ds+O(t^3)>0 .          \tag{4}
$$
$\gamma$ 为[最低奇层系数](spectrum.md#直接插值行列式)，用正弦的三次余项及奇层连续性即得。因此互异点 $h^{-\Delta}X_i^{0,c}$ 的分离极限为 $d_t\Phi^c(x_i)$。

这里还需一次特共形微分的极限。在单位窗中把 $K_e$ 在 $x_i$ 处展开。平移部分为 $K_e(x_i)\cdot\partial_{x_i}$，伸缩部分为 $2(e\cdot x_i) D_{x_i,h}\mathcal D_d B^{0,c}$，转动部分为零，另有 $hD_{x_i,h}\mathcal D_{K_e} B^{0,c}$。最后一项为 $h$ 乘普通奇读数，用奇层界知在分离极限中消失。伸缩系数由 $\gamma_a(D_s B)=s^\Delta\gamma_a(B)$ 求导，得 $\Delta d_t\delta_{ac}$。位置导数的单槽极限可先将导数移给其它固定光滑磁窗，再用可见伸缩展开和磁多项式稠密性。具体地，微分后只多 $h^{-1}$，相应单位读数 $\mathcal D_{p_a}B^{0,c}$ 有所有固定阶矩。展开中可能不衰减的根及多项式系数由逐测试极限唯一确定，因而对有间隔的 $L^p$ 外测仍有幂余项。多槽联合极限与其导数按[常数项和导数的多槽消元](../stress/trace.md#取常数项的近似)，以磁维数 $\Delta$ 代替三即可。于是 (3) 左侧的极限为
$$
             \lambda d_t^m\int (\mathcal K_e S)(\mathbf z)
                       W(\mathbf z)\prod_j f_j(z_j)\,d\mathbf z ,
$$
其中 $m$ 是磁阶，$W$ 为[联合保留权](sparse.md#左端极限与接触校准)。

由单表运动速度的各阶界和条件收缩，$L_{i,M}$ 各固定阶范数有 $M$ 的固定多项式上界。具体地，$K_e$ 可移心到 $i$。在单位坐标各题速度的导数范数至多 $C_p M^2$，点数至多 $C M^3$，可取 $C_p M^5$。故 (2) 仍可插值到[临界删点检验的式 (2)](critical.md#可见配对的两个不同范数)，取某个 $p_*>1,\rho_*>q$。乘 $W_i$ 或 $Z_i$ 不增加局部范数阶数。$g_{i,M} W_i$ 内部反号偶，$g_{i,M} Z_i$ 为奇向量。

为应用[临界近段估计](critical.md#把临界对数留在近端)，只须重证其中 (3) 的对数矩界。给定一枚根保留，取同一个半径 $s\ge h$ 球内 $k$ 个可能重复的格心，$k$ 为偶数。令 $d_j$ 为[按给定次序到此前各点和根的距离](sparse-contact.md#一枚保留根附近的各阶矩)，$r_j$ 为到这 $k$ 点中其它点的最近距离，两者都以下限 $h$ 截断。按[最近邻的多端缩放](recover.md#一个固定正弦通道)，给定删点表时字母乘积的绝对期望至多
$$
                         C_k\prod_j(h/r_j)^\Delta .
$$
距离足够大的单独一腿用 (4) 的奇部估计，在重复点及相距 $O(h)$ 处只需字母的有界性。各端独立作小的相似缩放时，其余字母或其有界乘积仍有统一高矩。

对截断距离有
$$
       \prod_j r_j^{-\Delta}
                  \le C_k s^{k\Delta}\prod_j\min(d_j,2s)^{-2\Delta}.
$$
事实上，把距离小于 $l$ 的点连边，$h<l<2s$。每个大小 $k'\ge2$ 的连通分量中，除首点外所有点各有一枚以前的点距它不超过 $kl$。故 $r_j<l$ 的点数至多 $d_j<kl$ 的点数的两倍。把计数按 $dl/l$ 积分，先将全部距离除以 $s$，即得该式。由[联合保留概率](sparse-contact.md#一枚保留根附近的各阶矩)，得到半径 $s$ 球的单个探针和 $L_s$ 满足
$$
                    E[|L_s|^k\mid b_i=1]
                         \le C_k s^{k\Delta}\log^k(2s/h).
$$
因为 $h^D p_N=h^3$，每次按位置求和至多出现 $\alpha+2\Delta=3$ 的临界核。对固定的更低 $p,u$ 阶同样有[临界式 (3)](critical.md#把临界对数留在近端)的形式，只将平方根对数改为一次对数。各固定磁阶只花固定次对数，仍可按 (2) 求和。

在[远段估计 (6)](critical.md#远段)中用有间隔的奇读数 $X_i^0$ 代替原磁窗，倍率 $h^\Delta$ 仍由奇层提供。固定格距偏移的极限中，近测乘积受内部带符号坐标置换和空间立方群作用，题号一同置换。内部群已有足够对称性迫使二阶内部张量为单位阵的倍数。其余 $m-1$ 个远槽各给 $d_t$。故 (3) 每个固定 $M$ 的极限仍为[近端常数式 (8)](sparse.md#左端极限与接触校准)乘 $d_t^{m-1}$，常数不依赖 $m$。由同色两窗平移校零，再取伸缩，利用 $d_t\ne0$，完成证明。
