# 两个环带和条件纯态的尾熵

在[时间零开缝](slit.md)的原图上，以下把需要趋零的两项量子信息再降到原始角度积分。只用有限反射自由盒中平面的平方根向量，测量均取平面自旋本身。没有假设先前固定任意角度后仍有零场的相关不等式。

## 两份分离记录

先考虑任一纯态。在读出一组平面点 $Y$ 后，记结果为 $y$，其余系统的条件态仍纯。取其中互不相交的 $A,B$。在它们之间选择待测量的区域 $C_1,C_2$，并取 $U$ 使

$$
 A\cup C_1\subset U,\qquad U\cap(B\cup C_2)=\varnothing .
$$

$C_1,C_2$ 互不相交并与 $A,B,Y$ 不交。用 $c_1,c_2$ 表示两组秩一测量的经典记录。测量 $C_2$ 时不必先测 $C_1$。记 $S_q(A\mid y,c_1)$ 为两个测量结果固定后 $A$ 的量子熵，右侧含结果时对真实结果积分。则

$$
 \boxed{\quad
 \mathbb E_y I_q(A:B)_y
 \le I(c_1:c_2\mid y)
      +2\mathbb E S_q(A\mid y,c_1)
      +\mathbb E S_q(U\mid y,c_2).
 \quad} \tag{1}
$$

读 $C_1$ 后在左侧保留记录，右侧先出现 $I_q(c_1:B\mid y)$ 和给定记录的 $A:B$ 信息。后一项由 Araki–Lieb 至多为两倍所列第一份纯态熵。再在第一项右侧加入 $C_2$ 的读数，余项为 $I_q(c_1:B\mid y,c_2)$。在先固定 $y,c_2$ 的态中，$c_1$ 是对 $U$ 的测量，$B$ 是其补系统的一部分。即使把右侧扩大到该补系统的全部，经典读数同它的信息至多为它的熵，即 $S_q(U\mid y,c_2)$。这证明 (1)。连续记录的链式公式可由相对熵的经典条件积分或递增有限分割得到。

