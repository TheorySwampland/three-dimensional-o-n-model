# 被动行和的矩和两端必须有的集中

研究推导，待复核。沿用[同表响应](pressure.md)的同阶序列、平均 $\mathcal E$ 和[自环](diagonal.md)的 $g,C,c$。记
$$
   K_{ij}(n)=d^{-1}\mathbb E_{G,n}(g_i\cdot g_j),
            \qquad s_i=(h/c)\sum_j K_{ij},\qquad
   G_{ij}=\langle Y_i Y_j\rangle ,\qquad \chi=M/h\asymp u^{-6}.
$$
前一个矩阵非负定且逐项非负，后者由高斯配对和 $C_{ij}\ge0$ 得到。两者所在的概率空间不同。本文的 $G$ 是原图横向核，$\mathbb E_{G,n}$ 中的下标 $G$ 仍只表示高斯平均。

## 用二次谐波改权

令 $d\mathcal Q=A_i\,d\mathcal E/(\mathcal E A_i)$，$d\mathcal P=s_i\,d\mathcal Q/(\mathcal Q s_i)$。位置 $i$ 固定。则
$$
 \boxed{\begin{aligned}
   \mathcal E A_i&\asymp M^2,\qquad \mathcal Q s_i\asymp M,\\
   \mathcal E[A_i s_i^q]&\gtrsim_q
                 u^{12+3q}=M^{2+q-2(q-1)/5} \qquad (q>1),\\
   D(\mathcal P\Vert\mathcal Q)&\gtrsim \log(1/u).
 \end{aligned}}                                                      \tag{1}
$$
这里 $D(\mathcal P\Vert\mathcal Q)$ 是相对熵。尤其不必把行和 $s_i$ 的全部高阶矩控制到通常均值的相应幂，只要将 (1) 第二行在某个 $q>1$ 改为小量上界，就能排除原幂同阶。

