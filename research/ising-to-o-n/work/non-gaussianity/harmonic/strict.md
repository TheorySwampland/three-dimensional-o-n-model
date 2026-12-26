# 主空间有谱隙时允许任意混合的有号收缩

**研究推导，待复核。** 取[全层间收缩](blend.md)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W 和可积二荷纪录及共同子列。以下允许层边把主磁窗送到余空间，也可把余空间送回主磁窗。

## 结论

取任意固定 $m\ge2$ 份独立单层读数，合并为 $Y$。设 $\mathcal B$ 为其上的任意实对称收缩，层对角块 $\mathcal B_{ii}=0$。$\Pi$ 将各层各色的空间分量投到主磁窗 $v$，令 $P=I-\Pi$，$C=\Pi\mathcal B\Pi$ 限在 $\Pi$ 的像上。假定有固定 $\epsilon>0$ 满足
$$
                    C\preceq(1-\epsilon)I .
$$
不限制 $\mathcal B$ 本身是否有正一特征值。写
$$
      W_{\mathcal B}=\tfrac12 Y^{\mathsf T}\mathcal B Y,\qquad
      T=\lim_R \mathcal K^{1/2}\mathcal B\mathcal K^{1/2} ,
$$
$\mathcal K$ 在所有层和颜色上取单层单轴协方差 $K$，包括主模。按[平方谱截断](layer.md#层和空间)取矩阵元收敛的子列，夹心极限在 Hilbert–Schmidt 范数成立。有
$$
      \boxed{\qquad
          \mathbb E e^{W_{\mathcal B}}
                    \longrightarrow \det{}_2(I-T)^{-1/2}.
             \qquad}                                                \tag{1}
$$
在左侧对 $\mathcal B$ 取任意固定阶的混合方向导数仍可过极限，方向矩阵要实对称、层对角块为零、范数有界且相应夹心阵有极限。这里允许 $\mathcal B$ 在收缩边界上，只取在该点的导数。

## 高模式的大偏差

令 $H_R=\tau^{-1}\log^2(1/\tau)$。对每个固定 $L,b>0$，可取固定充分小的相对胞径 $\delta>0$，以 $F$ 表逐胞投到 $v$ 限制的正交投影，在各层各色上相同。则对充分大 $k$、$k\le H_R$，一致有
$$
  \Pr\left\{\left|W_{\mathcal B}
                -\tfrac12(FY)^{\mathsf T}\mathcal B(FY)\right|>bk\right\}
                                                    \le e^{-Lk}.
                                                                    \tag{2}
$$
写 $D=I-F$，先取独立两层 $Y_1,Y_2$，令 $Z=\langle DY_1,DY_2\rangle$。对 $p=2\lceil k\rceil$ 和任意固定小 $\alpha>0$，可使
$$
                         \|Z\|_p\le\alpha k .
$$
确实[未放大两层的高模式 (2)](../onset/tail.md#结论)能使 $|Z|>\alpha k/2$ 的概率至多 $e^{-L_* k}$，$L_*$ 任意固定大，因为 $H_R$ 在该文范围内。又 $\|Z\|_{2p}\lesssim p$，由[重叠小指数矩](../largefield/center.md#同一图或两份独立图上的重叠)及张量投影。后一项是因 $Z$ 的 $2p$ 阶矩为该层 $2p$ 阶矩张量投影后的范数平方。由 Cauchy，所删尾部在 $p$ 阶范数中花费至多 $C p e^{-L_* k/(2p)}$，选 $L_*$ 即可。

故对任一层间收缩 $A$，
$$
 \begin{aligned}
      \|\langle D Y_1,A Y_2\rangle\|_p
       &\le\|Z\|_p^{1/2}\|\langle Y_1,Y_2\rangle\|_p^{1/2}
             \lesssim\sqrt\alpha\, k .
 \end{aligned}
$$
在 $p$ 阶张量积中用 Cauchy 即得，对第二层再加 $F$ 仍成立。按固定层数合计，取 $\alpha$ 足够小，用 Markov 得 (2)。

## 低模上的谱隙

取 $0<\gamma<1$ 使 $K|_{v^\perp}\preceq(1-\gamma)I$，置
$$
                      \Theta=\Pi+(1-\gamma/N)P .
$$
有一致的 $c>0$ 满足
$$
                      \Theta^{1/2}\mathcal B\Theta^{1/2}
                                           \preceq(1-c)I .
$$
否则有单位列 $w$ 使二次型趋一。由收缩知 $\|P w\|\to0$，则二次型上极限至多 $1-\epsilon$。同理 $\mathcal K$ 的夹心阵也有正端谱隙。因而
$$
     \tfrac12(FY)^{\mathsf T}\mathcal B(FY)
                   \le\tfrac{1-c}2\|\Theta^{-1/2} F Y\|^2 .
$$
对 $F$ 像中的任意单位列 $w$ 和 $t=O(\sqrt k)$，有
$$
      \log\mathbb E e^{t\langle w,\Theta^{-1/2} F Y\rangle}
                       \le t^2/2+C_\delta t^4\tau^2=t^2/2+o(k)
$$
一致于 $k\le H_R$。因为 $\Theta^{-1/2}$ 保持 $F$ 的像，固定胞上每层的系数逐点受 $C_\delta v$ 控制，故可用[单层有号方向的谱隙 (4)](../continuation/response/ising.md#保留任一分量的空间谱隙)，再由各层独立相加。

先取 $b$ 充分小，再用 (2) 的 $\delta$。在 $F$ 的像中取充分细的固定球面网，基数一致有界。若 $W_{\mathcal B}>k$ 且 (2) 的例外没有发生，则某个网方向必须读到至少 $(1+c')\sqrt{2 k}$，其中 $c'>0$ 固定。用该值作 $t$，得到
$$
              \Pr\{W_{\mathcal B}>k\}\lesssim e^{-(1+c'')k}
                         \qquad (1\le k\le H_R)                     \tag{3}
$$
其中 $c''>0$，有限多个小 $k$ 增大常数即可。正端谱隙只用于低模式，故不必排除负一特征值。

## 超过截断的部分

存在固定 $a>0$ 使
$$
           \mathbb E e^{(1+a\tau)W_{\mathcal B}}
                                    \lesssim \eta^{-mN/2}.           \tag{4}
$$
用[复高斯收缩的全局界](fock.md#旋转的错位)处理 $\sqrt{1+a\tau}\,Y$，只须上控
$\mathbb E e^{(1+a\tau)\langle Y_1,Y_2\rangle}$。这是[全耦合处的小超额 (9)](turn.md#一个有小超额的水平)与[全耦合压强](terminal.md)的直接推论。

令 $Q$ 为固定 $l$ 个方向的插入之积，各因子形如 $W_A$。对 $p\ge1$ 有 $\|Q\|_p\lesssim_l(1+p)^l$，由逐层的重叠小指数矩和张量 Cauchy。故在 $W_{\mathcal B}>H_R$ 上，
$$
 \begin{aligned}
    \mathbb E e^{W_{\mathcal B}} |Q|\mathbf1_{W_{\mathcal B}>H_R}
      &\le e^{-a\tau H_R/2}\,
             \mathbb E e^{(1+a\tau/2)W_{\mathcal B}} |Q|\\
      &\lesssim_l e^{-a\tau H_R/2}\eta^{-mN/2}\tau^{-l}\to0 ,
 \end{aligned}
$$
用 Hölder 取第一指数 $(1+a\tau)/(1+a\tau/2)$。余下区域由 (3) 与 $Q$ 的高矩得一致可积。

## 有限模式极限

按单层的本征坐标先截取前若干模。对 $W_{\mathcal B}$ 及每个 $W_A$，删去这段外的项所致二次均值误差由夹心阵的平方尾控制。确实各边两端相互独立，且原图均值为零，所以不同无向层边正交，单边的二次矩正是该边夹心阵的范数平方。有限组正极限特征值上的磁读数有联合高斯极限，零极限模式可忽略。因此所有这些量有联合极限，等于相应的高斯二次型。此处每个矩阵的层对角块均为零，所以确定的迹扣除恒为零。

对高斯信号再作同样的有限模式逼近，正端谱隙使得所有形式的 $e^{W_{\mathcal B}}Q$ 在高斯情形一致可积。具体地，对 $\mathcal B$ 的系数先取略大于一的常数，另外每个方向可加充分小的固定实参数。行列式的对数在扣去一次迹以后，由夹心阵的平方范数和正端谱隙一致控制。取极限得到正则行列式及其相应导数。结合格点的一致可积性，证明 (1) 和导数公式。
