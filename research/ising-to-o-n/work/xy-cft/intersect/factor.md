# 角帽权的普通时间分解

**研究推导，待复核。** 在[去角四面](../equality/face.md#只在角帽优化权)的空图中，把普通时间 $T$ 取偶数。下文证明单向的乘积上界足以把角帽的同一份近优权分到时间两半。只须控制上界，比较态不必从下方支配任何逐点概率。第二节给出的有限矩阵判据还不需要全空间的逆密度界。

## 两个不同的正锥

在两条时间切口 $0,T/2$ 对虚指标作[两份半权](weight.md#留在真实外部的算子)的展开。角帽与去角面上的虚空间分别为
$$
 C=U\otimes\overline U,\qquad D=V\otimes\overline V.
$$
可在两个时间切口一起采用这一展开，因为合起来的边向量仍为同一 Gram 核的一种实现。额外零空间不改变[去角插入界](../equality/face.md)。记 $k,b\in C\otimes D$ 为内、外振幅，正常数归一化使两向量各有单位范数，置
$$
 P=\operatorname{Tr}_D|k\rangle\langle k|,\qquad
 Q=\operatorname{Tr}_D|b\rangle\langle b|,\qquad
 p=\operatorname{Tr}_{\bar U}P,\quad q=\operatorname{Tr}_{\bar U}Q .
$$
两个空振幅沿时间反射以后都是正矩阵的向量化。例如 $k=|A\rangle\rangle$，其中 $A\ge0$ 在 $U\otimes V$ 上。确实，固定两条时间切口上的实际自旋，积分两个半周期后分别得到同一个向量及共轭，最后对两个切口积分。这里 $A$ 的 Hilbert–Schmidt 范数为一。

若重排为 $(\mathscr R P)_{ik,jl}=P_{ij,kl}$，有
$$
        \mathscr R P\ge |p\rangle\rangle\langle\langle p|,\qquad
        \mathscr R Q\ge |q\rangle\rangle\langle\langle q|.            \tag{1}
$$
确实，对任意矩阵 $Z$，第一式左侧的二次型是
$\operatorname{Tr} A(Z^*\otimes1) A(Z\otimes1)$。对 $A^{1/2}(Z\otimes1)A^{1/2}$ 与 $A$ 用 Hilbert–Schmidt 的 Cauchy 不等式，下界为
$|\operatorname{Tr} A^2(Z\otimes1)|^2=|\operatorname{Tr}pZ|^2$。
这是重排后的正锥比较，与通常的 $P\ge0$ 需分开使用。

## 一对有限矩阵

对正密度取 $F(P,Q)=\|\sqrt P\sqrt Q\|_1$。给定任意正可逆 $h$ 在 $U$ 上，置
$$
 H=h\otimes\bar h,\qquad P'=H^{1/2}P H^{1/2},\quad
 Q'=H^{-1/2}Q H^{-1/2},
 \qquad p'=h^{1/2}p h^{1/2},\quad q'=h^{-1/2}q h^{-1/2}.
$$
$F(P',Q')=F(P,Q)$，例如取极分解，或用 $P'Q'$ 与 $PQ$ 相似。设有 $a,b_0>0$ 在 $U$ 上，使
$$
               P'\le a\otimes\bar a,\qquad Q'\le b_0\otimes\bar b_0.
$$
则有
$$
 \boxed{\quad F(P,Q)\ge
       \left|\operatorname{Tr}
                 p' q' b_0^{-1/2}a^{-1/2}\right|^2 .\quad}             \tag{2}
$$
为证，写 $L=a\otimes\bar a$、$M=b_0\otimes\bar b_0$。$\sqrt{Q'}M^{-1/2}L^{-1/2}\sqrt{P'}$ 是收缩，故迹范数对偶给
$$
           F(P,Q)\ge
           |\operatorname{Tr} P' Q' M^{-1/2} L^{-1/2}|.
$$
由 (1) 和正重排矩阵的谱分解，$P'=\sum_i A_i\otimes\bar A_i$，且可取 $A_0=p'$。同样 $Q'=\sum_j B_j\otimes\bar B_j$，可取 $B_0=q'$。最后一迹是
$$
            \sum_{i,j}|\operatorname{Tr} A_i B_j b_0^{-1/2} a^{-1/2}|^2.
$$
只保留两个第零项即得 (2)。故在指定的 $h$ 下可直接比较
$\sqrt{\operatorname{Tr}P'\operatorname{Tr}Q'}$
与 (2) 的右侧。比较权 $a,b_0$ 可以随 $h$ 选择。

## 单侧充分条件

若在普通矩阵次序下有
$$
         P\le K_P p\otimes\bar p,\qquad
         Q\le K_Q q\otimes\bar q,                                    \tag{3}
$$
则
$$
 \boxed{\quad
  F(P,Q)\le\inf_{h>0}
       \sqrt{\operatorname{Tr} P(h\otimes\bar h)
             \operatorname{Tr} Q(h^{-1}\otimes\overline{h^{-1}})}
               \le K_P K_Q F(P,Q).
 \quad}                                                               \tag{4}
$$
第一步是[无约束变分](../equality/face.md#只在角帽优化权)。严格正 $p,q$ 时取 $h p h=q$ 的正解，于是 $p'=q'=r$，且 $\operatorname{Tr}r=F(p,q)$。在 (2) 中取 $a=\sqrt{K_P}r$，$b_0=\sqrt{K_Q}r$，得
$$
 F(P,Q)\ge (\operatorname{Tr} r)^2/\sqrt{K_P K_Q}.
$$
又由 (3) 有 $\operatorname{Tr}P'\le K_P(\operatorname{Tr}r)^2$，另一项同理。合并即证。一般有限维中把 $P,Q$ 各与 $\epsilon I/m^2$ 相加，$m=\dim U$。为避免在零谱槽上付 $1/\epsilon$，可直接改用比较矩阵
$p_\epsilon=p+\epsilon I$、$q_\epsilon=q+\epsilon I$，在 (3) 的两份联合密度中分别只加 $\epsilon^2 I$。此时右侧的常数仍可取原值，因为取迹知 $K_P,K_Q\ge1$。应用 (2) 时须注意 (1) 的第零项原为 $p,q$。以下给出能保留第零项的逼近。

将 $P$ 写为 $p\otimes\bar p+L_1$，$\mathscr R L_1\ge0$。用
$$
      P_\epsilon=p_\epsilon\otimes\bar p_\epsilon+L_1
$$
替代 $P$，$Q$ 同样处理。添加的是两个半边正算子的张量积之和，故 $P_\epsilon\ge P$、$P_\epsilon\le K_P p_\epsilon\otimes\bar p_\epsilon$，且 (1) 中有恰当的新第零项。只以这份逼近应用严格正的证明，送 $\epsilon\downarrow0$ 即可。

在可分空间，(3) 若确实成立，可取每个半空间递增有限秩实角落，在两边同时压缩 $P,Q,p,q$。即使压缩后的 $p$ 不是压缩后 $P$ 的边缘，(1) 和 (3) 仍成立。有限维证明中可平衡两项使之相等，将各 $h$ 在补空间补成标量。为避免混合槽的极值代价，可先把 $p,q$ 换成 $p+\epsilon(p+q),q+\epsilon(p+q)$，同步按上段增补 $P,Q$。新比较矩阵彼此在固定倍数内可比，故有限维的 $h$ 及逆有一致界，由 $h p_\epsilon h=q_\epsilon$ 和平方根单调性即得。在共同核上取一，送角落至全空间，遗漏槽由迹类尾控制。最后再送 $\epsilon$ 趋零。

## 用途和限制

若 $\log(K_P K_Q)=o(d)$，由[去角面 (4)](../equality/face.md#只在角帽优化权)即得普通时间已分解的无损权。此时外部任意量子收缩的平方迹由普通时间反射受相同带权空图控制，因为权及逆分别是同一上半操作与其下半共轭的张量积。若 $\log(K_P K_Q)\le C r+o(d)$，其中 $r=\delta d+O(1)$ 为角帽宽度，仍可把 $\delta$ 取得足够小以配合独立于 $\delta$ 的内插入指数率。

(3) 尚未在 XY 证明。它在无穷维中可能因小特征值而过强。实际应用可直接用 (2) 与两项带权空图迹，只在指定权的方向付费。普通时间分解自身也没有证明带权后的内部消去。
