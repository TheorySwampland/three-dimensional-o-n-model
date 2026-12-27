# 沿共同直边把荷用两枚收缩接起来

**研究推导，待复核。** 取三维最近邻自由 XY 的一份伸缩不动磁聚点。物理空间 $\mathcal K$、物理局部网 $\mathcal R$ 和紧交换对角群 $G$ 同[接触点上的移荷](../membrane/charge.md)。在该文 (3) 的几何中，若两片之间有共同直边，可将弱极限加强成强星极限，且两枚算子均为收缩。此处使用 III 型因子的态空间齐性，不涉及原格统一谱隙。

## 一段直边

设时零面中互不相交的开片 $A,B$ 在 $p$ 附近分别含一只过 $p$ 的直线的正负两侧。给定任一实际出现的物理荷 $\chi$，任给 $\epsilon_n\downarrow0$，有
$$
   X_n\in\mathcal R(A\cap B_{\epsilon_n}(p))_\chi,\qquad
   Y_n\in\mathcal R(B\cap B_{\epsilon_n}(p))_{\bar\chi},
        \qquad \|X_n\|,\|Y_n\|\le1 ,
$$
每枚都有紧内支撑，且
$$
            \boxed{\quad X_nY_n\longrightarrow 1
                           \quad\text{强星}.\quad}                   \tag{1}
$$
其中 $B_\epsilon$ 表开圆盘，右下标表示共轭荷。两个开片若只共享一个角点而不含这样的两只半盘，本页不作此加强。

### 楔代数的两种因子

取以该直线为棱的楔代数 $M$，在时零面的正侧。用[物理楔的模作用](boost.md)、[楔的对偶](../cofinal/mirror.md)和[真实空间旋转](../cofinal/rotate.md)。$M'$ 是负侧楔代数，真空 $\Omega$ 对二者循环分离，模共轭记为 $J$。任一群元保持真空和 $M$，故与 $J$ 及模酉对易。

模酉的不动向量只含真空倍数。确实，若一向量不动，两根沿楔边界的光平移在该向量上的谱概率分别在一切正伸缩下不变，因而都集中于零。两根生成元之和正比于物理时间能量，按[零能唯一性](../modular/reset.md)，即得结论。

