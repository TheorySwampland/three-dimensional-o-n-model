# 空环恢复只需单向支配

**条件定理，研究推导待复核。** 取三维零场 XY 真自由平面，$\beta_\chi$，加[带权压强](../action/direct.md#几何与参数) $\mathcal P_R=O(1)$。在[物理能带内的删角](../equality/physical.md)中可以同时去掉远端信息条件和恢复后必须接近真空的要求。对一张固定的正宽空环，恢复态只需能按任意精度被真空边缘的有限倍支配，倍数可依精度。还可只要求下述单侧距离趋零。此距离在实际几何上是否足够小仍待证明。

## 两个闭空间

采用格距 $1/R$ 的自由超滤。令 $\widehat{\mathcal H}$ 为原格真平面 Hilbert 空间的整个超积，$p_{\rm f}$ 为[全部有限物理能带的闭包](duality.md#全部有限能量)的投影，$p$ 为[真空生成部分](reset.md#真空生成的部分) $\mathcal K_{\rm loc}$ 的投影。$[A]$ 表一致有界的真实量子算子列在整个超积上的作用。以下 $\mathcal E$ 是**复**闭包，
$$
       \mathcal E(V)=
           \overline{\{[A]\Omega:\operatorname{supp} A\subset V\}},
       \qquad
       \mathcal E_+(W)=\bigcap_{\epsilon>0}\mathcal E(W^\epsilon),
$$
其中 $W^\epsilon$ 是固定有界坐标矩形 $W$ 四边外移 $\epsilon$。允许有一份输出辅助 $\mathcal G_R$，写 $\mathcal E^{\mathcal G}$ 时把 $A$ 换成列算子，$[A]$ 从 $\widehat{\mathcal H}$ 取值到带输出辅助的整个超积。令
$$
        \mathcal S^{\mathcal G}(L)=
           \overline{\mathrm{span}}\{[C]v:\operatorname{supp}C\subset L,\
                                      v\in\mathcal K_{\rm loc}\}.
$$

记 $e_+,e_+^{\mathcal G}$ 为 $\mathcal E_+(W),\mathcal E_+^{\mathcal G}(W)$ 的正交投影。若 $W\Subset W'$ 也是固定矩形，$B=(W')^c,\ L\subset W$，则
$$
 \boxed{\quad
          [p,e_+]=0,\qquad
          e_+^{\mathcal G}\mathcal E^{\mathcal G}(L\cup B)
                         \subset \mathcal S^{\mathcal G}(L).
       \quad}                                                        \tag{1}
$$
$B$ 是无穷平面的整个补因子，$L$ 允许贴着 $W$ 的边。还可把 $L$ 换成 $W$ 内的逐格任意子集。

先看第一式。真实 $A$ 的支撑在 $W^\epsilon$ 时，
$$
           p[A]\Omega=p_{\rm f}[A]\Omega
                          \in\mathcal E(W^{2\epsilon}).
$$
等式由局部生成空间的定义，因为 $p_{\rm f}[A]\Omega=b(A)\Omega$。包含由[压缩对偶与有限输入表上的同时纯化](duality.md#收缩和放大)，先取酉再取线性包。由 $\epsilon$ 任意小知 $p$ 保持 $\mathcal E_+(W)$，故与 $e_+$ 交换。这一步不用压强条件。

若 $Z$ 支在 $B$，由[同层乘法](duality.md#全部有限能量)，对上面的 $A$ 和充分小的 $\epsilon$ 有
$$
        \langle [A]\Omega,[Z]\Omega\rangle
            =\langle p_{\rm f}[A]\Omega,p_{\rm f}[Z]\Omega\rangle
            =\langle [A]\Omega,p[Z]\Omega\rangle .
$$

所以 $e_+[Z]\Omega=e_+p[Z]\Omega\in\mathcal K_{\rm loc}$。若列算子 $C$ 支在 $L$，则
$$
                      e_+^{\mathcal G}[C]=[C]e_+
$$
因为对每个 $\epsilon>0$，$[C]$ 和伴随分别将一侧闭空间送入另一侧。故 (1) 第二式对 $J=C Z$ 这样的乘积列成立。

再看任意共同的 $L,B$ 联合列 $J$。只须说明对任一有限张 $\mathcal E_+^{\mathcal G}(W)$ 的测试表，$[J]\Omega$ 的内积可由有界的乘积列之和逼近。取一张中间矩形 $V=W^\epsilon\Subset W'$，将该表以 $[A]\Omega$ 逼近，$A$ 为 $V$ 上的有界列算子。在
$$
                       \langle A\Omega,J\Omega\rangle
$$
中，以 $J$ 为变量的泛函在 $L\mathcal G$ 和 $B$ 两侧有[逐精度有限项逼近](../energy/product.md#有限表条件)。事实上先对 $V,B$ 的真空联合边缘用[直接核分解 (8)](../action/direct.md#相邻两级相减)，物理能量取零。每一近似项皆为两侧迹类的张量积，在 $V$ 侧把 $A^*$ 乘入、把 $V\setminus L$ 迹去，便得到上述泛函的近似，误差至多乘上 $A$ 的范数。可在 $\mathcal G$ 侧先补一个固定单位输入，把列算子按这一列补零成方阵。

于是按[先压缩再提升](../energy/product.md#先压缩再提升)，对这批泛函可以用乘积列有限和弱逼近 $J$，和的范数可保持在原算子范数球内再加任意小量。压缩回指定的输入列不增范数。取越来越精确的表和逼近，投影后的向量在 $\mathcal S^{\mathcal G}(L)$ 中弱收敛，得 (1)。此证明没有用 $B$ 上读数将 $\mathcal K_{\rm loc}$ 送入自身。

## 单向距离

设 $W=X\sqcup L,\ X=F\sqcup A$，$S=W'\setminus W$。所有区域按格点不交划分，和上面的列标号 $\mathcal G$ 分开。对真空 $\omega$ 在 $F S$ 上的边缘作通道
$\mathcal R:F\to FA$，记
$$
         \tau=(\mathcal R\otimes\mathrm{id}_S)\omega_{FS},
       \qquad
         d_M=\operatorname{Tr}(\tau-M\omega_{XS})_+ ,
                \qquad M\ge1 .
$$
通道取正规保迹完全正，可以随格距改变。按[真空恢复](../equality/oriented.md#仅在真空上恢复)取 $J_1$，把原 $A$ 整体保存为环境的一部分，用 $\mathcal R$ 的扩张在 $F$ 上产生新 $FA$。取辅助 $\mathcal G$ 包住全部环境。这给一份 $X$ 上的真实列等距，$J_1\Omega$ 在 $XS$ 上的边缘就是 $\tau$。有
$$
  \boxed{\quad
        \operatorname{dist}([J_1]\Omega,\mathcal S^{\mathcal G}(L))
                \le \inf_{M<\infty}
                       \left(\lim_{\mathscr U}d_M\right)^{1/2}.
        \quad}                                                       \tag{2}
$$

确实 $\tau\le M\omega_{XS}+(\tau-M\omega_{XS})_+$。按[带代价的纯化 (8)–(9)](paid.md#带代价的边缘与纯化)，有支在 $L\cup B$ 的列 $J_2$ 满足
$$
              \|J_2\|\le\sqrt M,\qquad
              \|J_1\Omega-J_2\Omega\|\le\sqrt{d_M}.
$$
$J_2$ 可以作用于整个无穷补因子。固定 $M$ 后取超积，再用 (1) 的投影，因 $[J_1]\Omega$ 已被该投影固定，即得 (2)。

还有一个等价的读法。固定几何和通道，让 $M$ 趋于无穷，则 (2) 右边为零当且仅当对 $XS$ 上的每一列正收缩 $Z$ 都有
$$
         \lim_{\mathscr U}\omega(Z)=0
                \quad\Longrightarrow\quad
         \lim_{\mathscr U}\operatorname{Tr} Z\tau=0 .                \tag{3}
$$
必要性用 $\operatorname{Tr}Z\tau\le M\omega(Z)+d_M$。反向若所有整数 $M$ 的上限同有正下界，在各格距选一个沿超滤趋于无穷的 $M_R$ 仍保留一半下界，取 $\tau-M_R\omega_{XS}$ 的正谱投影即可。这一方向要求恢复后的态不在真空的小概率事件上集中。只给真空对恢复态的支配并不够。

例如若 $D(\tau\Vert\omega_{XS})$ 有统一上界，(3) 成立。对 $Z,1-Z$ 作二元测量，记 $q=\operatorname{Tr} Z\tau$ 与 $r=\omega(Z)$，相对熵数据处理给 $q\log(1/r)\le D(\tau\Vert\omega_{XS})+\log 2$。即使此上界很大，只要固定几何后对格距一致便可。

## 删去角区

令 $T$ 为 $\mathcal K_{\rm loc}$ 上的有界算子。记 $\mathcal N(G)$ 为支在 $G$ 的所有一致有界算子列压缩到 $\mathcal K_{\rm loc}$ 后的共同对易代数。沿用[物理能带的共同实现](../equality/physical.md#回到共同实现)。若
$$
       T\in\mathcal N(Q^c)\cap\mathcal N(U),\quad
       W\subset U,\quad Q\cap W\subset X,\quad
       D\cap Q\subset A,\quad F\cap D=\varnothing ,
$$
其中 $U$ 为固定有界区域，且对每一精度可选择几何和通道使 (2) 右端任意小，则
$$
                              T\in\mathcal N(D).                     \tag{4}
$$
无须限制 $D$ 的远端支持。在同一条超滤上可反复应用 (4)。

为明确量词，$[J_1]$ 对 $D$ 上的算子 $Y$ 有严格关系
$[J_1][Y]=[Y'][J_1]$，$Y'$ 只用 $Q^c$ 和输出辅助。取[紧物理支撑且保持循环空间的制备](../equality/physical.md#保持同一循环空间的局部制备) $v=[Y_v]\Omega$，制备支撑远离 $U$，对所有几何固定。

由 $[Y_v]$ 保持 $\mathcal K_{\rm loc}$ 且与 $[J_1]$ 及所有 $[C]$ 对易，(2) 乘 $\sup_R\|Y_v\|$ 后控制 $[J_1]v$ 到同一空间的距离。对另一制备 $w$ 相同。在这两份逼近的有限和中，对全部 $[C]$ 右端向量及 $v,w$ 同时取 $T,T^*$ 在 $Q,U^c$ 两处的真实代表 $T_1,T_2$ 和伴随，范数至多 $2\|T\|$。两份都与 $L$ 上的列严格交换，故在这些有限和上有同一作用。又 $T_2$ 与 $J_1$ 交换，所以 $[T_1]^*[J_1]v$ 与 $[J_1] T^*v$ 的距离、$[T_1][J_1]w$ 与 $[J_1]Tw$ 的距离均可任意小。把 $J_1$ 插入待比较的两个内积，交换 $Y'$ 和 $T_1$，用制备的稠密性，即得 (4)。

因此尤其可只要求 $I_\omega(A:S\mid F)$ 在上述几何中趋于零，按[恢复定理及其有限秩适用性](../energy/remove.md#外部试验的删除)取通道，在 (2) 中用 $M=1$。不再测试 $S$ 之外的额外无穷余因子。若直接用 (3)，也无须要求条件互信息消失。
