# 小孔在磁空间以外的热范数和同层配对

**研究推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$，固定任一方差单位磁聚点与相应格距超滤。沿用[整个物理空间的两孔坐标](../armmotion/product.md)，$\mathcal K_0$ 为物理真空生成空间，$p$ 为磁投影，$H$ 为物理能量，$\omega$ 为真空态。记 $P_s=e^{-sH}$。使用[双切口的中央稀有质量](../density/hole.md)、[任意量子切口](../surplus/plate.md)和[小接线幂](../smoothing/pin.md)，写
$$
                           q=4\gamma>2 .
$$
不要求[单色接线紧性](../clock/shell.md#真图中的一项尾)。取三维欧氏时间零面内边长 $r$ 的一只方片 $D$，所有控制角也放在其中。$T$ 为这里任一列量子收缩在 $\mathcal K_0$ 的压缩。不要求自伴、正性或秩上界，伴随同样适用。

## 三个结论

第一，对每个 $s>0$，
$$
 \boxed{\quad
        \|(1-p)P_s T\Omega\|+\|(1-p)P_s T^*\Omega\|
                    \le C\min(1,(r/s)^q).
       \quad}                                                       \tag{1}
$$

第二，用[全局群](../comparison/symmetry.md#平行平移自动对易)的任一成员 $U$，写 $\alpha=\operatorname{Ad}U$。设物理收缩 $Y$ 与 $D$ 间有实时间交换区间 $(-a,a)$，即 $T$ 和 $\alpha(T)$ 的该段实时间像都与 $Y$ 交换。特别可取支撑在与 $D$ 空间距离大于 $a$ 的外部代数中的任意收缩。则
$$
 \boxed{\qquad
           |\omega((T-\alpha(T))Y)|
                    \le C\min(1,(r/a)^q).
       \qquad}                                                      \tag{2}
$$
若 $Y$ 本身也来自边长 $r'$ 的一枚上述量子收缩，则右端还可乘 $\min(1,(r'/a)^q)$。所以[两孔相位差 (1)](phase.md#非平凡作用必给一枚严格正的相位差)在等大两孔时至多 $C(r/a)^{8\gamma}$。只在一孔缩小时也保留严格超过二的幂。

第三，若要求同一个 $Y$ 与所有这些小孔都留有同一实时间交换区间，并且小孔边长 $r_i\le\delta\le a$，有
$$
       \sum_i|\omega((T_i-\alpha(T_i))Y)|
              \le C a^{-q}\delta^{q-2}\sum_i r_i^2 .                \tag{3}
$$
可把各项 $Y$ 分别换成任意符合相同条件的收缩。也可对 $U$ 作平均，在 (2)、(3) 中把 $\alpha(T)$ 换成群平均。最后一条只是数值求和。相邻小孔的算子乘积不能直接把其余因子当成有固定实时间空档的 $Y$。

## 从中央稀有事件到热范数

令 $A_n$ 为真实一格热转移，$s_n=\lfloor ns\rfloor$。以 $T_n$ 记原格实现，$\Omega_n$ 为真实真空。令 $E_n$ 为时间零整面上的任意真角事件。置
$$
                  u_n=A_n^{s_n}T_n\Omega_n.
$$
平方 $\|1_{E_n}u_n\|^2$ 是在 $-s_n,s_n$ 两侧插入 $T_n^*,T_n$ 后的中央事件质量。由[双切口比较](../density/hole.md)及[任意切口 (2)](../surplus/plate.md#各一只方片)，在 $s/r$ 充分大时有
$$
       \|1_{E_n} u_n\|^2
          \le C \Pr(E_n)^{1/2}+C(r/s)^{8\gamma}                   \tag{4}
$$
于一切充分大 $n$。要点在于先在两处各自删出小内盒，对内盒中的逐点非负核使用[切口归一 (3)](../clock/shell.md#切口的两份配分)，一般量子收缩则用[真壁上的迹类读数](../twoleg/matrix.md#真壁上的迹类读数)。双删图复原任一盒后，中央事件由单侧 Cauchy 控制。于是损失来自两处[实际号转移](../density/balance.md)都失败，在两座互离大盒里各有 $4\gamma$。这里 $E_n$ 可以涉及全平面上任意混号图样。

说明磁空间以外的单位向量为何都能用这样的事件测试。另取任意一对固定正则孔，按[乘积坐标 (1)](../armmotion/product.md#坐标)写
$$
       q_n=p_n(dz)\,p_n(dx\mid z)\,p_n(dy\mid z),\qquad
       k_n=dp_n/dq_n,\qquad J_n f=\sqrt{k_n}\,f.
$$
这一段的 $q_n$ 是实测角的条件积，与幂次 $q$ 无关。换图后 $J\mathcal K_0=L^2(q_\infty)$，$Jp\mathcal K_0=1_{\{k>0\}} L^2(q_\infty)$，且 $[\sqrt{k_n}]$ 强代表 $\sqrt k$。对任一 $\xi\in(1-p)\mathcal K_0$ 的单位向量及超积代表 $\xi_n$，给定 $\eta>0$ 取
$$
                             E_n=\{k_n<\eta\}.
$$
有 $\Pr(E_n)\le\eta$ 和 $\lim_{\mathscr U}\|1_{E_n^c}\xi_n\|=0$。确实用在零点为零而在 $[\sqrt\eta,\infty)$ 为一的有界 Lipschitz 函数作用于 $\sqrt{k_n}$。它乘 $[J_n\xi_n]$ 后为零，先在有界的两侧乘积上由强代表传递，再按二阶稠密性即可。

由[原热步的相容性](../action/regular.md#单次压缩)和[真空生成空间](../armmotion/physical.md#两种读数)，$P_sT\Omega$ 对 $\xi$ 的配对由 $u_n$ 给出。也可直接把自伴热步移到 $\xi$ 一侧，它在物理空间上的作用是原格热步的强代表。对上述 $E_n$ 用 (4)，令 $\eta\downarrow0$ 后得到
$$
              |\langle\xi,P_sT\Omega\rangle|\le C(r/s)^{4\gamma}.
$$
交换 $T,T^*$，其余 $s/r$ 用收缩，得 (1)。证明只在热步之后测试稀有质量，没有假定未加热时代表逐点有界。由[物理压缩的实现](../equality/physical.md#物理空间)，若给定的是 $\mathcal R(D)$ 中的单位球元，可在略大方片内对给定有限向量表取范数至多二的格点实现。对每份固定物理向量作弱逼近、用下半连续性传 (1)，故亦可直接取物理收缩。

## 用实时间空档回到同层

由[群与楔](../armmotion/boost.md#群与楔)，$U$ 与 $H$ 交换，且在磁空间为恒等。令 $B=T-\alpha(T)$，则
$$
     P_s B\Omega=(1-U)(1-p)P_s T\Omega .
$$
伴随同理。取 $\Pi_L=1_{\{H\le L\}}$，由 (1) 在 $s=1/L$ 得
$$
           \|\Pi_L B\Omega\|+\|\Pi_L B^*\Omega\|
                    \le C\min(1,(r L)^q) .                         \tag{5}
$$
$B$ 没有真空分量。用[实时间空档公式 (5)](../equality/phase.md#只要求实时间有一个空档)，
$$
 \omega(BY)=\langle B^*\Omega,h_a(H)Y\Omega\rangle+
                      \langle Y^*\Omega,h_a(H)B\Omega\rangle ,
                 \qquad |h_a(E)|\le C e^{-c(aE)^\beta}
$$
可取固定 $0<\beta<1$。该恒等式只用 $H\ge0$ 和所给实时间对易。分 $aE\le1$ 和 $2^{j-1}<aE\le2^j$ 各带，在 $B$ 一侧用 (5)，另一侧用一，立即得 (2)。外部代数的交换区间由[水平投影与物理网](../armmotion/boost.md#水平投影与物理网)保证。

对第二个同类小孔 $Y$，每项中 $B$ 一侧都与磁空间正交，故另一侧可分别只留 $(1-p)Y\Omega,(1-p)Y^*\Omega$。它们同样满足 (5) 的 $r'$ 版本。两幂的乘积仍可按能带求和。局部相位 $v$ 在第一孔实现 $\alpha$，在远孔对易，故
$$
    \omega(TY)-\langle v\Omega,TY v\Omega\rangle
                      =\omega((T-\alpha^{-1}(T))Y).
$$
这给出所列的两孔界。没有借助未知的局部相位能量。同一论证允许两边各自在固定 $m$ 只小片上取一个联合收缩。用[任意有限组 (4)](../surplus/plate.md#任意有限组和纠缠读数)，将 $r^q$ 换为 $C_m\sum_i r_i^q$。要用 (2) 时仍需整组与另一侧共用的实时间交换区间。

## 仍缺的步骤

(3) 控制远处真空配对的总变化。若把一只大孔逐步切小后要控制整组的任意联合收缩，内部近邻作用没有同一份固定空档，尚不能在此式中逐项替换。固定 $m$ 的联合版本没有给出随 $m$ 一致的常数。
