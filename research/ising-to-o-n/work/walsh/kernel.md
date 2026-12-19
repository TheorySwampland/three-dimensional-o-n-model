# 有效圆周核的红外界与对数尺度的弱增边

本文将[固定衰减核](tail.md)中新增边的最大长度从接近板距减到板距对数的固定幂。相邻顶层辅助角的作用面片互相交叠，用许多互不相交的小自由盒传递角相关。

## 一个带 Fourier 系数的红外界

令 $k$ 为严格正的连续圆周核，
$$
 k(t)=\sum_{j\in\mathbb Z}\lambda_j e^{\mathrm i jt},\qquad
 \lambda_j=\lambda_{-j}>0,\qquad
 \sum_j\lambda_j<\infty,\quad k_* =\min k>0,\quad
 D=\sum_j\frac{(\lambda_{j+1}-\lambda_j)^2}{\lambda_j}<\infty.
$$
在偶数边长至少为六的二维周期方格上，每条最近邻边的权为 $k(\theta_x-\theta_y)^m$，$m\ge1$ 是并联份数。各点用均匀概率角。则
$$
 \boxed{\quad 1-\langle\cos(\theta_x-\theta_y)\rangle
 \le\frac{C}{m}(1+D/k_*)\log(2+|x-y|) .\quad}                       \tag{1}
$$
距离取环面上的最短代表。正交扰动的另一个用途是[一般多项式的高斯支配](../embedding/polynomial.md)，下述证明只取二阶变分。

取 $\Phi(\theta)_j=\sqrt{\lambda_j}e^{\mathrm i j\theta}$，视为共轭对称序列的实 Hilbert 空间中向量。核是内积。取有限秩反对称矩阵 $A_M$，在 $|i|,|j|\le M$ 时令
$$
 (A_M)_{ij}=\frac{\lambda_j-\lambda_i}
                    {2\sqrt{\lambda_i\lambda_j}}\mathbf1_{|i-j|=1},
$$
其它分量为零。它保持共轭对称。直接相乘有
$$
 \begin{aligned}
 \langle\Phi(\theta),A_M\Phi(\phi)\rangle
 &\longrightarrow (\cos\theta-\cos\phi) k(\theta-\phi),\\
 \sup_{M,\theta}\|A_M\Phi(\theta)\|^2&\le D .
 \end{aligned}                                                       \tag{2}
$$
第一行中 $\lambda_j$ 给 $\cos\theta$，$-\lambda_i$ 给 $-\cos\phi$，收敛一致。第二行对每行至多两项用 Cauchy，再用 $\lambda_j=\lambda_{-j}$。

给各点的 $\Phi(\theta_x)$ 分别施加正交变换 $U_x$，只作用于所选有限维子空间。相应积分在 $U_x$ 全相等时取最大。有限个正交群的乘积紧，取最大值点中使 $U_x\ne U_y$ 的边数最少的一个。若还有这样的边，沿该边中垂面作周期键反射，跨面核是向量的 $m$ 次张量幂内积。左右两半 Cauchy–Schwarz 迫使各自反射复制后也为最大值点。复制内部不同边数较少的一半便得到矛盾。无需所有变形后的核逐点正，复制后的积分是范数平方，最大值至少为原配分函数。

令 $U_x=\exp(t u_x A_M)$，$u$ 为任意实函数。在 $t=0$ 处，一阶对数读数按 (2) 一致趋于 $m\sum_{xy}(u_y-u_x)(X_x-X_y)$，$X_x=\cos\theta_x$。由 $\langle\Phi,A_M^2\Phi'\rangle=-\langle A_M\Phi,A_M\Phi'\rangle$，二阶对数导数的负值至多为
$$
 m\sum_{xy}(u_y-u_x)^2\left[D/k_*+
 \left(\frac{\langle\Phi(\theta_x),A_M\Phi(\theta_y)\rangle}
 {k(\theta_x-\theta_y)}\right)^2\right].
$$
由积分在零处二阶导数非正，除以 $m^2$ 再取 $M\to\infty$，得到
$$
 \left\langle\left(\sum_{xy}(u_y-u_x)(X_x-X_y)\right)^2\right\rangle
 \le\frac{4+D/k_*}{m}\sum_{xy}(u_x-u_y)^2 .
