# 相遇附近两侧不能由短弦围出远游

**研究推导，待复核。** 采用[任意少相遇时间段](interval.md)的三维临界自由 XY、两个独立普通桥 $A,B$ 和乘积测度 $P$，只要求 $Y_R=R^{o(1)}$。记 $f=\mathbf1_{Q_R}/(R^3\sqrt{a_R})$，$a_R=X_R/R^3$。以下是[随机切口互离](../drift/blade.md)用于**全部相遇切口**的版本，切口及两端可以同时适配整个步列。

## 同时排除的事件

固定 $0<\eta<1$。存在 $\kappa>0$，使除去 $O(R^{-\kappa})$ 的 $P$ 质量外，同时有如下性质。若 $I=[i,j]$ 是第一条路的任一整数时间段且
$$
    |A_i-A_j|_\infty\le R^\kappa,\qquad
       \operatorname{dist}_\infty(A_I,B)\le R^\kappa,
$$
则
$$
       \boxed{\qquad \operatorname{diam}_\infty A_I<R^\eta .\qquad}  \tag{1}
$$
第二条路交换后同理。特别，在第一条路上任意时刻 $k$ 若到第二条路的距离不超过 $R^\kappa$，则在 $k$ 两侧选任一短弦，弦长至多 $R^\kappa$ 时，它围住的**整段**行程都限在 $A_k+Q_{\lfloor R^\eta\rfloor}$ 内。

令 $s=R^\eta/8,\ h=R^\kappa$，取小常数 $\zeta>0$，把两路限在 $Q_{R^{1+\zeta}}$。由[六面触及](../drift/image.md#不损失的方向)及滑动红外，删去的质量为 $O(R^{-\zeta})$。给 $s\le R,\ h\le s/2,\ H\ge1$，估计下列事件
$$
       \exists i<k<j,\qquad
       |A_i-A_j|\le h,\quad |A_i-A_k|\ge s,
        \quad \operatorname{dist}(\{A_i,A_k\},B)\le H .             \tag{2}
$$
以下距离均取最大范数。

## 三枚任意时刻

令 $T=\lceil R^{1+\zeta}\rceil$。先将两桥端窗改为 $\tilde f=\mathbf1_{Q_T}/(T^3\sqrt{a_T})$，计入恢复原窗所需的因子
$$
        (T^3\sqrt{a_T}/(R^3\sqrt{a_R}))^4\lesssim R^{10\zeta}
$$
由 $X_T/X_R\lesssim(T/R)^2$。写
$$
  B_T=\max_{r\le T}(r/T)^{7/4}\sqrt{K(r e_1)}\lesssim T^{-3/2+o(1)} .
$$
按[三次切口及固定切口的一访衰减](../drift/blade.md#三次切口)，第一桥中 $|A_i-A_j|\le h,\ |A_i-A_k|\ge s$ 的**三元组数**的积分至多为
$$
                   C (1+h)^{11}s^{-\alpha}T^3 B_T,
                   \qquad\alpha>0 .
$$
这里用的是该文证明中对 $x=A_i,y=A_j,z=A_k$ 的未删重求和。具体地，固定 $x,y$，对 $t\le|x-z|<2t$ 的全体 $z$，每枚指定接合按实际出现次数积分，至多付
$C(1+h)^8 B_T(t\wedge T)^{-\alpha_0}Y_{3t}$，对二进 $t\ge s$ 求和即可，$\alpha$ 可取 $\alpha_0/2$。

另一桥触及 $A_i$ 或 $A_k$ 周围的 $H$ 盒，给定第一桥至多付 $C(1+H)^3 B_T$，只须对每点用[普通单访](../../switch/visit/ordinary.md)及[真访问上界](charge.md#所有尺度)。故 (2) 的质量至多为
$$
            R^{10\zeta+o(1)}(1+h)^{11}(1+H)^3s^{-\alpha}.            \tag{3}
$$
此处第二条桥可以贴近三元组的**端点**，无需在远游顶点贴近。

## 两个距离门槛

取 $0<\eta_0<\min(1,\alpha)\eta/12$，先略去 (2) 中
$$
    (h,H,s)=(R^\kappa,R^\kappa,R^{\eta_0}),
     \qquad (R^\kappa,2R^{\eta_0},R^\eta/4)
$$
两组事件。由 (3)，先取 $\zeta>0$ 充分小，再取 $\kappa$ 正且充分小于 $\zeta$，两次删除的质量均为 $O(R^{-\kappa})$。若 (1) 的两个前件成立，取 $l\in I$ 距 $B$ 至多 $R^\kappa$。第一组给 $|A_l-A_i|<R^{\eta_0}$，含 $l=i,j$ 的情形。故 $A_i$ 距 $B$ 小于 $2R^{\eta_0}$。第二组给所有 $k\in I$ 都有 $|A_k-A_i|< R^\eta/4$，证得 (1)。

例如在两条桥及任一共同近接位置附近，把反复进出一座半径 $R^\kappa/4$ 的小盒的时刻，从最早到最晚一起保留。只要两条路都进过此盒，保留的两个完整时间段均在直径 $R^\eta$ 内。该结论对小盒位置同时成立，并不需要先独立抽取切口。