取[同表估计 (1)](pressure.md#在同一张表上)中一个给定了全部固定常数的保留事件，指示记为 $I_i$，在带标记下概率至少一半。各位置平移使用同一事件。由 $m_i U_i\asymp u^5$，$A_i\asymp u^4$，有
$$
         \mathcal E I_i\le C u^8,\qquad
         \mathcal E(s_i I_i)\asymp u^{11},\qquad
         \mathcal E(s_i A_i I_i)\asymp u^{15}.                       \tag{2}
$$
由[带被动读数的矩 (4)](diagonal.md#同一张表的两个读数)及原图同号对数凹，$M^3\gtrsim\langle z_i^3\rangle\gtrsim u^{15}$，故 $\mathcal E A_i=\langle z_i^2\rangle\asymp M^2$。于是 $\mathcal Q I_i\lesssim u^2$ 而 $\mathcal P I_i\gtrsim1$。用 Hölder 和二值事件的相对熵下界即得 (1)。

## 被动核的加权上界

任意 $i,j$ 有
$$
     \boxed{\begin{aligned}
       \mathcal E[K_{ij} I_i]&\le C u^6 G_{ij},\\
       \mathcal E[K_{ij} I_i I_j]&\le
                             C u^2 G_{ij}(G_{ij}+M^2).
     \end{aligned}}                                                   \tag{3}
$$
为证此，记 $Q_\pm=\langle z_i^2 z_j^{\pm[2]}\rangle_n$，约定 $z_j^{+[2]}=z_j^2$，$z_j^{-[2]}=\bar z_j^2$。给定活动半径，双角 Gram 给
$$
      \langle z_i^2\rangle_a\langle z_j^2\rangle_a
             \le \sqrt{\langle z_i^2 z_j^2\rangle_a
                                  \langle z_i^2 \bar z_j^2\rangle_a}.
$$
乘回半径时两种荷表均保留四次长度，同点也如此。两份单点谐波随半径不减，由 FKG 及 Cauchy 得 $A_i A_j\le\sqrt{Q_+ Q_-}$。

对任意只看活动块的多项式 $P$，先在固定 $t$ 下求和 $n$，再做高斯积分，有
$$
  \mathbb E_t[K_{ij}\langle P\rangle_n]
      = C_{ij}\langle P\rangle+
              \sum_{x,y} C_{ix} C_{jy}
                             \langle Z_x Z_y P\rangle .             \tag{4}
$$
这里 $Z$ 是正交补的一轴。确实各点的 $B_n(g)$ 还原 $g$ 与正交补的线性作用。给定真实自旋后，$g$ 的均值为 $C$ 乘相应分量，协方差仍是 $C$，所求恒等式即得。特别 $\mathbb E_t K=C+C G C$。

把 (4) 用于 $z_i^2,z_i^2z_j^2,z_i^2\bar z_j^2$，分别给出
$$
      \mathcal E[K_{ij} A_i]\le C_0 M^2 G_{ij},\quad
      \mathcal E[K_{ij} Q_+]\le C_0 M^4 G_{ij},\quad
      \mathcal E[K_{ij} Q_-]\le C_0 G_{ij}(G_{ij}+M^2)^2 .           \tag{5}
$$
说明指定跨线的使用。$Z_x,Z_y$ 必互接，因为与活动荷和真实场均正交。在 $x\ne i$ 时把 $x$ 的标记沿一条近邻边延至 $i$，在 $y\ne j$ 同理。这给出一条指定的 $i,j$ 跨线，代价至多为最终图上四处普通度数的固定多项式乘常数。具体把外腿改为该键的一端，新键另一端在目标点多付一次配对分母；已有键副本可选编号的因子也至多是局部度数，按指定跨线从端头回读可识别新添的第一步和末步。局部度数代价可以用[指定跨线数 (3)](../pressure/interval.md#指定跨线数)的局部放大法吸收。放宽外腿标签的具体配对，仅保留跨线总数，前两种情况各一条，末种一至三条。所用上界正是 (5) 的三种幂。若 $i,j$ 同点或相邻，$G_{ij}$ 有统一正下界，可直接用 (4) 及 $|Z_x Z_y|\le1$，先固定两块半径，活动角读数都非负，$Q_-$ 用一上界即可。

在 (5) 首式用 $A_i\gtrsim u^4 I_i$ 得到 (3) 第一式。在后两式用 Cauchy 和 $A_i A_j\le\sqrt{Q_+ Q_-}$ 得第二式。

## 不同位置的下界

对任意确定的位移集合 $D$，
$$
       \mathcal E\left[I_i\frac h c
                         \sum_{j:j-i\in D}K_{ij}\right]
          \le C u^{11}\frac{\sum_{j:j-i\in D}G_{ij}}{\chi}.         \tag{6}
$$
这是 (3) 的直接求和。特别，若 (6) 右端为 $o(u^{11})$，(1) 的行和矩下界仍可只取 $D$ 以外的被动核。这个结论不需要假定正场核在压力尺度上紧。

两端同时满足事件时有
$$
     \boxed{\quad
             \sum_j \mathcal E[K_{ij} I_i I_j]\gtrsim u^6.
             \quad}                                                  \tag{7}
$$
事实上对指标表 $I$、全一表和随机半正定矩阵 $K$ 使用 Cauchy，得到
$$
      (V\mathcal E s_i I_i)^2
           \le \mathcal E[I^\mathsf T K I]\,
                 \mathcal E[(h/c)^2\mathbf1^\mathsf T K\mathbf1].
$$
末个期望由 (4) 是 $V(h^2\chi+O(h^2))$，代入 (2) 给出 (7)。还可删掉任意 $O(u^{-2+\eta})$ 个确定位移，$\eta>0$ 固定。因为 (4) 的高斯构造在不取 $P$ 时给出 $g$ 的实际边缘是有界均值和固定协方差的高斯混合。故 $K_{ij}$ 在 $\mathcal E$ 下的任意固定阶矩有统一上界，由 Hölder 和 $\mathcal E I_i\le C u^8$ 即可。

这组估计仍留出较远的贡献。特别在 $G_{ij}\lesssim M^2$ 的区域，(3) 求和仍允许 $O(u^2 M^2\chi)=O(u^6)$，和 (7) 相容。
