# 固定一个出口后的横向比较

设 $V$ 为有限图，$z_i$ 为单位圆自旋，先验独立均匀，作用为
$\sum_{i<j}J_{ij}\operatorname{Re}(z_i\bar z_j)$，所有 $J_{ij}\ge0$。取一点 $s$，整体旋转使 $z_s=1$。记 $I=V\setminus\{s\}$，在 $I$ 上得到实外场 $h_i=J_{is}\ge0$ 的铁磁 XY 律 $\mu$。令 $X_i=\operatorname{Re} z_i$，$Y_i=\operatorname{Im} z_i$，
$$
 G_{ij}=\mu(z_i\bar z_j),\qquad m_i=\mu(z_i)=G_{is},\qquad
 T_{ij}=2\mu(Y_iY_j)\quad(i,j\in I).
$$
这里 $G$ 也等于未固定前的零场点积核。以下为研究推导。

## 一个半正定且逐项非负的差

在上述假设下，
$$
 \boxed{\quad
 T-(G_{II}-mm^{\mathsf T})
   =\operatorname{Cov}_\mu(Y,Y)-\operatorname{Cov}_\mu(X,X)
   =\big(m_i m_j-\mu(z_i z_j)\big)_{ij}\succeq0 .
 \quad}                                                               \tag{1}
$$
差矩阵的每个元素也非负。两个等号均用到复共轭对称性。

为证符号，给未归一配分乘 $\exp(\sum_{i\in I} b_i z_i)$ 后再积分，记为 $F(b)$。按[两出口删除中的实稳定逼近](port-circle.md#一个两变量行列式)，以
$$
   \prod_{i<j}
   (1+J_{ij} z_i/(2k z_j))^k(1+J_{ij}z_j/(2k z_i))^k
       \prod_{i\in I}(1+b_i z_i/k)^k
$$
代替被积函数，其中 $z_s=1$。所有 $z_i$ 在开下半平面且 $b_i$ 在开上半平面时，清去分母后的多项式不为零。确实两个下半平面数之比不能是负实数，上、下半平面各一数的乘积也不能是负实数。将 $z_i$ 换成 $-z_i$ 可统一到开上半平面。对各个 $z_i$ 抽取用于清分母的次数，微分和实数特化保持实稳定性或给零。抽取所得的配分 $F_k(b)$ 有非负系数，而且常数项严格正，故实稳定。它及其固定阶导数在复紧集上一致收敛到 $F$ 及相应导数。

用非负系数实稳定多项式的齐次化仍实稳定这一性质，$-\log F_k$ 的 Hessian 在零点半正定。这里给出所用推理。若 $P=F_k$ 的总次数为 $d$，齐次化 $H(x,t)=t^dP(x/t)$ 在正正交象限每个方向双曲，因而在边界方向 $(0,1)$ 也双曲，因为 $H(0,1)=P(0)>0$。于是对任意实 $v$，$u\mapsto H(v,u)$ 只有实根。反序后 $\lambda\mapsto P(\lambda v)$ 也只含实根，故 $(\log P(\lambda v))''|_{\lambda=0}\le0$。齐次化性质也可直接由双曲锥看出。取方向 $(e,0)$，其中 $e$ 逐项正。由 $P$ 实稳定，$H$ 沿此方向双曲，最后一坐标为零的基点可由连续性处理。$H(e,0)>0$，且从 $(e,0)$ 沿线段至 $(0,1)$ 全程 $H>0$，故 $(0,1)$ 属于同一双曲锥。

逐项符号可另由二变量特化得到。固定 $i\ne j$，将其余变量置零，写 $P(b_i,b_j)=P(x,y)$。对 $\operatorname{Im} y>0$，$x\mapsto P(x,y)$ 没有开上半平面根，且 $P(0,y)\ne0$。从根的倒数和得
$\operatorname{Im}\big(P_x(0,y)/P(0,y)\big)\le0$。取 $y=\mathrm i\epsilon$ 后令 $\epsilon\downarrow0$，即得 $\partial_x\partial_y\log P(0,0)\le0$。对角元由前一段得到。最后送 $k\to\infty$，用 $\partial_i\partial_j\log F(0)=\mu(z_i z_j)-m_i m_j$，即得 (1)。

## 删去其余出口的充分条件

令 $V=D\sqcup S$，$s\in S$，$B=S\setminus\{s\}$。对核 $K$，写 $K/K_{BB}=K_{DD}-K_{DB}K_{BB}^{-1}K_{BD}$，$B=\varnothing$ 时取 $K_{DD}$。上述各核在要取逆的子空间上正定，因有限图角度有处处严格正的密度。对每个实 $w\in\mathbb R^D$，
$$
  \boxed{\qquad
  w^{\mathsf T}(G/G_{SS})w
       \le w^{\mathsf T}(T/T_{BB})w .
  \qquad}                                                             \tag{2}
$$
事实上先拟合 $z_s$ 得 $G_{II}-mm^{\mathsf T}$，再拟合余下的 $B$。由 (1)，每个固定拟合系数下的二次型都有所写比较，取下确界即可。因而若能对 $w\ge0$ 证明右端不超过自由删除核 $w^{\mathsf T}G^D w$，就得到所需的[正源删除式](port-circle.md)。此处剩下的是一个实横向核的比较，仍允许 $B$ 上的预测系数出现任意符号。

$T$ 另有两个直接读数。其一，由全体角度同转的分部积分，
$$
                    T h=2m.
$$
其二，由[普通开迹展开与削弱](probe-mirror.md#披露后的精确读数)，
$T_{ij}$ 是 $i,j$ 两腿在普通配对中不经过 $s$ 相连的质量。确实，两个 $Y$ 外腿若不彼此相连而接到 $s$ 的场腿，则因 $Y$ 方向正交于实外场而贡献为零。若彼此相连，指定 $Y$ 方向的读数是点积读数的一半。故
$$
          0\le T_{ij}\le G^{I}_{ij}
$$
逐项成立，右端为单删 $s$ 后的自由核。这个逐项界可处理 $B=\varnothing$ 和 $w\ge0$，但不直接给出对 $T/T_{BB}$ 的剩余比较。