令 $N=M^G$。模酉限制到 $\overline{N\Omega}$ 后仍给 $N$ 的模酉。可由 Haar 期望直接看出，因真空保持的群酉与 Tomita 算子对易，在其图核心上取 Haar 平均给出这一限制的图核心。故 $M,N$ 上真空态 $\omega$ 的中心化子均为标量，取其中元素作用真空，用上一段并用分离性即可。两者均非平凡，事实上 $N$ 中已有局部磁算子。由[平凡中心化子的 III$_1$ 判别](https://arxiv.org/abs/2305.14217)，二者都是 III$_1$ 因子。

### 带指定荷的酉

由[重叠小片的荷支撑](boost.md#用一只重叠开盒补入各荷)，$M$ 中有非零 $\chi$ 荷元素。取其极分解中的部分等距 $T$。初末支撑 $e,f$ 在 $N$ 内，$T$ 仍有荷 $\chi$。由于 $N$ 有忠实正规态且为 III 型因子，$e,f$ 各自与 $1$ 在 $N$ 内等价。取等距 $u,w\in N$ 满足 $uu^*=e$、$ww^*=f$，于是 $U=w^*Tu$ 是 $M$ 中的酉，带荷 $\chi$。

对 $N$ 上 $\omega$ 和 $U\Omega$ 的向量态用[Connes–Størmer 的态空间齐性](https://www.sciencedirect.com/science/article/pii/002212367890085X)。可取酉 $W_j\in N$，使 $U_j=W_j U$ 满足 $\omega_{U_j\Omega}\to\omega$ 于 $N_*$ 范数。两向量态在 $M$ 上均为 $G$ 不变态，先预合成 $M\to N$ 的 Haar 条件期望就给出
$$
                     \|\omega_{U_j\Omega}-\omega\|_{M_*}\to0 .
$$
$U_j JU_jJ\Omega$ 为 $M$ 自然锥中同一个态 $\omega_{U_j\Omega}$ 的向量。于是
$$
                     \|U_j JU_jJ\Omega-\Omega\|^2
                        \le\|\omega_{U_j\Omega}-\omega\|_{M_*}.      \tag{2}
$$
这里是模理论的自然锥，和真实角记录的非负函数锥分开。

为核对 (2)，取自然锥中任意 $\xi,\zeta$，把 $\xi-\zeta$ 依自对偶性分成互相正交的 $\eta_+-\eta_-$。两份 $\eta_\pm$ 的 $M$ 支撑 $p_\pm$ 正交。事实上对 $x\in M$，$\langle\eta_+,xJxJ\eta_-\rangle\ge0$。在 $x=1$ 取任意实方向的一阶导数为零，利用 $J\eta_\pm=\eta_\pm$，即得 $\langle\eta_+,x\eta_-\rangle=0$ 对全部 $x$ 成立。再用 $J$ 也得到对 $M'$ 成立，故 $M'\eta_\pm$ 正交。
于是
$$
      (\omega_\xi-\omega_\zeta)(p_+-p_-)
          =\operatorname{Re}\langle\xi+\zeta,\eta_++\eta_-\rangle
                   \ge\|\xi-\zeta\|^2.
$$
最后一步用 $\langle\zeta,\eta_+\rangle,\langle\xi,\eta_-\rangle\ge0$。这给出所用估计。

### 缩进接触点

$JU_jJ$ 位于 $M'$，荷为 $\bar\chi$。在正负半面取紧内有界片，从各侧收缩球强星逼近这两枚楔酉。先用 Kaplansky 稠密性，再作各自的荷投影，仍为收缩且保留强星逼近，因为 $G$ 保留各片，固定一向量的群轨紧。取真空乘积误差小于 $1/j$，再用关于 $p$ 的物理伸缩将两件支撑送入 $B_{\epsilon_j}(p)$，不改真空配对和荷。于是 $C_j=X_jY_j$ 满足
$$
 \|(1-C_j)\Omega\|^2+\|(1-C_j^*)\Omega\|^2
                      \le 4(1-\operatorname{Re}\omega(C_j))\to0 .
$$
取任一远离 $p$ 的固定小开片，两个差都与该片对易。由[小开片循环](../cofinal/open.md)得到 (1)。

## 直廊中的中性收缩

现取同一空间面中一条有有限个格片的直廊，每两片相邻处都有这样的直边，非相邻片互离。第一片中有收缩 $A$ 的荷为 $\chi$，最后一片中有收缩 $B$ 的荷为 $\bar\chi$。在每处接缝按从左到右的次序取反荷、正荷的 (1)，支撑都与其余接缝和两端互离。

在 $A$ 与 $B$ 间逐个插入，按各自片归并。若共有 $m$ 片，得到
$$
       \boxed{\quad
                   AB=\lim_j D_{1,j}\cdots D_{m,j}
                       \quad\text{强星},\qquad
               D_{i,j}\in\mathcal R_i^G,\quad \|D_{i,j}\|\le1 .
              \quad}                                                \tag{3}
$$
每个 $m$ 可单独取极限，不要求对廊宽或 $m$ 有统一的逼近速度。对角选取可令任意有限个物理向量上的总误差小于给定值。每个因子是真磁局部代数的物理提升，由[连通片的压缩](../fixed/lift.md#连通开区的单次压缩)。

这避免了将弱配对除以一份小常数后随片数产生的范数幂损失。还没有证明可将 (3) 的乘积作为同支撑的**经典**角收缩读数。也没有说 $X_j,Y_j$ 保持真实角正锥。