[Huang，第二版第 19 章](https://hexagonmath.org/2612.02399v2) 的两次读数是先在 $A$ 外读 $C_1$，再读 $A$ 本身。本式在剩下的经典对量子项中向外再选一层，使未钉扎的两个量子熵都来自相互分离区域间的纯态。

## 用经典总变差和单个对角积分估计尾熵

取平面点表的任何划分 $L,M,R$，假设已读 $M$ 上的角度 $m$。设 $p_m(l,r)$ 是给定 $m$ 的真实平面密度，$\Psi_m(l,r)=\sqrt{p_m(l,r)}$。取上半图中的一个分离面 $Z$，使固定 $m$ 和 $Z$ 后，上半振幅在 $l$ 与 $r$ 之间因子化。$Z'$ 是其下半镜像。可取所有阻断上半图中两区路径的截面，有限盒里允许接到空间边面。定义

$$
 \begin{aligned}
 \tau_m &=\|p_m-p_{m,L}\otimes p_{m,R}\|_{\rm TV},\\
 q_m &=\int \sqrt{p(Z=z,Z'=z\mid m)}\,dz,\\
 Q &=\mathbb E_m q_m^2
    =\int\left(\int\sqrt{p(M=m,Z=z,Z'=z)}\,dz\right)^2dm .
 \end{aligned} \tag{2}
$$

总变差取事件差上确界。$Q$ 只需未钉扎的联合密度，分子对连续自旋取密度的对角值。对选定的 $Z,Z'$，增加平面记录 $M$ 不会增大 $Q$，因为把上式展开成两个 $z$ 变量后，在新增记录上用 Cauchy–Schwarz 即可。这个单调性不要求增加后仍有同样的分离几何。

写 $d=\min(1,2\mathbb E_m\tau_m)$，有

$$
 \boxed{\qquad
 \mathbb E_m S_q(L\mid m)\le d\log\frac{e^2 Q}{d^2} .
 \qquad} \tag{3}
$$

$d=0$ 时右端按零计。因而无需 $Q\to1$，甚至允许其发散，只要 $d\to0$ 且 $d\log Q\to0$。

事实上，按[分离面正振幅分解](../../ising-ii/screen.md)，

$$
 \Psi_m(l,r)=\int H_{m,z}(l,r)\,dz,\qquad
 H_{m,z}=\frac{p(l,r,z\mid m)}{\sqrt{p_m(l,r)}}.
$$

每个 $H_{m,z}$ 作为两侧之间的积分核是秩一的。由给定整张平面后的镜像独立，$\|H_{m,z}\|_{\rm HS}^2=p(z,z\mid m)$。所以作为 Hilbert–Schmidt 单位向量的 $\Psi_m$，其 Schmidt 系数的和至多为 $q_m$，特别 $q_m\ge1$。连续自旋时在有限图上这些核正且连续，秩一核的迹范数和 Hilbert–Schmidt 范数相同，积分按迹范数收敛。

记 Schmidt 系数平方的降序列为 $\lambda_j$。同单位乘积向量 $\sqrt{p_{m,L}}\otimes\sqrt{p_{m,R}}$ 的内积至少是 $1-\tau_m$，所以 $e_m=1-\lambda_1\le2\tau_m$。分出第一项，剩余概率用二分之一阶 Rényi 熵上界，得到

$$
 -\sum_j \lambda_j\log\lambda_j
  \le e_m\log(e/e_m)
       +2e_m\log(q_m/\sqrt{e_m})
  = e_m\log(e q_m^2/e_m^2).
$$

令 $d'=\mathbb E_m e_m$。对凹函数 $u\log(v/u)$ 用 Jensen 不等式，把 $e_m\log(q_m^2/e_m)$ 作为一项用 Jensen，另一项仅留 $e_m\log(1/e_m)$，得到 $d'\log(e Q/(d')^2)$。将 $e$ 放宽为 $e^2$ 后，右侧在 $0\le d'\le1$ 不减。由 $d'\le d$ 得 (3)。

同一证明允许把 $d$ 换成真实平均的平方根向量偏离首 Schmidt 态的概率 $d'$，也可用 $\mathbb E_m I_{p_m}(L:R)$ 截至一为上界。后一项由 $\lambda_1\ge\exp[-I_{p_m}(L:R)]$ 得到，这是在 $p_m$ 下对两密度平方根比用 Jensen。

## 对直缝的具体选择

在[开缝公式 (2)](slit.md)中，对两组 $A:B$ 分别使用 (1)。固定 $s$，则每个 $A$ 都在有限长的 $h$ 宽多边线邻域中，离对应的 $B$ 至少 $c s$。取 $h\ll t\ll u\ll s$。在去掉 $Y$ 的平面上，记 $A^v$ 为到 $A$ 距离至多 $v$ 的点，用放大前单位表示。取

$$
 C_1=A^t\setminus A,\qquad U=A^u,\qquad C_2=A^{2u}\setminus A^u.
$$

两个待估的纯态分割为

$$
 (L,M)=(A,Y\cup C_1),\qquad (L,M)=(U,Y\cup C_2),
$$

$R$ 在各自情形都取其余全部点。间隔分别至少为 $t,u$。第一项经典信息 $I(c_1:c_2\mid y)$ 也有 $u-t$ 的正间隔。尺度条件可沿 $h\downarrow0$ 自选 $t,u$，例如 $t=h^{2/3}, u=h^{1/3}$。只要在[开缝所需的平均](slit.md)下，第一项和两份 (3) 右侧都趋零，便能用正宽分离互信息恢复混合熵差。这里 (3) 还可先和几何及尺度一起取平均再用，只须以相同的测度积分 $Q$ 和 $\tau_m$。本判据没有证明这些纯经典小量，尤其大屏幕上的 $Q$ 仍需控制。
