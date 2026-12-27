# 正交场的桥似然与两枚场端

**研究推导，待复核。** 取[有限场比较](collar.md)的有界度零场底图，$N=3,4$，初始平方半径 $a$，$0<a\le1$，固定纵轴 $X$，横平面 $z=Y+\mathrm i Z$，自旋均含实际长度。令 $H\ge0$ 为施于实际坐标的同向场，$\sqrt{a_i}H_i\le B$。任意 $0<q\le a$ 时记
$$
    F_q=\log\langle e^{X_H}\rangle_{q,0},\quad
    K_q(i,v)=\langle z_i\bar z_v\rangle_{q,H},\quad
    U_i^q(v,w)=\langle z_i^2\bar z_v\bar z_w\rangle_{q,H},\quad
    G_q=K_{q}|_{H=0}.
$$
标签 $v,w$ 可为任何非负窗。下文常数允许依赖 $B$ 和度数、入射边强上界。

## 配分变化只用两枚场端

有
$$
   \boxed{\quad q_i|\partial_{q_i} F_q|\le C\frac{U_i^q(H,H)}{q_i}
                      \le C' .\quad}                               \tag{1}
$$
事实上由[同向场两块序](../../center-plane/twoblock.md#两个有序测试)，从零场到 $H$，$X_iX_j$ 的均值不减，$Y_iY_j$ 的均值不增。对 $q_i$ 求导时每条相接键给两图的点积差，故只须估计
$$
    H_i\langle X_i\rangle_{q,H}
       +\sum_j J_{ij}\langle X_iX_j-Y_iY_j\rangle_{q,H} .
$$
仿[两次转动](../rise/pin.md#两次转动)，两种均值分别为 $\langle Z_i Z_H\rangle_{q,H}$ 和 $\langle Y_i Z_j Y_H Z_H\rangle_{q,H}$。第二式先在 $X,Y$ 转动 $Y_iX_j$，再在 $X,Z$ 转动 $Y_i Z_j Y_H$。在 $j=i$ 其值为 $U_i^q(H,H)/8$，不超过 $q_i$。

第一项用 $U_i^q(H,H)$ 在 $Y_H$ 取 $H_iY_i$ 的部分。在 $Z_i Z_H$ 的非负实色和中添 $Y_i^2$ 至少给 $c q_i$。第二项按[实色移步](../slow/variation.md#径向导数)把 $Z_j$ 移到 $i$，连原来的 $J_{ij}$，至多损失 $C/q_i$。具体地，给定全部坐标模长后，横轴符号的 Griffiths 给出一次 $\tanh(J_{ij}|Z_i Z_j|)$，连移动的显式长度至少给 $cJ_{ij} Z_i^2$。在原标签项下，给定实色重数时，插入任一单轴平方至少给 $q_i/(N+d_i)$，$d_i$ 为含标签和场腿的总次数。其均值一致有界，因为再给定模长与各重数奇偶后都是有界参数的 Poisson 条件于奇偶。固定 $Y_H,Z_H$ 的展开位置再求和，得 (1)。

## 改终点的非负超鞅

从 $x$ 到非负窗 $f$ 读零场普通桥 $\mu^a_{x,f}$，按自身质量归一，起点时刻记为零。$q_s$ 是当前余表，位置 $j=I_s$，终时 $T$，$h_s=G_{q_s}(j,f)/q_s(j)$，$d\ell_s=ds/q_s(j)$。同一条路径上，任意非负窗 $v$ 给出非负超鞅
$$
   \boxed{\quad
     L_s(v)=e^{F_{q_s}-F_a}\frac{K_{q_s}(j,v)}{q_s(j)h_s},\qquad
            L_0(v)=K_a(x,v)/G_a(x,f).
          \quad}                                                   \tag{2}
$$
终止后置零。事实上带场横平面桥的未归一质量正为 $K_a(x,v)$，对任意已完成的路径，其相对于同起止零场桥的密度是 $e^{F_{q_T}-F_a}$，见[带场余表](crosspin.md#给普通桥的直接后果)。在一段停留之内切开，前段按[普通链的绝对时间](../traceaxis/active.md#普通链的绝对时间)给出。续路把终窗换到 $v$ 再加入这个权即得 (2)，切口前已终止的新桥不必计入。因而亦可直接对首次过阈的前缀使用极大不等式。

若 $H=H_0+H_1$ 非负分拆，则
$$
    U_j^q(H,H)\le 2U_j^q(H_0,H)+C K_q(j,H_1)^2.                  \tag{3}
$$
只用非负实配对和[空轴两窗的同号荷矩上界](../../../../phase-diagram/work/fieldpower/coefficient.md#结论) $K_2\le K_1^2$。右边第二项用 (2)，第一项由下节按同号三荷计。

## 把两枚场端接回前臂

以下取 $a$ 在 $S^c$ 上等于一，$A=S^+$，$H_i=B/\sqrt{a_i}$ 于 $A$，其余为零，$B$ 至少取[有限场比较 (1)](collar.md#只给小表加场)的常数。取 $A_0\subset A$，$H_0=\mathbf1_{A_0}H$。$G=G_{\mathbf1}$ 为初始单位长度图。对 $j\ne x$，取从 $x$ 到 $j$ 的未归一带场横向桥 $\mu^{a,H}_{x,j}$，$q$ 为走完该桥后的余表，$n_j$ 为本桥在 $j$ 的访问次数。则
$$
 \boxed{\quad
     \int\mathbf1_{n_j\le n}\frac{U_j^q(H_0,H)}{q_j}\,d\mu^{a,H}_{x,j}
        \le C(1+n)a_x\,G(x,j) G(j,\mathbf1_{A_0}) G(j,\mathbf1_A) .
         \quad}                                                    \tag{4}
$$
当 $x\notin A_0$ 时，(2) 的初值另有
$$
             K_a(x,H_0)\le C a_x G(x,\mathbf1_{A_0}).              \tag{5}
$$

先说明 (4) 的分母。把余图的两枚同号标签也开为共表桥，固定各步列以及 $j$ 外的时间。若后两条桥在 $j$ 合计访问 $k$ 次，则 $q_j/a_j$ 的分布和 $\operatorname{Beta}(N/2+k,n_j)$ 在固定倍内等价。由[真实余量的单纯形](../slow/variation.md#逆余量)，共同时间密度只在最后配分多一个实场，变动 $j$ 仍只动一星及有界方向场。故一次逆量只付 $C(1+n)/a_j$。去掉分母和限制后，初图总量按同号配对为
$$
            \tfrac13\langle z_j^3\bar z_x\bar z_{H_0}\bar z_H\rangle_{a,H} .
$$
三根正腿均在 $j$，先指定一根给 $x$ 刚好取三分之一，允许窗口标签重合。

用[有限场比较](collar.md#只给小表加场)时，每根显式标签的 $\sqrt{a_i}$ 都可保留，因为给定比例的方向角词和完整振幅密度比分别比较。两枚场端各自的分母就此消去，$j$ 端至少给 $a_j^{3/2}$。$x$ 端要多取半次。先把 $a_x$ 恢复为一并按单位方向维持外场强度，再作有限场比较。给定各点两块比例，横平面角图按有向边展开，若一枚负标签在 $x$，其余在 $x$ 的也只可能是负标签，故必至少有一根角边触及 $x$。相对于恢复后的角图，除显式标签外另有 $\sqrt{a_x}$。恢复 $Q$ 块角边也不减未归一配分，分母只损失一星常数。故合计给 $a_x$，保留 $j$ 的上述因子，场标签若也在 $x$，只在恢复后把它们按单位方向读取。最后在单位图用[同号磁矩逐腿抽对](../rise/variation.md#初图只留到一枚窗的响应)即得 (4)。同一星的处理直接给 (5)。

若 $x\in A_0$，(5) 右边另加 $CB\sqrt{a_x}$ 即可，来自零位移的场标签。对不含 $x$ 的普通非负窗 $f$ 还得到 $K_a(x,f)\le C a_x G(x,f)$，$f_x$ 项直接用 $|z_x|^2\le a_x$ 也有此式。
