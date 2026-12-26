# 相邻荷的单磁腿系数有逆多项式下界

**条件定理，研究推导待复核。** 采用[真谐波与单位流](../current/harmonic.md)的全部假设，即三维 $\beta_\chi$ 最近邻零场自由 XY，非零全格距磁极限且分离磁核共形，$1/2<h=\Delta<1$，标准柱曲率一致有界，及一对立方体的单镜分箱恢复 (P)。用单位二点的复磁腿 $Z=O_1$、[各荷最低层](../../../ising-to-o-n/work/xy-cft/harmonic.md) $O_j$，标量能量 $L_j$，$O_0=1$，负荷取共轭。各 $O_j$ 按纯正词投影为正定相位。格距极限始终先在固定荷和固定几何下取，之后才估计大荷。

对单位向量 $e$，置
$$
      f_j=\langle O_j(0)\bar Z(e)\bar O_{j-1}(\infty)\rangle ,
      \qquad d_j=L_j-L_{j-1}.
$$
存在与 $j$ 无关的 $c,C,p>0$，使
$$
       \boxed{\qquad
        c(1+L_j)^{-p}\le f_j\le C(1+L_j)^h,\qquad j\ge1 .
       \qquad}                                                       \tag{1}
$$
故 $\sum_{j\le k}|\log f_j|=O(k\log(2k))$，这里仅用 $L_j=O(j^2)$，无需大荷精确主项。下界的要点是用**一枚局部全钉角**把外部高荷对看作小球径向空间上的线性泛函。小球半径取 $1/(1+L_j)$ 的固定倍数即可。仅对每个固定荷知道该泛函范数有限，不能据此推出 (1)。

## 一枚小球中的外荷泛函

以下 $e$ 取坐标单位向量，$a=-e,b=e$。对球 $B_r(0)$ 内的磁窗多项式 $F$，令
$$
               \mathcal L_j(F)
                   =2^{2L_j}\langle O_j(a)\bar O_j(b) F\rangle .
$$
右端的两个点外荷用真实谐波极限。则有绝对 $c_0>0$，在 $0<r<c_0$ 时，
$$
 \boxed{\quad
     |\mathcal L_j(F)|\le C e^{C r L_j}\,E|F|,\qquad
     |\mathcal L_j(F)|\le C e^{C r L_j}
                                   \|[F]\|_{\mathrm{rad},B_r}.
 \quad}                                                            \tag{2}
$$
常数只依赖模型，尤其 $F$ 可以依赖 $j$。

先证第一式。格距 $1/n$，取 $A=Q_s$，$s=\lceil rn\rceil$，$\ell=6s$。写 $Y=z_{-ne}^j\bar z_{ne}^j$，$X_A$ 为 $A$ 的全部真角。由[任意角度与全对齐比较 (3)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)，
$$
      |E[Y\mid X_A]|\le E[Y\mid X_A=0].
$$
可先在有限大自由盒中计算连续的角密度再取自由极限。令
$$
                H_A=\frac{p_{A\mid\partial Q_{5s}}(0)}{p_A(0)} .
