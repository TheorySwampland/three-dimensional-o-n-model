# 盘外制备给出激发态的信息连续性

**研究推导，待复核。** 采用三维自由 XY 任一伸缩不动磁聚点的完整物理网。以下 $J$ 取两种量之一，未归一向量或正迹类上均乘回总质量。

* $J=R_E$ 为开片 $E$ 上相对于真空的相对熵。
* $J=\delta_U(A:B)$ 为给定 $U$ 后两端的条件信息，$A,B$ 正离，包含 $U$ 为空的普通互信息。先取一张[正规横截表](../membrane/pinch.md#结论)。

所有涉及片的并严格在同一真球帽 $M$ 内。在将它送到单位盘的固定坐标中，条件表的横截宽度为 $w$ 时置 $L=w^{-2}$，相对熵时取 $L=1$。允许以[拥挤横截](../membrane/crowd.md)或[短基管](../membrane/sector.md)给出的相应 $L$ 代替。以下常数适用于每一份固定几何及其具相同余量的紧集。

## 结论

设 $\|\psi\|=x\le1$，每一整数 $k\ge1$ 都有
$$
       Y_k\in M',\quad \|Y_k\|\le e^{C_0 k},\qquad
                       \|\psi-Y_k\Omega\|\le B/k,\quad B\ge1 .
$$
写 $\Omega$ 为真空。则
$$
       \boxed{\qquad J(\psi)\le C [Lx^2+ B x].\qquad}              \tag{1}
$$
常数可依赖 $C_0$。对 $\|\psi\|,\|\phi\|\le1$ 均满足上述条件，$z=\|\psi-\phi\|\le1/4$，有
$$
       \boxed{\qquad
          |J(\psi)-J(\phi)|\le C (L+B)\sqrt z .
                        \qquad}                                    \tag{2}
$$
只用普通向量距离，不要求高能量尾在任一预先给定的高阶图中一致。

## 几何级数的分解

两种 $J$ 都有如下制备估计，
$$
        J(Y\Omega)\le C p\,[ L+\log(\|Y\|^2/p)],
                    \qquad p=\|Y\Omega\|^2,\quad Y\in M'.          \tag{3}
$$
相对熵用作用在 $M$ 上的态被 $\|Y\|^2$ 倍真空支配，条件信息用[带数和对数相加 (8)](../membrane/pinch.md#让分片数与概率对数相加)。当使用短基管时由[两翼之间 (3)](../membrane/sector.md#两段弧之间的辅助切缝)得到。

取 $k_0=\lceil B/x\rceil,\ k_j=2^j k_0$，$x=0$ 时无须证明。记 $v_0=Y_{k_0}\Omega$，
$v_j=(Y_{k_j}-Y_{k_{j-1}})\Omega$ 对 $j\ge1$。则
$$
       \psi=\sum_j v_j,\qquad
         p_j=\|v_j\|^2\le C x^2 2^{-2j},
                 \qquad
        J(v_j)\le C p_j[L+k_j+\log_+(1/p_j)] .
$$
用[两次混合 (5)](../selection/energy.md#带标号的两次混合)，取
$q_j=a_j=(1-2^{-1/2})2^{-j/2}$。于是
$$
       J(\psi)\le C\sum_{j\ge0}
             2^{j/2}p_j[L+k_j+\log_+(1/p_j)+j+1].
$$
这里不能取 $q_j$ 正比于 $2^{-j}$，因为 $k_j$ 项须再留正幂。用 $p\log_+(1/p)\le C\sqrt p$，上式至多 $C[x^2(L+k_0)+x]$，证得 (1)。

## 一张表上的两份态

对两向量 $u,v$，$J(|u\rangle\langle u|+|v\rangle\langle v|)$ 与 $J(u)+J(v)$ 的绝对差由两质量的标号熵上盖。对条件信息，这是两份有无条件下的标号信息之差。传到物理网时，固定测量端、恢复给定后，再在三份状态上用共同的两端细化，见[同时实现](../cofinal/effect.md#同时实现有限张状态表)。在本页用到时所有右侧量都已有限，混合后的有限性由[两次混合 (3)](../selection/energy.md#带标号的两次混合)保证。

取 $w=\psi-\phi,\ t=\sqrt z>0$，用
$$
  |\psi\rangle\langle\psi|+|y\rangle\langle y|
      =(1+t)|\phi\rangle\langle\phi|
                          +(1+t^{-1})|w\rangle\langle w|,
                  \qquad y=\sqrt t\,\phi-t^{-1/2}w .
$$
两种标号费均为 $O(t\log(e/t))$。$w$ 的制备常数至多 $2B,C_0+\log 2$，故
$$
     J(w)\le C(L z^2+Bz),\qquad
     J(y)\le 2t J(\phi)+\frac 2t J(w)+O(t).
$$
后式用[两向量之和 (5)](../selection/energy.md#带标号的两次混合)，两个权重均取 $1/2$。为避免 $t\log(1/t)$ 的损失，可将第一次分解的标号费改用共同混合态的谱熵。事实上两向量组成的纯态标号与全空间的互信息至多为该混合态的谱熵再乘其总质量，有限读数不增。混合态在第二次分解中除首项外的迹至多 $(1+t^{-1})z^2=O(t^3)$，秩至多二，故两份标号费均为 $O(t^3\log(e/t))$。代入即得 (2)。

在比较归一态时，(2) 的 $z$ 还可换成它们在 $M$ 上的态范数距离的平方根。确实[共同纯化的酉选择](../action/recovery.md#输入及两类结论)允许用 $M'$ 上的一只酉 $U$ 使 $\|\psi-U\phi\|$ 至多为此平方根加任意小量。也可先取对易子收缩的极大重叠，再以酉的凸包和实部得到同一上确界。$U Y_k$ 保持制备常数，所有 $J$ 不变。这一步只要求 $M$ 包住所有测量片。

## 略弱的制备

更一般地，令 $1\le a<2$，将 $\|Y_k\|\le e^{C_0 k}$ 换成 $e^{C_0 k^a}$，误差仍为 $B/k$。则
$$
 \begin{aligned}
          J(\psi)&\le C_a[Lx^2+B^a x^{2-a}],\\
      |J(\psi)-J(\phi)|&\le C_a(L+B^a)\,z^{1-a/2}.
 \end{aligned}                                                       \tag{3a}
$$
确实在 (1) 的证明中将 $k_j$ 计费改成 $k_j^a$，混合权改成正比于 $2^{-(2-a)j/2}$，仍可求和。再在 (2) 中用 $t=z^{1-a/2}$，则 $z^{2-a}/t=t$，其余项同样受控。仅对一份有限起点以后的 $k$ 有制备时，可用零算子补足，只须将起点乘 $\|\psi\|$ 一并计入 $B$。

## 实际光滑逼近

令 $\xi=\xi_T$，$\xi_\delta$ 为[相对模二次矩 (2)](variance.md#以对易子作准备)末段的径向时间实窗平均。在球面任一固定有隙圆线表上，若片的总并是真子片，则
$$
 \boxed{\quad
     J(\xi_\delta)\to J(\xi),\qquad
     J(\xi_\delta-\xi_{\delta'})\to0
                       \quad(\delta,\delta'\downarrow0).
           \quad}                                                    \tag{4}
$$
这是因为在一只略大真球帽上的制备可同时用于所有 $\xi_\delta$。总并有补片内盘时取此盘再缩小后的补侧为外包，故允许环和分离的多片。一般正距两端按[精确有限重分割](../selection/edge.md#正距两处改动的换元)，每个有限项可取一般位置的直横截。需要一整份紧集时可在每张图附近事先选好稳定分割及正横截余量，必要时调整其余圆弧接点投影，最后用有限覆盖。固定正角的[球面整圈 (1)](equator.md#球面整圈)满足这个要求。在统一余量的情形，还可由 (1)、(2) 和[能量及制备量 (3)](variance.md#改变半径与取补)取
$$
            J(\xi)\le C(1+T^2),\qquad
      |J(\xi_\delta)-J(\xi)|
                           \le C(1+T^2)^{3/2}\sqrt\delta .
$$
这里 $\|\xi_\delta-\xi\|\le\delta\|D\xi\|$。条件信息已在完整物理网读取。
