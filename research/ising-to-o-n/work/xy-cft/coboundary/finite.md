# 逆能量的单格距正时间表

**研究推导，待复核。** 取[固定双锥的逆能量检验](even.md)的同一条三维 XY 磁子列。以下将检验改写为零场原格正时间的有限算式，每张表中的两个读数各自非负。不使用实时间格点动力学或负步转移。时间的多项式逼近沿用[末端分数差分](../modular/lattice.md#有限原格公式)；这里两端都来自同一份局域词，并对伸缩导数作有限长的累加。

## 两个输入词

固定 $O_1=\{(t,z):|t|+|z|<1\}$，用实时间的光滑紧支磁场字母 $\phi(f)$。取形式自伴磁多项式 $P$，每个单项式总次数为偶，且 $\Theta P\Theta=-P$。测试的实虚部可分开，反演奇性可按线性组合取得。令 $\dot P$ 为对每个字母依次替换为
$$
               \phi\big((\Delta-3) f-t\partial_t f-z\cdot\nabla_z f\big)
$$
再求和，常数项的导数为零。这是对整词主动伸缩的一阶导数，故
$$
              u=P\Omega,\qquad v=\dot P\Omega=iD u .
$$
$D$ 取[双锥检验](even.md#逆能量)的自伴约定。两套词共用以下格点替换。

## 正时间表

记格距为 $a$，格点场 $S_a$ 已乘所选磁场单位，按微观整数层 $k$ 与物理切向格点 $z\in a\mathbb Z^2$ 记作 $S_a(k,z)$。对整数 $M\ge2$ 取
$$
  \epsilon=(1+\log M)^{-1},\qquad
       n_a=\lfloor\epsilon/a\rfloor,\qquad J=\lfloor\epsilon^{-3/2}\rfloor .
$$
先固定 $M$ 再送 $a\to0$，只用 $n_a\ge1$ 的格距。置
$$
         b_{M,\tau}(y)=\sum_{\ell=1}^M {M\choose\ell}
              y^\ell(1-y)^{M-\ell}(\ell/M)^{-i\tau/\epsilon}.
$$

对一词 $\phi(f_1)\cdots\phi(f_m)$，设 $t_0=0$，按普通多项式展开
$$
    \prod_{i=1}^m y_i b_{M,t_i-t_{i-1}}(y_i)
                    =\sum_{\mathbf r}c_{\mathbf r}(\mathbf t)
                                                   \prod_i y_i^{r_i}.
$$
每个 $r_i\ge1$。将该词作用于真空的向量换成正欧氏时间的格点变量
$$
     \sum_{\mathbf r}\int c_{\mathbf r}(\mathbf t)
        \prod_{i=1}^m\left[
          a^2\sum_{z\in a\mathbb Z^2} f_i(t_i,z)\cdot
                         S_a\left(n_a\sum_{j\le i}r_j,z\right)
                       \right]\,d\mathbf t.                           \tag{1}
$$
时刻不需按大小排序，次序是给定实时间算子词的次序。积分只涉及各测试在有限个频率处的 Fourier 值。空词取一，线性延拓后用 $U_{a,M},V_{a,M}$ 分别表示 $P,\dot P$ 的替换。

对任一正侧变量 $W$，记 $\vartheta$ 是欧氏时间反射，$\tau_k$ 是向正侧移动 $k$ 层。置
$$
     Q_j(W)=\mathbb E[(\vartheta\bar W)\,\tau_{j n_a}W],
                         \qquad j\ge0 .
$$
由[整层转移](../../ward/flux/transfer.md#格点和转移)，$Q_j(W)$ 是正收缩的整数次幂在同一向量上的二次型。于是以下两项均实非负，
$$
     A_{a,M}=\epsilon\sum_{j=0}^J Q_j(V_{a,M}),\qquad
     B_{a,M}=\frac{Q_0(U_{a,M})-Q_1(U_{a,M})}{\epsilon}.                \tag{2}
$$
尽管各自非负，(1) 的系数有符号且可能很大，不能用单项式的系数绝对和估计 (2) 的外层极限。

## 结论

有
$$
 \boxed{\begin{aligned}
      \lim_{M\to\infty}\lim_{a\to0} A_{a,M}
                    &=\int_0^\infty\langle D u,e^{-sH}D u\rangle\,ds,\\
      \lim_{M\to\infty}\lim_{a\to0} B_{a,M}
                    &=\langle u,Hu\rangle .
 \end{aligned}}                                                       \tag{3}
$$
第一行允许无穷。故对全部上述磁词有
$$
             \liminf_{M\to\infty}\lim_{a\to0}
                          \big(B_{a,M}-A_{a,M}\big)\ge0               \tag{4}
$$
与共形协变等价。也可在左边加入 $c_m Q_0(U_{a,M})$，其中 $m$ 为 $P$ 的最大磁阶、$c_m\ge0$、$c_m=o(m)$。这一步由[双锥充分性](even.md)与[径向必要性](radial.md)得到。未证明原格 (4)。

## 两次极限

固定 $M$ 后，所有磁腿在同侧的时间间隔以及反射两侧最近的间隔都留有固定正距离。由[分离核的格点收敛](../../ward/flux/chart.md)，内极限是同一有限表的连续反射向量计算。确切地，(1) 的词向量为
$$
     \int\prod_{i=1}^m
      \left[e^{-\epsilon H}
         b_{M,t_i-t_{i-1}}(e^{-\epsilon H})\,
                      M\big(f_i(t_i,\cdot)\big)\right]\Omega\,d\mathbf t ,
                                                                        \tag{5}
$$
乘积按词序，$Q_j$ 在两向量之间插 $e^{-j\epsilon H}$。该式的 $M(f)$ 表等时磁迹乘法。

对 $u,v$ 的两份 (5)，误差在 $(1+H)$ 图范数中均为 $O_P(\epsilon)$。先把 $b_{M,\tau}$ 换成 $e^{i\tau H}$。标量上按[二项逼近 (6)](../modular/lattice.md#为什么外层极限存在)，
$$
       \sup_{0<y\le1}\sqrt y\,
          |b_{M,\tau}(y)-y^{-i\tau/\epsilon}|
                       \le C(1+|\tau|/\epsilon)M^{-1/2}.
$$
时间支撑固定。把每段的 $y^{1/2}$ 用于此误差，其余可付相邻磁乘子的[有隙算子范数](power.md#平面反射空间)及最左端的 $1+H$，只损失 $\epsilon$ 的固定负幂。此处即使只用[磁点两端留白](../modular/local.md#两端留白)亦足够。每一步未替换的 $b$ 模至多一。因 $\epsilon^{-1}=1+\log M$，总误差为 $o(\epsilon)$。

换成准确相位后，相位与热因子对易，各 $t_i$ 可各自涂抹，(5) 成为
$$
          e^{-\epsilon H}\phi(f_1)e^{-\epsilon H}\phi(f_2)
                      \cdots e^{-\epsilon H}\phi(f_m)\Omega .
$$
[光滑磁字母的能带界](../modular/local.md#两端留白)使每枚 $\phi(f_i)$ 从足够高阶能量图范数连续到任意预先指定的低阶图范数，热因子在各阶均收缩。用 $\|(1-e^{-\epsilon H})w\|\le\epsilon\|Hw\|$ 逐段去掉热因子，便得所述 $O_P(\epsilon)$。

因此 (2) 第二项先取格距极限后，可用 $u$ 代替其近似向量，因 $(1-e^{-\epsilon H})/\epsilon\le H$；谱定理给 (3) 第二行。第一项把近似向量换成 $v$ 的总误差至多 $C_P\epsilon^2(J+1)=o(1)$。函数 $s\mapsto\langle v,e^{-sH}v\rangle$ 非负、单调不增，故步长 $\epsilon$ 的左和与长度 $(J+1)\epsilon$ 的积分至多相差 $\epsilon\|v\|^2$。该长度趋于无穷，得 (3) 第一行。没有要求格距与 $M$ 在同一速度下趋向极限。
