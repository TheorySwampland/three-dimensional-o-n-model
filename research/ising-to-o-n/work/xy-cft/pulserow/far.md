# 去掉整补量子生成中的无穷远因子

**研究推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$，沿任一方差单位的磁场收敛列及一份自由超滤。沿用[整补格形的量子生成](../cofinal/exterior.md)的记号。特别 $b(Y)$ 表真实量子表在物理真空生成空间 $\mathcal K_0$ 上的一次压缩，$\mathcal A_e(V)$ 仅由含在 $V$ 内直径小于 $e$ 的紧内坐标矩形的全部量子压缩生成。以下不要求全格距唯一性、带权压强或磁空间等于物理空间。

设 $Q$ 是有界有限格形的整个补部，$Q\prec V$，$V^c$ 含有开盒，其中 $\prec$ 表示左边作某一正增厚仍在右边内部。若 $Y$ 支在 $Q$ 上，允许逐格用被去掉的有限点集的全对易因子，则
$$
             \boxed{\qquad b(Y)\in\mathcal A_e(V)\qquad(e>0).\qquad} \tag{1}
$$

只须在[整补证明的 (3)](../cofinal/exterior.md#固定分片)中取掉最后一份远端。取其中相同的增厚 $Q\prec A\prec C\prec D\prec E\prec V$，$Z=E\setminus D$，$R=\Pi\setminus E$，都取正则参数。令 $p$ 为真实整面律，
$$
      q=p(dZ)p(dD\mid Z)p(dR\mid Z),\qquad
      m=p(dD\mid Z).
$$
用 $m$ 的条件密度平方根在 $D$ 上作秩一投影 $T_D$，由 $Z$ 控制。目标是 $b(T_D)\in\mathcal A_e(V)$。关键是远端角只充当控制，量子操作留在有界的环带。

## 固定半径时只用有界量子支撑

写 $Q_L=[-L,L]^2$，取充分大的 $L$ 及 $2L<L'<3L$，分解为
$$
 \begin{aligned}
   B&=D\cap Q_L,& F&=\Pi\setminus Q_L,\\
   J&=Z\cup(F\cap Q_{L'}),& Y_\infty&=\Pi\setminus Q_{L'}.
 \end{aligned}
$$
在 $B$ 上比较
$$
   m_B=p(dB\mid Z,F),\qquad m_0=p(dB\mid J),\qquad
   k=\frac{dm_B}{dm_0}.
$$
两者都对有限格角底测度有正密度，分别用密度平方根作秩一投影 $T_B,T_0$。因为 $B\cup J=E\cap Q_{L'}$ 有界，[有界格形的量子生成](../cofinal/exterior.md#保留无穷远的一份因子)已给出 $b(T_0)\in\mathcal A_e(V)$。

取 $J,B\cup J,J\cup Y_\infty$ 的投影正则。$B$ 和 $Y_\infty$ 在外方环两侧，未读的 $R$ 在内孔。以整个 $Q_L$ 为[距离带](../cofinal/collar.md#一端有界的面角振幅)的起点，取中间带的面投影严格在 $Q_{L'}\setminus Q_L$，最后把内端限制到 $B$。由该处 (1)–(3) 及[条件密度的磁性](../cofinal/reset.md#分离两侧条件密度的磁性)，有
$$
         E_p\log k=I(B:Y_\infty\mid J)\le C_{L,L'},\qquad
         a_M=\min(\sqrt{k},M)\ \text{是有界磁函数}.
$$
这里 $k$ 用 $E$ 的边缘计算，未读取 $R$。正则条件可按[单调投影参数](../cofinal/shape.md#投影不增加物理支撑)选择。具体地，扩大 $E$、缩小 $D$、增大 $L'$、减小 $L$ 时，$J$ 以正余量扩大，$B\cup J=E\cap Q_{L'}$ 和 $J\cup Y_\infty=Z\cup F$ 也一样。故对几乎每对增厚参数，可取满足要求的 $L\to\infty,L'\in(2L,3L)$，同原证明的正则条件取交即可。

由[漏片乘子分解](../cofinal/shape.md#外部或有孔部分的局部磁乘子)及[共同漏片的约化](../cofinal/open.md#一个共同的小开盒)，$a_M$ 约化 $\mathcal K_0$ 且
$$
                b(a_MT_0a_M)=b(a_M)b(T_0)b(a_M)\in\mathcal A_e(V).
$$
在给定 $Z,F$ 后，$a_M\sqrt{m_0}$ 被 $\sqrt{m_B}$ 逐点上盖。因此 $a_MT_0a_M$ 是正收缩。两份秩一投影的差在每一纤维上的算子范数至多为 $2\|a_M\sqrt{m_0}-\sqrt{m_B}\|_2$，故
$$
   \|(a_MT_0a_M-T_B)\Omega\|^2
       \le 4p(k>M^2)
       \le 4(C_{L,L'}+1/e_{\rm nat})/\log M^2,\qquad M>1.
$$
最后用 $x\log x\ge-1/e_{\rm nat}$，$e_{\rm nat}$ 是自然对数的底。这一步先固定 $L,L'$，后送 $M$。所有算子同漏一个 $O\Subset V^c$，由[开盒真空分离](../cofinal/open.md#一个共同的小开盒)即得 $b(T_B)\in\mathcal A_e(V)$。

## 送半径到无穷

在 $L^2(q)$ 表示中，$T_D$ 是给定 $Z,R$ 的条件平均，$T_B$ 是给定 $F,Z,R$ 的条件平均。确实 $q(dB\mid F,Z,R)=p(dB\mid F,Z)$。$L^2(q)$ 中的真空为 $\sqrt{dp/dq}$，由[整补振幅 (2)](../cofinal/exterior.md#参考密度和半径)可任意准确地逼近为有限和
$$
                         \sum_i f_i(D,Z)g_i(R,Z)
$$
且各因子有界，在真律下为磁函数。对每项只须证明
$$
                \|(Q_{Z\cup F}-Q_Z) f_i\|_{L^2(p)}\to0
                             \qquad(L\to\infty),                    \tag{2}
$$
因为 $q$ 与 $p$ 在 $D,Z$ 上有相同边缘，$g_i$ 可移到平均以外。

先按[磁向量的大盒截断 (3)](../cofinal/shape.md#投影不增加物理支撑)，将 $f_i$ 在二阶逼近为固定有界方片中的一致有界角函数，用真角条件平均即可。对这一固定方片，用[条件远端 (1)](../fixed/relay.md#有条件的远端)，已知表取 $Z$，补读 $F$，得到一阶误差随 $L$ 趋零。由上确界有界得到二阶结论。最后移去逼近得 (2)。故
$$
              \lim_{L\to\infty}\lim_{\mathscr U}
                         \|(T_B-T_D)\Omega\|=0.
$$
再用同一开盒的真空分离，$b(T_D)\in\mathcal A_e(V)$。将此代入[深处任意量子收缩的有限秩夹逼](../cofinal/exterior.md#对深处的任意量子收缩)，其中所有乘子也已由小片生成，得 (1)。

整个证明未给 $Y$ 作有界物理支撑截断。截断发生在条件平方根投影的**被更新部分**，固定截断时无界的控制由磁乘子读出。因而无须在无穷远的一圈格点上直接断开真空。
