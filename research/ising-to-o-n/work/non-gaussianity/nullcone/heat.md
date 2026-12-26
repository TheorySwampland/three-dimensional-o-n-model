# 树形高斯报告的删步比较

**研究推导，待复核。** 用[公共高斯热流](../../dimer-hit/tree-heat.md#热方程)和[迹导数方程](../../dimer-hit/heat-block.md#第一条及单点)证明[共同报告问题](../onset/score.md)的树形版本。这里限制的是未改权高斯协方差的构造，槽数、秩和耦合强度均不限。[按槽图割点拼接](articulation.md)则要求槽图本身可分隔。本页中的槽图可以是有任意多点的完全图。

## 结论

取 $N\ge3$，$\alpha=N/2$。设 $A$ 是从非负对角阵起，经有限次直和和下列操作得到的实对称阵，最后还可作正对角合同，
$$
               A\longmapsto A+t\mathbf1\mathbf1^\top,\quad t\ge0 .
$$
即在一棵树上各边独立加球对称高斯增量，取所标叶点的单色协方差，允许各点再作正比例缩放。树上同一点可以重复读取任意多次，因为末端的增量方差可以为零。

令 $c_i\ge0$ 且 $G=A+\operatorname{diag}(c_i/\alpha)$ 对角严格正。用[槽路径和](../onset/slot.md#两种开路权)的 $H=H(G), D=\operatorname{diag}(H_{ii})$。则
$$
          \boxed{\qquad (H^{-1}+A)^{-1}\preceq D .\qquad}             \tag{1}
$$
特别地，[同时删步 (1)](../onset/mode.md#有限图)对任意数目的块成立，只须那些共同方向 $v_j$ 的 Gram 阵 $(v_j\cdot v_l)_{jl}$ 有上述构造。确实[由回归还原全部块](../onset/score.md#还原全部块)时，对同一 $v_j$ 只会增加重复槽及各槽自己的 $c_i$。

这一类包含树上逆阵非对角非正的正定高斯协方差的任意主子阵。删去零耦合后只须看一棵连通树。以 $o$ 起根，除根以外的每点高斯值均可表示为其父点值的正倍数加独立正态增量，这是从叶到根配方消元的逆过程。沿树缩放即可把所有正倍数化为一。没有读取的节点仍可作为公共增量的位置。

## 共同平移

正对角合同的情形由[合同公式](diagonal.md#结论)立即得到。下文先令各槽 $c_i>0$ 并加独立叶方差使 $A$ 正定。最后由连续性放开，极限 $H$ 的正定性见[平移 Gram 阵](../onset/ban.md#只含一套边权的矩阵问题)。

固定一次公共增量 $A(t)=A_0+t\mathbf1\mathbf1^\top$。取实高斯阵 $X$，各色独立，单色协方差 $A(t)$。令
$$
   q_i=c_i+\tfrac12|X_i+Y_i|^2,\qquad
   \Lambda(Y,t)=\log\mathbb E\prod_i q_i .
$$
微分以前 $Y_i$ 各自独立，之后取公共位移 $Y_i=y$，$z=|y|^2/2$，$e=y/|y|$，$F(z,t)=\exp\Lambda$。定义列 $g$ 和矩阵 $R,L$，
$$
   \nabla_i\Lambda=y g_i,\qquad
   \nabla_i\nabla_j^\top\Lambda
       =R_{ij}(I-ee^\top)+L_{ij}ee^\top .
$$
微分是关于 $Y_i,Y_j$。以下撇号表 $\partial_z$，点表 $\partial_t$。所有商在 $z=0$ 取连续延拓。记
$$
   b=(R-L)/(2z),\quad f=(\log F)'=\mathbf1^\top g,\quad
   h=b\mathbf1,\qquad p=\mathbf1^\top h,\quad
   \ell=L\mathbf1 .
$$
共同位移求导得
$$
         R\mathbf1=g,\qquad \ell=g+2zg',\qquad
         h=-g',\quad p=-f' .                                         \tag{2}
$$

仍记 $D=D(z,t)$ 为对角阵，元素是 $\mathbb E\prod_{j\ne i}q_j/F$。在 $z=0$ 有 $R=H(G)$ 及 $D=\operatorname{diag}(H_{ii})$，由[高斯回归 (2)](../onset/score.md#实高斯的回归)或直接展开。一般 $z$ 下仍有 $R_{ii}=D_{ii}$。若 $\mathbb E_*$ 指乘 $\prod q_i$ 的归一律，$u$ 是一根垂直于 $y$ 的单位向量，则 $R$ 的异点元是 $u\cdot X_i/q_i$ 的 Gram 元。该 Gram 阵的第 $i$ 个对角元至多为
$$
            \frac{2}{N-1}\mathbb E_*\frac{q_i-c_i}{q_i^2}
                                      <D_{ii} .
$$
这里用了垂直于 $y$ 的旋转不变性。故 $R\succ0$。再把位移移入高斯密度，在纵向上对数求二阶导数，得
$$
                   A^{-1}+L\succeq0,                                \tag{3}
$$
因为左侧是纵向坐标的改权协方差在两侧乘 $A^{-1}$。

## 横向导数的两侧

关键是同时传递
$$
         \boxed{\qquad b\succeq0,\qquad
                      -b\preceq R'\preceq b/\alpha .\qquad}         \tag{4}
$$
令
$$
    \mathcal L=z\partial_z^2+(\alpha+2zf)\partial_z .
$$
公共增量是共同平移上的高斯热流，因而
$$
 \begin{aligned}
   \dot D&=\mathcal L D,\\
   \dot R&=\mathcal L R-b+gg^\top,\\
   \dot L&=\mathcal L L+(N-1)b+\ell\ell^\top .                       \tag{5}
 \end{aligned}
$$
第一式来自两个解同一热方程的配分之比。后两式如[横纵 Hessian 演化](../../dimer-hit/tree-heat.md#热方程)，对
$\dot\Lambda=\tfrac12\Delta\Lambda+\tfrac12|\nabla\Lambda|^2$
按槽求二阶导。这里 $\Delta,\nabla$ 是共同平移上的算子。梯度平方项产生的漂移为 $2zf\partial_z$，二阶导乘积沿横纵方向分别为 $gg^\top,\ell\ell^\top$。再用
$\tfrac12\Delta(ee^\top)=(I-Nee^\top)/(2z)$ 即得。

为写出全部符号，令 $\mathcal B_v(P)=v(P\mathbf1)^\top+(P\mathbf1)v^\top$，并置
$$
   B=-b',\qquad K=-(\alpha R-zb)',\qquad T=b+R'.
$$
由 (2)、(5) 有
$$
 \begin{aligned}
   \dot b&=(\mathcal L+2\partial_z+2f)b+\mathcal B_{g-zh}(b),\\
   \dot B&=(\mathcal L+3\partial_z+4f+2zf')B
                          +\mathcal B_\ell(B)+2p b+4hh^\top,\\
   \dot K&=(\mathcal L+\partial_z+2f+2zf')K
                          +\mathcal B_\ell(K)+2(N-1)z hh^\top,\\
   \dot T&=(\mathcal L+\partial_z+2f+2zf')T
                                  +2z(p b-hh^\top).                 \tag{6}
 \end{aligned}
$$
前两行是横纵之差除以 $2z$ 再微分。第三行用 $\alpha R-zb=((N-1)R+L)/2$ 和
$\ell'=(N-1)h-2K\mathbf1$，也见[迹导数 (2)](../../dimer-hit/heat-block.md#第一条及单点)。末行将第一行同 $\dot R'$ 相加，含 $g h^\top+h g^\top$ 的项完全消失。

对角初值时每个因子积分后为 $z+d_i$，$d_i=c_i+\alpha A_{ii}$。相应
$$
 R_{ii}=(z+d_i)^{-1},\quad
 b_{ii}=(z+d_i)^{-2},\quad B_{ii}=2(z+d_i)^{-3},\quad
 K_{ii}=\frac{(\alpha+1)d_i+(\alpha-1)z}{(z+d_i)^3},\quad T=0 .
$$
这些半正定初值在直和下保持，且由 (6) 在公共增量下保持。具体地，先保 $b\succeq0$，则 $p\ge0$，$p b-hh^\top\succeq0$ 由 Cauchy 得到。其它各行的源都半正定。

这里所用的矩阵最大值原理可以直接验证。固定有限时间区间，系数有界，各矩阵在 $z\to\infty$ 时一致趋零，因配分为首一多项式，分子次数更低。将待证矩阵加 $\epsilon e^{Ct}I$，取 $C$ 足够大使方程的源严格正定。首次接触时，用固定的零特征向量测试。$\mathcal B_v(P)$ 在该方向上为零，零阶标量项也为零。在 $z>0$ 取局部极小，在 $z=0$ 则扩散系数为零、向右一阶系数为正，均与严格源矛盾。最后让 $\epsilon$ 下降到零。

于是 $T\succeq0$ 给 (4) 左侧，$K=b-zB-\alpha R'\succeq0$ 和 $B\succeq0$ 给右侧。

## 对逆阵作热流

在整个平移族上令
$$
       U=(R^{-1}+A)^{-1},\qquad \mathcal H=\partial_t-\mathcal L .
$$
对角初值及直和都满足或保持 $D-U\succeq0$。在公共增量上有
$$
 \boxed{\quad
   \mathcal H(D-U)=U R^{-1}
        \left[b-2zR'(A^{-1}+R)^{-1}R'\right]R^{-1} U .
       \quad}                                                       \tag{7}
$$
确实，对任意可逆阵函数 $P$ 有
$$
     \mathcal H(P^{-1})=
      -P^{-1}(\mathcal H P)P^{-1}
                  -2zP^{-1}P'P^{-1}P'P^{-1}.
$$
先用 $P=R$，因 $R^{-1}g=\mathbf1$，$gg^\top$ 的贡献恰好与 $\dot A$ 抵消。再用 $P=R^{-1}+A$，两个导数项按
$R^{-1}-R^{-1}U R^{-1}=(A^{-1}+R)^{-1}$
合并，得到 (7)。

由 (4)，块阵
$$
           \begin{pmatrix} b&R'\\R'&b\end{pmatrix}
$$
半正定。将第二块缩放 $\sqrt{2z}$，再由 (3) 把右下块从 $2zb$ 增至 $A^{-1}+R$。取 Schur 补，即见 (7) 右侧半正定。与上节相同的最大值原理给 $D-U\succeq0$。无穷端用 $0\prec U\preceq R$ 即可。令 $z=0$ 得到 (1)。

本证依赖每加一份公共高斯前，能将旧块在同一平移下的各条矩阵序作为初值。若两次增量所用的槽集交叠但互不包含，第二次增量通常要求在旧块各槽取不同平移。只保留共同平移的 (4) 尚不能作这一步。

## 保留各子树自己的开路

(1) 还可把对角阵换成一整批旧步。设先造出若干互相独立的子树，各自可以有任意多层方差增量。记这些子树的槽协方差直和为 $C$。在它们之上继续直和与增加公共方差，直至得到 $G=C+A$。因此每份新方差只作用于一批完整的初始子树。最末可将 $C,A,G$ 同时作同一正对角合同。则有[开路权比较](../onset/slot.md#两种开路权)
$$
             \boxed{\qquad H(C)\succeq (H(G)^{-1}+A)^{-1} .\qquad} \tag{8}
$$
这里两套 $H$ 使用同一份 $G$ 的真空，唯有左侧开路上的每步改用 $C$。

证明时先让 $C$ 的各叶有正方差。上文 (2) 至 (6) 可用完整的 $G$ 作高斯协方差，取 $c_i=0$，各子树都保持 (4)。在今后添加公共方差的阶段，(3) 仍对只含新方差的 $A$ 成立，只须将旧高斯的平均先收入被卷积的正函数。若 $A$ 奇异，(7) 中把 $(A^{-1}+R)^{-1}$ 读为
$$
            R^{-1}-R^{-1}(R^{-1}+A)^{-1}R^{-1}.
$$
在 (3) 的用法上可将 $A$ 换成 $A+\epsilon I$，让 $L,R$ 等也按此协方差改变，得到块阵的 Schur 补非负后令 $\epsilon\downarrow0$。该微扰是额外的独立叶方差，不改 (4) 的适用性。

对任意子集 $J$，记 $F_J(z,t)$ 是只乘 $J$ 内因子的共同平移配分。取
$$
    V_{ij}(z,t)=\frac1{F_I(z,t)}
        \sum_{\gamma:i\leadsto j}C_\gamma F_{I\setminus V\gamma}(z,t).
$$
其中 $\gamma$ 为简单路，$C_\gamma$ 是各步的 $C$ 元乘积。为免混淆，$V\gamma$ 表路的点集。新方差为零时 $V=R$。确实，沿横向取两枚位移导数后，位移的一阶导数各留一枚横向高斯腿，按 Wick 展开只能互连，不能接向与其垂直的 $y$。各内点的两种次序抵消平方的二分之一，剩下正是上述路和。同点时由二阶导数直接给零步项。

以后每加一次公共方差，$C_\gamma$ 不动，分子分母各解同一径向热方程，故 $\dot V=\mathcal L V$。因此 (7) 可将 $D$ 换成 $V$，所有起始子树上 $V-U=0$，在直和及随后的公共热流中保持 $V-U\succeq0$。取 $z=0$ 即得 (8)，再由连续性处理零方差。这里不能在一份被禁的公共增量之后把其祖先的新开路步任意恢复，那时 $C_\gamma$ 不再固定。