$$
取 $(-\Delta)u=\delta_x-\delta_y$，右侧的 Dirichlet 和至多为 $C\log(2+|x-y|)$，由[二维频率求和](finite/anchor.md#粗面上的固定点)得到。左侧由全局旋转对称等于 $1-\langle\cos(\theta_x-\theta_y)\rangle$，即得 (1)。

## 归一化小盒产生的核

令 $S$ 是任一有限零场铁磁 XY 图上一组自旋的向量和。取 $V=\mathbb E|S|^2>0$、$v=V^{-1/2}$、$R=v|S|$。两个单位方向 $s,t$ 同时以强度 $v$ 作用于这组点。积分小图后所得归一化角核为
$$
 k(\theta_s-\theta_t)=
 \mathbb E e^{v(s+t)\cdot S}
 =\mathbb E I_0(R|s+t|),\qquad
 \lambda_j=\mathbb E I_j(R)^2 .
$$
这是按 $S$ 的整体角积分，$I_j$ 是修正 Bessel 函数。这个核满足 (1) 且所需常数一致。事实上 $k_*\ge1$，由[零场磁窗的次高斯界](finite/pencil.md)有 $\Pr(R>u)\le 4e^{-c u^2}$，只需对两分量分别应用。故 $\sum\lambda_j\le\mathbb E e^{2R}\le C$，而 $\lambda_1\ge\mathbb E R^2/4=1/4$。

对 $j\ge1$，
$$
 \frac{\lambda_j^2}{\lambda_{j+1}}
 \le\mathbb E\left[I_j(R)^2
              \left(\frac{I_j(R)}{I_{j+1}(R)}\right)^2\right]
 \le C\mathbb E\left[I_{j-1}(R)^2+R^2 I_j(R)^2\right].
$$
第一步为 Cauchy，$R=0$ 时首个期望的被积项可按右极限取值。第二步用 $I_j/I_{j+1}=2(j+1)/R+I_{j+2}/I_{j+1}$ 和 $I_{j+1}\le R I_j/(2j+2)$，后式由级数直接给出。交换相邻指标的比值 $\lambda_{j+1}^2/\lambda_j$ 也至多为 $\mathbb E R^2 I_{j+1}(R)^2$，此时允许 $j=0$。剩下 $\lambda_0^2/\lambda_1\le C$。这些界求和给 $D\le C\mathbb E[(1+R^2)e^{2R}]\le C'$。

## 缩短增边的最大长度

沿用[固定核定理](tail.md#结论)的极大长度 $n$、面压强 $d_l,d_l(t,B;p)$ 及 $s_n,x_n,a_n$。本节选 $p\in(0,1/2)$ 及任意固定 $\gamma>1/(1-2p)$。取整数 $r,h$ 使 $r\to\infty$、$h\to\infty$、$a_n r^{5/2}\to0$、$h^p r^{p-1/2}\to0$，并要求 $h r=o(\log^\gamma(2n))$。例如
$$
 r=\left\lfloor\min\{a_n^{-1/4},\log\log(16n)\}\right\rfloor,
 \qquad h=\lceil\log(2+r)\rceil
$$
在 $a_n\to0$ 的序列上可用。取最大整数 $K$ 使 $B=2^K h r\le\log^\gamma(2n)$，于是 $K\to\infty$ 且 $B\asymp\log^\gamma(2n)$。令
$$
 t_n=C_p\left[h^p r^{p-1/2}
              +\sqrt{\log(2n)}\,B^{p-1/2}\right]\longrightarrow0 .
$$

**定理。** 在 $n/2-1\le l\le n$、充分大的上述极大长度，有
$$
 \boxed{\begin{aligned}
 0\le d_l-d_l(t_n,2B;p)
 &\le C s_n\left[(a_n r^{5/2})^{1/3}
                  +h^{-2}+\frac1{\log(2n)}\right]\\
 &\quad+\frac C{n^2}[1+\log(1+x_n)] .
 \end{aligned}}                                                        \tag{3}
$$
特别地，在 $x_n\to\infty$ 的上述序列上，右侧是 $o(s_n)$。若只要求每点总强度趋零，则对每个 $\gamma>1$ 都可先取充分小的 $p>0$。临界刚度无界将给出一列在这些微弱有限范围扰动下仍有面积尺度 $c s_n$ 的压强差。

### 顶层的取法

在横向周期柱上先作有限体积证明，周期为 $L B$。$L$ 为 $2\lceil n/B\rceil$ 的整数倍，取充分大。沿用[高斯精度矩阵](tail.md#相关的二维高斯变量)的全部 $0\le k<K$ 层和各层之间的树边，最高层标签仍由边长 $B$ 的标准分块编号。仅将**最高层**每个标签的作用区域换成从其块起向两轴正方向各取两块的 $2B\times2B$ 方形。于是每个点多属于三个最高层标签，每个次高层子块仍只接到它原来的父标签。各树之间没有精度矩阵边。

记 $R_* =\lfloor B/(H\log(2n))\rfloor$，其中 $H$ 是充分大的固定常数。取一张边长 $8R_*$ 的小面，内嵌在以其中心附近为中心、边长 $C_3 R_*$ 的三维自由盒内，$C_3$ 固定且充分大。用 $V$ 表示此小面总自旋的零场二阶矩。由[小片下界](tail.md#小片上的磁场增压)的证明，$V\ge c R_*^{5/2}$。改取最高层的
$$
 v_*=V^{-1/2},\qquad D_*= B^2 V/(A_0 R_*^2).
$$
这里 $D_* v_*^2\asymp H^2\log^2(2n)/A_0$。在每片最高层区域铺入至少 $c B^2/R_*^2$ 个这样的不交小盒，单独施场时每盒至少给 $\log(1+v_*^2 V/4)$ 的增压。故[条件半径估计 (9)](tail.md#不需要所有半径同时大)仍成立，最高层的右侧可取 $C\exp[-c H^2\log^2(2n)]$。下层估计完全不变。

在证明[逐点核上界 (7)](tail.md#相关的二维高斯变量)时，将最高层对角的下界取为 $cB^2\sqrt{R_*}/A_0$。这个下界至多为上一层的八倍，因为 $R_*/R_{K-1}=O(K/[h\log(2n)])$。对于最低公共祖先严格低于顶层的项，原证明原样成立。涉及顶层公共祖先的项按同样的路径几何和，至多为
$$
 C/(B^2\sqrt{R_*})\le C\sqrt{\log(2n)}\,B^{p-1/2} k_p(x-y)
$$
在 $|x-y|_\infty\le2B$ 时成立。每个点所属最高层标签至多四个，只增常数。两点若距离超过 $2B$ 则没有任何同树项。故真实新增核逐项被 (3) 的目标支配。

### 积分低层标签

令 $\mathcal E$ 为顶层全部半径至少为 $v_*$ 的事件，$M=(LB)^2$。逐个使用条件概率，得
$$
 \log\nu(\mathcal E)\ge -C(M/B^2)\exp[-cH^2\log^2(2n)] .
$$
这里 $\nu$ 是[径向重加权律](tail.md#不需要所有半径同时大)。在此事件下对其它层的条件估计仍然有效，因为事件只涉及顶层。将[释放树证明](tail.md#释放树上的标签)的 Jensen 步改为先限在 $\mathcal E$ 上，再用条件期望。仍把每一个半径截为不大于其参考值，此时顶层恰为 $v_*$。未到达顶层的树边的倒强度期望和仍为 $O(h^{-2})$。由最高层 $D_*v_*^2\asymp H^2\log^2(2n)/A_0$，最后一条树边的倒强度期望至多 $C/[h K H\log(2n)]$，被 (3) 的 $C/\log(2n)$ 吸收。

故至全部顶层角仍固定、低层全已释放为止，只付出 $C T[h^{-2}+1/\log(2n)]$ 及 $O(Mn^{-4})$ 的混合压强误差，其中 $T$ 为原图全钉曲率。顶层全固定时到对面的曲率仍不超过 $T$。到此为止的操作都可在给定半径后先作角积分估计，再以条件径向律平均。

### 在顶层使用二维红外界

顶层方格每隔 $d=\lceil n/B\rceil$ 个格步，在两个坐标都是 $d$ 的倍数处保留一个固定点。令 $m_i$ 为仅保留这些点固定、对面自由时，顶层其余点 $i$ 的零角方向磁化。在给定上述截断半径后，有
$$
 1-m_i\le C/(H^2\log(2n)).                                              \tag{4}
$$
先仅保留离 $i$ 最近的一处固定，其余改为自由。然后删去低层所有耦合和大量原边。具体地，记标准边长 $B$ 的块为 $C_j$。对于两种正向粗边 $(j,j+e_a)$，$a=1,2$，在 $C_{j+e_a}$ 内分给该边一半的面积。每个标准块恰须分给两条边，分成两个矩形即可。在各自矩形中各摆同样数量 $m\ge c (B/R_*)^2$ 个上述三维小自由盒，使不同盒不交。只保留盒内原边及小面到这条粗边两端标签的强度 $v_*$ 的耦合。由顶层的交叠方式，每个小面都在两端的作用区域内。

这些删除只使磁化减小，因全部增边均为铁磁。积分掉各小盒后正是 (1) 的二维模型，最近一处固定时的磁化就是全部自由时相应两点的点积。由小盒角核的一致界、$m\ge cH^2\log^2(2n)$ 和 $d\le 2n$ 得 (4)。

现在对剩余顶层角用[同时释放估计 (1)](../continuity/release.md#有限图上的同时释放)。由 (4)，相应单点端角曲率至少为 $cH^2\log(2n)$，故取 $H$ 充分大，损失至多
$$
 C T/\log(2n)+CM n^{-4}.
$$
最后至多 $M/n^2$ 个预留点一起释放，按[行列式比较](finite/block.md#两组端点)另付 $C M n^{-2}[1+\log(1+n^2T/M)]$。

两面分别估计再合并，如[固定核证明](tail.md#两面和热力学极限)。给定参数，先在固定纵向延伸下送横向周期至无穷。有限范围耦合切开周期侧壁时只改动边界带，压强差除以面积消失。原图的归一化扭转曲率在此极限下同样趋于 $s_l$，见[固定端角的极限](finite/anchor.md#取极限与纪录)。再送自由延伸至无穷，面内增边及非负场的极限可用自由穷竭插值和硬钉一致逼近，仍得指定极限次序下的读数。于是 $n^2s_l\le C x_n$ 给出 (3)。
