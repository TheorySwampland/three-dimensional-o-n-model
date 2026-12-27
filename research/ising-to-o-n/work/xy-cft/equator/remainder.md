# 两份互离读数只在余项相乘时付壁范数

**研究推导，待复核。** 取[带高度误差的消元 (3)](../trial/rate.md#带高度误差的投影)及其实际访问。$p$ 记全格真角概率，$Q_u(z)$ 为半宽 $u$ 的原格盒，$S_u(z)$ 为最外一层。省略中心时取零点。记
$$
       A_{u,z}(F)=E_p[F\mid S_u(z)],\qquad
       m_{u,z}(F)=E_{Q_{4u}(z)}^{\rm free}|A_{u,z}(F)|.
$$
在整张壁上给出读数时 $A$ 即恒等。只用在相应盒内有支撑的读数。各端可附自己的私有数据，其外预测取过私有平均。

设 $0<\alpha<D(P)$，$\mathscr L=\log(e/d)$。涉及的最大半径与最小半径之比为 $d^{-O(1)}$，全段磁律留在[同一基点邻域](../trial/rate.md)，最大半径对数至本次访问右端的距离为 $\omega(\mathscr L)$。以下 $M$ 任意预定，常数可依赖 $\alpha$ 和所选幂上盖。无须对原格步长本身给多项式上限。所有 $F,G$ 都取值于 $[0,1]$。

## 内侧的分解

对 $r<R$、$F$ 支在 $Q_r$，有两份有号壁函数
$$
 \boxed{\quad
     A_R(F)=B_R+U_R,\qquad
     \|B_R\|_\infty+p(|U_R|)\le C\mathscr L\,p(F)+d^M,\qquad
     m_R(U_R)\le C (r/R)^\alpha m_r(F)+d^M .
       \quad}                                                       \tag{1}
$$
在任意保留 $Q_R$ 内全部原边的图中，给出 $S_R$ 后同一分解仍逐值成立。这里 $p(|U_R|)$ 仍以全格真角取期望，未改成自由盒。

取[磁模板](../trial/rate.md#带高度误差的投影)所给整数 $B$，$\alpha<\alpha'<D(P)$，$s_i=B^i r$，到最后一个 $s_j\le R$ 止。记 $T_i$ 是从壁 $s_i$ 到下一壁的真实条件预测，$P_i$ 是该处的模板投影，$R_i=T_i(1-P_i)$。置 $X_i=A_{s_i}(F)$。前向预测有 $X_i\ge0$，$p(X_i)=p(F)$，$m_{s_i}(X_i)\le1$。从末步向前逐次展开
$$
 X_j=R_{j-1}\cdots R_0 X_0
                    +\sum_{l=0}^{j-1}R_{j-1}\cdots R_{l+1}
                                           T_l P_l X_l .
$$
每个投影都作用在**未消元的真实正输入**，所以
$\|T_l P_l X_l\|_\infty\le C_B p(F)$。

对一条只作 $R_i$ 的链 $Y_{i+1}=R_iY_i$，从 $i=k$ 开始。先用 $\|R_i\|_{\infty\to\infty}\le1+C_B$，得全过程的上确界至多 $d^{-C_1}\|Y_k\|_\infty$。于是对任一 $M'>0$，
$$
       m_{s_i}(Y_i)
          \le B^{-\alpha'(i-k)}m_{s_k}(Y_k)+d^{M'}\|Y_k\|_\infty.
$$
因为高度误差不大于 $C_B e^{-\sigma\omega(\mathscr L)}$ 乘以上述粗界，按几何级数求和即可。再写 $R_iY_i=T_iY_i-T_iP_iY_i$，从 $k$ 到 $j$ 用 $T_i$ 在上确界收缩、$\|P_i Y_i\|_\infty\le C_B p(|Y_i|)\le C_B' m_{s_i}(Y_i)$，可将粗界改为
$$
      \|Y_j\|_\infty\le\|Y_k\|_\infty+
                     C_B'\sum_{i=k}^{j-1}m_{s_i}(Y_i)
                              \le C_B''\|Y_k\|_\infty .
$$
末段不足 $B$ 倍只用真实条件平均，壁范数至多放大固定常数。确实在外壁的四倍自由盒上用条件 Jensen，再切出内壁的四倍自由盒即可。按上述展开，求和项给 $\|B_R\|_\infty\le C\mathscr L\,p(F)$，第一项给所需 $m_R(U_R)$。最后 $p(|U_R|)\le p(A_R(F))+\|B_R\|_\infty$，证得 (1)。

## 互离两盒

令 $F,G$ 分别支在 $Q_r(x),Q_s(y)$，$D=|x-y|_\infty\ge 64\max(r,s)$。则
$$
 \boxed{\quad
     p(FG)\le C\mathscr L^2 p(F)p(G)
                +C (rs/D^2)^\alpha m_{r,x}(F)m_{s,y}(G)+d^M .
       \quad}                                                       \tag{2}
$$
各取半宽 $\lfloor D/32\rfloor$ 的壁，给定两壁后内角独立。按 (1) 换为两份分解。含任一 $B$ 的项，只需对该项用上确界，再对另一项在真实全格用一阶。故这些项之和至多第一项及任意预定误差。余下两份 $U$ 相乘的一项，取绝对值并[同时切出两个四倍自由盒](../transmission/finite.md#一份真场上的多盒)，两个壁范数的积给出第二项。各处 (1) 所用的 $M$ 可预先增大。此处不需让 $\mathscr L^2$ 乘任一壁范数。

## 一枚外部乘子

取外壁半宽 $R$，$F,G$ 都支在 $Q_{R/2}$，其中 $F$ 支在 $Q_r(x)$，$G$ 只读 $Q_u(x)$ 外，$r<u\le R/8$，$x\in Q_{R/2}$。则
$$
 \boxed{\quad
      m_R(FG)\le C\mathscr L\,p(F)m_R(G)
                      +C(r/u)^\alpha m_{r,x}(F)+d^M .
       \quad}                                                       \tag{3}
$$
确实非负读数在本壁的 $m_R$ 正是四倍自由盒中的实际期望。对内端在 $S_u(x)$ 用 (1)，$B$ 项用上确界乘 $G$ 的自由期望，其余用 $G\le1$ 及切 $Q_{4u}(x)$ 的固定倍上盖。若外端改为全格上任意的 $Q_u(x)$ 外读数，同一计算给
$$
                   p(FG)\le C\mathscr L\,p(F)p(G)
                                +C(r/u)^\alpha m_{r,x}(F)+d^M .
$$

还有常用的起始式。$F$ 支在 $Q_s(x)$，$s/r\le d^c$，$c>0$ 任意固定，则
$$
                 m_{r,x}(F)\le C_{c,M}\sqrt{p(F)}+d^M .             \tag{4}
$$
直接用[整壁传递 (11)](../screen/crossbox.md#任意幂的传递)，初项的幂取大于 $(M+1)/c$，各单镜用真实全格的二阶上界。这里不必再次收缩低带。(3) 结合 (4) 的用处在于，内端若是另一层的检测，其已有的 $m_{r,x}(F)$ 不再损失平方根。下一层只对有界模板乘的外端作一次 (4)。
