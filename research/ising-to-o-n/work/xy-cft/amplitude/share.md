# 开迹的单纯形份额、同迹矩阵和贯穿标记

**研究推导，待复核。** 在[固定端面双流](../../large-charge/ghost.md)中，对无向总重数给定以后，两套方向条件独立同律。只在一套方向中标出全部开迹的份额，再与另一套作差，可以控制同一开迹的二阶矩阵，也能把一枚标记分到两端贯穿迹上。

## 两方向的共同底图

有限铁磁单位圆图，普通点 $z_i=X_i+\mathrm iY_i$，一组非负纵场 $h=u+v$，通过两组有标签的场边接到固定零角。零权可以省略，允许同一顶点有两种场边。记
$$
   m_i=\langle X_i\rangle,\quad K_{ij}=\langle Y_iY_j\rangle,\quad
   C_{ij}=\langle z_i\bar z_j\rangle,\quad M_{ij}=\langle z_i z_j\rangle,
   \qquad C-M=2K .
$$
两份对齐流按同向 $A$ 与差向 $D$ 记，保留全部普通边和场边的无向总重数及编号为 $n$。固定 $n$，$A,D$ 都只要求在每个普通点平衡，彼此独立同律。沿 $D$ 在普通点均匀配对入出半边，得到闭圈与场边间的开迹。固定点不配对。在各普通点把单位一按[均匀单纯形](../../sector/local.md#可调的自环)独立分给每段及一份余量，各项参数均为一。记开迹 $\gamma$ 在 $i$ 的份额为 $R_{\gamma,i}$，所有开迹总份额为
$$
         R_i=\sum_\gamma R_{\gamma,i},\qquad
             r_i=\mathbb E[R_i\mid n],\qquad S_i=R_i-r_i .
$$
用 $D_i$ 表两端分别为 $u,v$ 的贯穿开迹的份额和，用 $N$ 表这样的开迹数。这里的 $D_i$ 是实数，$D$ 单独出现表示差方向。

定义矩阵 $\mathsf A_{ij}=\mathbb E\sum_\gamma R_{\gamma,i}R_{\gamma,j}$，逐项积记为 $\odot$。有
$$
 \boxed{\begin{aligned}
    \mathbb E R_i &=m_i^2,\\
    \mathsf A &=2K\odot M+\mathsf W,\qquad
    \mathsf W=\mathbb E[S S^{\mathsf T}],\qquad
                 0\preceq\mathsf W\preceq 2K\odot K .
 \end{aligned}}                                                       \tag{1}
$$
比较是二次型意义。对非负窗 $f$，特别有
$$
 \left|\mathbb E\sum_\gamma R_\gamma(f)^2
          -2\sum_{ij} f_i f_j m_i m_j K_{ij}\right|
                         \le 2\sum_{ij} f_i f_j K_{ij}^2 .             \tag{2}
$$
确实 $0\le m_im_j-M_{ij}=K_{ij}-\operatorname{Cov}(X_i,X_j)\le K_{ij}$，用[同号比较](../../large-charge/ghost.md#边界定向和跨副本标记)及 Ginibre。写 $R_\gamma(f)=\sum_i f_i R_{\gamma,i}$。

## 不同开迹和两种重叠

按[不同开迹的切口计数 (2)](../../large-charge/ghost.md#两个恒等式)，在 $i,j$ 各加自环并分别标记一次。自环的两个端口仍有标号，切口时的两端颜色和方向按[自环处理](point.md#有限图自环)保留。自环强度为 $t$ 时，访问数除以 $2t$ 收敛到上述单纯形份额。由同一计数的单标记和双标记，得
$$
   \mathbb E R_i=m_i^2,\qquad
   \mathbb E\sum_{\gamma\ne\eta}R_{\gamma,i}R_{\eta,j}=M_{ij}^2 .
                                                                     \tag{3}
$$
普通点重合时两个标记也要求落在不同开迹。自环 Poisson 数的归一矩有界，允许取所需的矩极限。

另一方面，取两份独立物理自旋，令
$$
          O_i=\cos(\theta_i-\theta'_i),\qquad
          P_i=\cos(\theta_i+\theta'_i).
$$
按[有符号环表示](../../loop/conditional.md#有符号环)，在相同无向图 $n$ 上两份重叠独立同律，条件均值为 $r_i$。具体地，把 $\theta=\alpha+\delta,\theta'=\alpha-\delta$，在两份无向重数上每一步给 $\cos\nabla\alpha\cos\nabla\delta$，场边给 $\cos\alpha\cos\delta$。在 $\delta$ 坐标中对实分量展开并作无向配对，每条闭圈给二，每条开迹的两个端头都指向第一实轴，给一。它正是差方向的无向配对律，因为固定一个无向配对后，每条闭圈和开迹的可选方向数都是二，开迹条数由场边总重数确定。开迹只取第一实色，因此给 $O_i=\cos2\delta_i$ 的贡献是 $R_i$。其余项来自带独立公平号的闭圈和本点两份余量的差，其条件均值为零。这里把原先一份余量按两个 $1/2$ 参数再分开即可。$\alpha$ 坐标作同样处理。这一展开只在重叠变量上给概率表示，没有把给定 $n$ 后的整份角积分当作正测度。

于是用正半定次序，
$$
  \mathbb E r_i r_j=\langle O_iP_j\rangle=C_{ij}M_{ij},\qquad
  \mathbb E R R^{\mathsf T}\preceq
       \langle O O^{\mathsf T}\rangle
                     =\tfrac12(C\odot C+M\odot M).
$$
由于 $\mathbb E R R^{\mathsf T}=\mathbb E r r^{\mathsf T}+\mathsf W$，结合 (3) 得 (1)。

## 净荷的四阶量

记单份对齐物理流在第二组端头的净荷为 $q$，$T=\mathbb E q^2=K(u,v)$，$\kappa_4(q)=\mathbb E q^4-3T^2$。有
$$
 \boxed{\begin{aligned}
    \operatorname{Var}(\mathbb E[N\mid n])
         &=2\kappa_4(q)=3\operatorname{Var} N-4T,\\
    \tfrac43 T&\le\operatorname{Var}N\le 2T,\qquad
    \mathbb E\operatorname{Var}(N\mid n)=4T-2\operatorname{Var}N .
 \end{aligned}}                                                       \tag{4}
$$
给定 $n$ 后两方向的净荷 $q+q',q-q'$ 条件独立同律。给定无向差配对后，净荷 $q-q'$ 是 $N$ 枚独立公平均匀号之和。所以 $\mathbb E[N\mid n]$ 就是这两个净荷的条件二次矩。由
$$
 \mathbb E[(q+q')^2(q-q')^2]=2\mathbb E q^4-2T^2,\qquad
                      \mathbb E N=2T
$$
得 (4) 中第一个等号。由 $\mathbb E(q-q')^4=\mathbb E(3N^2-2N)$ 得第二个等号。再分别用方差非负及条件方差非负即可。

## 两端贯穿的局部读数

令 $U_i=K(i,u), V_i=K(i,v)$，故 $m_i=U_i+V_i$。则逐点有
$$
 \boxed{\quad 2\mathbb E D_i=4U_iV_i+\mathbb E[N S_i].\quad}          \tag{5}
$$
因而对任何实权 $f$，有
$$
  \left|\mathbb E\sum_i f_iD_i-2\sum_i f_iU_iV_i\right|
   \le\sqrt{(2T-\operatorname{Var}N)
                                    \sum_{ij}f_i f_j K_{ij}^2}.       \tag{6}
$$
证明 (5) 时把第一份物理图的两端角改成 $t,-t$，第二份物理图两端角反号。两份配分除以原配分之比为 $\mathbb E c^N$，$c=\cos(2t)$。记第一份物理图在这些场角下的横向均值为 $b_i(t)$。两份自旋仍独立，故 $\langle O_i-P_i\rangle_t=-2 b_i(t)^2$。在 $\alpha,\delta$ 展开中，仅 $\delta$ 的端头方向变为 $\pm t$，$\alpha$ 的端头不动。对 $P_i$ 插入的未归一平均是 $\mathbb E[c^N r_i]$。对 $O_i$ 插入则得到
$$
       -2 b_i(t)^2\,\mathbb E c^N
           =\mathbb E c^N[\,c(R_i-D_i)+c^{-1}D_i-r_i\,] .             \tag{7}
$$
这里只在 $t$ 的零邻域使用。

说明插入 $O_i$ 时的单段系数。若原有 $d_i$ 对半边，插入 $\cos2\delta_i$ 相当于两枚新腿用矩阵 $\operatorname{diag}(1,-1)$ 收缩。新腿互配的迹为零。把某一原配对段的两半改成各接一枚新腿，有两种次序，乘局部配对权之比 $1/[2(d_i+1)]$，合计 $1/(d_i+1)$，即给定配对的单段平均份额。闭圈中插入的迹为零。开迹两端角若为 $\phi,\psi$，插入把 $\cos(\phi-\psi)$ 换为 $\cos(\phi+\psi)$。同端和贯穿的比值正好是 $c,c^{-1}$。

在 (7) 中用 $b'_i(0)=U_i-V_i$，比较二阶项，得到
$$
        (U_i-V_i)^2=\mathbb E[N S_i]+m_i^2-2\mathbb E D_i ,
$$
即 (5)。把 $N$ 换成 $N-\mathbb E[N\mid n]$ 后右边的混合矩不变，由 (1)、(4) 及 Cauchy 得 (6)。

在[三维弱窗](point.md#三维窗)中，若 $f$ 为均匀体窗，(6) 的误差至多 $C a_s^2\sqrt T$。全尺度同样只需 $K\le G_\infty$ 和严格指数 $2\Delta<3/2$。这给贯穿开迹的总局部时间，尚未控制按条数取样的短贯穿。与[软根长度下尾](shell.md)相比，(5) 中的两端都可为硬标签。