$$
按[局部钉扎密度 (2)](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md#局部钉扎密度)有 $0\le H_A\le C$，这里完全不出现 $j$。由分隔，$E[Y\mid X_A=0]=E[Y H_A]$。沿 $e$ 在高度 $-\ell,\ell$ 各取整面 $\Pi_\pm$。两点在外侧，$H_A$ 严格在中间。于是由条件独立及 Cauchy，
$$
 \begin{aligned}
  E[Y H_A]
   &\le C\,
      \|E[z_{-ne}^j\mid \Pi_-]\|_2
      \|E[\bar z_{ne}^j\mid \Pi_+]\|_2\\
   &= C\,u_j(2n-2\ell)^2,\qquad
       u_j(l)^2=E[z_0^j\bar z_{le}^j].
 \end{aligned}
$$
末式是[整层反射平方](../../../ising-to-o-n/work/continuity/glue.md)。因而对任意 $A$ 内格点测试 $F_n$ 有
$$
   \frac{|E[Y F_n]|}{u_j(2n)^2}
          \le C\,\frac{u_j(2n-2\ell)^2}{u_j(2n)^2} E|F_n| .
$$
对固定 $j,r$，右侧比值趋于 $(1-6r)^{-2L_j}$，由[真谐波单位的固定倍率极限 (1)](../../../ising-to-o-n/work/xy-cft/harmonic.md#每个固定整数荷在真格点和磁径向空间中的同一极限)。对磁窗多项式，用该文[同时进入磁场径向空间](../../../ising-to-o-n/work/xy-cft/harmonic.md#同时进入磁场径向空间)的外点局部代表过极限。两个外点可各用小立方体中的有界磁读数表示，与球内磁多项式的配对保持。该步的有界常数可依赖 $j$，因为已经在格点上完成全部定量比较。故得 (2) 首式。

对第二式，写 $\mathcal G_r$ 为 $\partial B_r$ 的真磁芽。由[开缓冲区与球面分隔](../../../ising-to-o-n/work/xy-cft/entropy/domain.md#球面与立方体)及[径向等距 (2)](../../../ising-to-o-n/work/ising-iii/germ.md#正交投影与径向-hilbert-空间)，
$$
      \|[F]\|_{\mathrm{rad},B_r}
                =\|E[F\mid\mathcal G_r]\|_2,\qquad
       \mathcal L_j(F)=\mathcal L_j(E[F\mid\mathcal G_r]).
$$
末式中外荷用上段的球外代表，芽函数本身也可由球内读数逼近。磁窗指数矩给磁多项式在球内二阶空间稠密，故首式的上界对任意球内二阶测试保持。对条件均值用这一界和 $L^1\le L^2$，证成 (2)。分离点插入及其固定宽度的光滑模板也可先用小磁窗逼近，径向收敛由反射平方的分离连续性即得。

## 四差荷交换

置 $R_j(z,w)=\mathcal L_j(Z(z)\bar Z(w))$。对互异 $z,w\in B_\rho(0)$，$0<\rho<1/4$，有
$$
         |R_j(z,w)-R_{j-1}(z,w)|
                         \le C f_j^2 e^{C\rho d_j}.                 \tag{3}
$$
事实上用[两层背景差 (1)](../../../ising-to-o-n/work/xy-cft/winding/rigid.md#背景差只付两条转移腿)，共同荷为 $(j-1)(a-b)$，另放 $a-b$ 和 $z-w$。两层差方向恰为四个标号，交换后给
$$
   C(ja-(j-1)b-w)\ C((j-1)a-jb+z)
$$
作差的绝对上界。这里 $C$ 为原格角色期望，差的两项分别为
$C(j(a-b)+z-w)C((j-1)(a-b))$ 与
$C((j-1)(a-b)+z-w)C(j(a-b))$。所有真实标签的磁单位逐项抵消，故可直接传给极限。用标量三点式，右边在所取归一后等于
$$
  2^{2h} f_j^2
   |w-a|^{-h-d_j}|w-b|^{-h+d_j}
   |z-a|^{-h+d_j}|z-b|^{-h-d_j}.
$$
四个距离都在 $[1-\rho,1+\rho]$，得到 (3)。对反向双磁腿也成立。

## 有统一误差的双磁模板

用[自旋一双磁模板](../../../ising-to-o-n/work/ising-iii/internal.md#自旋一的下界与双磁模板)的 $\mathcal J_{\rho,e}$，归一为极限真角流的 $e$ 分量。该模板是分离磁点对 $Z(z)\bar Z(w)-\bar Z(z)Z(w)$ 的线性组合，$|z|,|w|\le C_0\rho$，系数绝对质量至多 $C\rho^{2h-2}$。由[规范流的识别](../../../ising-to-o-n/work/xy-cft/stress/onlycurrent.md)及[径向有限带有限维](../../../ising-to-o-n/work/xy-cft/screen/trace.md#上界的前提)，存在固定 $\gamma>0$ 使
$$
   \|[\mathcal J_{\rho,e}]-[\mathcal J_e(0)]\|_{\mathrm{rad},B_r}
                \le C r^{-2}(\rho/r)^\gamma
                   \quad(0<\rho\le r/(4C_0)).
$$
具体地，在单位球中固定一枚模板，按伸缩缩小，低于二的分量消失，能量二投影即归一流，余谱从 $2+\gamma$ 开始。换球只多 $r^{-2}$。这只用真空模板的固定谱隙，不使用随荷变化的 $\delta_j$。

由[真流三点式 (3)](../current/harmonic.md#结论)，
$\mathcal L_j(\mathcal J_e(0))$ 是 $j$ 乘模为 $1/\pi$ 的固定纯虚数。模板与这两个外荷的配对确实按同一归一取极限，因为两端均为已识别的磁径向态，外球代表和分离配对相同。对 $j$ 和 $j-1$ 作差，取
$$
             r=c_1(1+L_j)^{-1},\qquad
             \rho=c_2 r^{\,1+2/\gamma}.
$$
按 (2) 和前式，模板引入的总误差至多 $C e^{C c_1}c_2^\gamma$。先固定小的 $c_1$，再令 $c_2$ 充分小，便有
$$
      (2\pi)^{-1}\le
        |(\mathcal L_j-\mathcal L_{j-1})(\mathcal J_{\rho,e})|
                  \le C f_j^2 \rho^{2h-2}.
$$
末步用 (3) 及 $\rho d_j\le c_1$。故可在 (1) 取 $p=(1-h)(1+2/\gamma)$。

上界用[带缓冲的磁点 (6)](../../../ising-to-o-n/work/xy-cft/stress/radial.md#带缓冲的磁点是有界算子)，缓冲 $s=(1+L_j)^{-1}$，有 $e^{-s(L_j+L_{j-1})} f_j\le C s^{-h}$。相邻系数为正见[同号融合 (1)](../../../ising-to-o-n/work/xy-cft/surface/positive.md#同号最低层的每个磁融合系数严格正)，且[荷曲率上界](../../../ising-to-o-n/work/xy-cft/surface/determinant.md#严格凸处和取等处)给 $L_j=O(j^2)$。这就证明 (1) 及其对数和。尚须另行比较同一张球面上全部同号磁腿与相邻三点的乘积。
