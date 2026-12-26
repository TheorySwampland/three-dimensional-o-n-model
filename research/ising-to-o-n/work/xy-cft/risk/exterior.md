# 小真盒与完整真外部的对偶荷系数

**条件推导，待复核。** 三维自由 XY 在 $\beta_\chi$，假设[真角律展开](../record.md)的非零全格距磁极限、分离磁核共形、标准柱曲率界及单盒恢复 (P)。沿用[真边缘荷系数](principal.md)的 $u_k(r),B_{k,r}$ 及[单位球面初级态](boundary.md)的 $Z_k$。令
$$
  U=(z_x:|x|_\infty\le r),\qquad
  V=(z_x:|x|_\infty\ge n),\qquad
  \rho=r/n\le 1/128,\qquad d_k=u_k(n)/u_k(r).
$$
$V$ 可换为包含第一层 $\partial Q_n$ 的任意部分表。以下记
$$
                  H_{k,n}=E[z_0^k\mid V]/u_k(n).
$$
它只读 $\partial Q_n$，且由[全正壳比较](../harmonic.md#真格点上先取得有限幂)有 $\|H_{k,n}\|_\infty\le C_k$。若将 $B_{k,n}$ 放在与 $H_{k,n}$ 相同的真壳上，
$$
              E[H_{k,n}\bar B_{k,n}]=1                              \tag{1}
$$
由 $\Lambda_{k,n}(z_0^k)=1$ 及 $B_{k,n}$ 的壳可测性给出。故二者的二阶范数均与一双向可比。

## 相对转角

写 $P$ 为 $(U,V)$ 的联合律，$Q$ 为真实边缘积，$p=dP/dQ$，$p_0$ 是对 $U$ 作圆周平均。记 $C_k$ 为 $p/p_0$ 在 $U$ 上的第 $k$ 荷投影。则
$$
 \boxed{\quad \|C_k\|_\infty\le C'_k d_k,\qquad
   \|C_k-d_k B_{k,r}\bar H_{k,n}\|_{L^q(Q)}
                  \le C'_{k,q}d_k\rho^{\eta_k/q}
                         \qquad(1\le q<\infty)
       \quad}                                                        \tag{2}
$$
对某个 $\eta_k>0$ 成立。两份密度及各系数只读两端相向的一层，故可先将 $V$ 取成有限的第一层。

第一式由[轨道比较 (2)](../wire.md)及[硬壳两面界 (1)](../record.md)。取 $l=\lfloor n/16\rfloor$，在中间给定 $\xi=\partial Q_l$。对任一模一以下的联合测试 $F(U,V)$，把其第一变量作第 $k$ 荷投影成 $F_k$。由[一维近似 (1)](../fused.md)，固定 $v$ 后有
$$
    E^{\rm free}_{Q_{4l}}\left|
       E[F_k(U,v)\mid\xi]-
          E[z_0^k\mid\xi]\Lambda_{k,r}(F_k(\cdot,v))\right|
                   \le C_\eta d_k\rho^\eta
                         \qquad(0<\eta<g_k).
$$
真壳给定的内测核在自由盒与全格相同。把 $(\xi,V)$ 的真实联合律用[切去 $Q_{4l}$ 穿界键](../stress/volume.md#一张切口的代价)后的独立乘积上盖，倍数一致有界，故上式也能对实际 $V$ 作测试再平均。由塔性，扣除项对真实联合律积分为
$$
                    d_k E_Q[F(U,V)\bar B_{k,r}(U) H_{k,n}(V)].
$$
所以 $\|p_0 C_k-d_k B_{k,r}\bar H_{k,n}\|_1\le C_\eta d_k\rho^\eta$。再用[半周商](flags.md)的一阶界 $\|p_0-1\|_1\le C\rho^{2\gamma}$ 去掉 $p_0$，一致上界插值即得 (2)。

## 外侧预测的强极限

取格距 $1/n$，记 $C=(-1,1)^3$，$E=\overline C^c$。在磁场耦合上有
$$
 \boxed{\qquad
         H_{k,n}\longrightarrow H_k(C):=P_E Z_k
                    \quad\text{强收敛于所有 }L^q,\quad q<\infty .
         \qquad}                                                    \tag{3}
$$
$H_k(C)$ 只用紧贴 $\partial C$ 的任意正宽外薄层，且与 $B_k(C)$ 同属内外共同记录。

为证强收敛，固定 $C$ 内的有界连续磁柱函数 $F$，可取有限窗函数的第 $k$ 荷投影，使 $\alpha=E[F\overline{B_k(C)}]\ne0$，这是[内侧强极限 (2)](boundary.md)和稠密性的推论。记 $F_m$ 为半径 $m$ 上按自身磁单位计算的格点版，$\alpha_m=E[F_m\bar B_{k,m}]\to\alpha$。取固定 $\epsilon\in(0,1/128)$，$m=\lfloor\epsilon n\rfloor$。由刚证的联合测试界，在一阶有
$$
   \left\|H_{k,n}-
      \frac{u_k(m)}{u_k(n)\alpha_m}\,E[F_m\mid V]\right\|_1
                                    \le C \epsilon^\eta             \tag{4}
$$
对充分大的 $n$ 成立。保持 $V$ 为整个外部，第二项由[真补集强收敛](../entropy/outside.md)趋于
$\epsilon^{-L_k}\alpha^{-1}P_E\mathscr D_\epsilon F$。此处 (P) 足以给[单盒固定测试预测](../entropy/grid.md#同一立方体的镜像二次式)。真补集舍入可用内外两固定半径夹逼和伸缩的强连续性。也可直接用[内外密度的一阶强收敛](../pressure/kernel.md#结论)处理 $E[F_m\mid V]$。

令 $\epsilon\to0$。对 $P_E$ 先在单位球面作预测，因为 $\epsilon C\Subset\mathbb B_1$。径向半群在第 $k$ 荷有单重最低态和正隙，[无穷远系数 (1)](boundary.md)正是该方向的系数。明确地，取 $R=2$，$[F]_R$ 为 $F$ 在该球单位坐标的径向态，则
$$
          \epsilon^{-L_k}(\epsilon R)^D[F]_R
                     \longrightarrow \alpha\,\Omega_k
                               \quad\text{于径向二阶空间}.
$$
在接缝模型上再投到 $E$，即得 (4) 右边的连续近似趋于 $P_E Z_k$。由统一上界得 (3)。最后用[开壳分隔及零厚度极限](../entropy/domain.md#球面与立方体)即得可测性。

## 两种系数并不成比例

记 $h_k(C)=E|H_k(C)|^2$，$b_k(C)=E|B_k(C)|^2$。则
$$
    E[H_k(C)\overline{B_k(C)}]=1,\qquad
                  1<b_k(C)h_k(C)<3^{L_k}.                           \tag{5}
$$
等式来自 (1) 与强收敛。上界由 $h_k(C)\le1$ 和[内侧严格上界](boundary.md#球面上界与形状常数)。说明 Cauchy 下界为何严格。

对立方体同一面内部的互异点 $x_i$，取 $k$ 枚正磁腿，记
$$
      T(x_1,\ldots,x_k)
          =\left\langle\prod_i Z(x_i)\,\bar\Omega_k(\infty)\right\rangle,
$$
$Z$ 表普通复磁场。若 $H_k(C)=a B_k(C)$，则
$$
    \left\langle\prod_i Z(x_i)\,\bar\Omega_k(0)\right\rangle
                                  =\bar a\,T(x_1,\ldots,x_k).        \tag{6}
$$
确实先在面内互离小盘上涂抹磁腿。所得乘积可从两侧薄层读取，因为 $\Delta<1$，限制到平面的二点局部可积。平行挪动小盘并加薄层光滑化时均方收敛由二点直接得到，固定高阶矩由 Wick 控制，故乘积也收敛于二阶。对外侧逼近用 $H_k(C)$，对内侧逼近用 $B_k(C)$，再令盘径趋零，分离核连续即得 (6)。

可选在一条直线上的互异位置 $v_i$ 使 $T(v_1,\dots,v_k)\ne0$。从一荷起，将已取的 $j$ 点整体缩向原点，除以缩放因子的 $L_j-j\Delta$ 次幂，得到第 $j$ 荷底态的非零倍数。再在同一线上固定远处添一枚正磁腿，由[相邻投影非零](../pole/atom.md)可保持下一荷的配对非零。这里收敛取径向二阶，外面的一个磁点与有限能量端由[径向配对](../stress/radial.md)连续。

以该直线平行于所选面，置 $x_i=x+\lambda v_i$，$x$ 为面内任一固定点。右侧的 $T$ 等于 $\lambda^{L_k-k\Delta}T(v_1,\dots,v_k)$。左侧对单位球反演 $I$，等于 $\prod_i |x_i|^{-2\Delta}T(Ix_1,\ldots,Ix_k)$。由 $dI_x$ 是 $|x|^{-2}$ 乘正交变换，且 $\Omega_k$ 为空间标量，两者之比趋于 $|x|^{-2L_k}$。这随 $x$ 变动，故 (6) 不成立。

## 互信息

首荷略去下标 $k$，取 $b_r=E|B_{1,r}|^2$、$h_n=E|H_{1,n}|^2$、$d=u_1(n)/u_1(r)$。对分别只读 $U,V$ 的任意私有通道 $A,Y$，令 $\widehat B=E[B_{1,r}\mid A]$、$\widehat H=E[H_{1,n}\mid Y]$。则
$$
 \begin{aligned}
   I_P(A:Y)&=2d^2 E_Q\big(\Re(\widehat B\overline{\widehat H})\big)^2
                                  +O(d^2\rho^\delta),\\
   I_P(U:V\mid Y)&=d^2 b_r E|H_{1,n}-\widehat H|^2
                                  +O(d^2\rho^\delta).
 \end{aligned}                                                       \tag{7}
$$
此外对充分小的 $\rho$，取 $K=2d\Re(B_{1,r}\bar H_{1,n})$，
$$
                  D_{\rm KL}(P\Vert(1+K)Q)\le Cd^2\rho^\delta .
                                                                    \tag{8}
$$
证明逐式同[两只真盒 (3)–(5)](principal.md#真盒互信息和任意私有报告)，将该处的 $\tau$ 换为 $\rho$，用 (2) 及 $\Delta<3\gamma/2$。若 $r\to\infty$ 且 $r/n\to0$，则
$$
                     I_P(U:V)\sim b_1(C)h_1(C)\,d^2 .
$$
与两只独立定位的小盒不同，这里的远端为完整的包围壳，仍只须原格一层。
