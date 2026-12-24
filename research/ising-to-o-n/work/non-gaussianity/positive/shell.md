# 两条同窗远臂的错位切口上界

**研究推导，待复核。** 用[一枚普通腿](clock.md)的三维最近邻、单位球面、固定有限 $N\ge3$、周期磁化率端点 $\beta_*$、W、同列可积二荷牛顿纪录及 $a_2>0$。内外尺度 $L,R$，先送热力学极限，再固定 $L$ 送 $R$，最后送 $L$，下文合写这几步为格距极限。各处的上极限可在任意进一步子列使用。$F=[f]_L$ 是内尺度光滑概率窗，$W=\sqrt{g_L}w_R$，$V(o,w_R)=1$。实桥端为 $\sqrt2$ 乘单位球面实色。设
$$
       d=\overline a_2,\qquad c_a=H_2(0,a),\qquad
               b(a)=\frac{c_a}{a_2}\,a_{\rm sh},\qquad
       a_{\rm sh}=\alpha\int\frac{\psi(x)}{|x|}\,dx>0 ,
                \quad \alpha=1/\sqrt2 .
$$
用[远壳](../arrival/ring.md#结论)的 $k$ 份测试 $v^{(k)}$，$\lambda_i=v^{(k)}(i/L)/(L^3 b_L)$。壳半径倍率取 $4^{j+j_0}$，$j_0$ 足够大。令 $\nu_{r,j}$ 为[新增短边](detour.md#一条新增边的读数)的测度，在 $r$ 条 $F\to W$ 普通桥上插 $j$ 条有编号的 $i\leftrightarrow i+a$ 边，带权 $\lambda_i$ 求和。$a\ne0$ 固定。特别 $\nu_{r,0}=\pi_r$，$\|\pi_1\|\to1,\ \|\pi_2\|\to d\ge1/2$，见[单点和平均 (1)](slope.md#结论)。

## 结论

对每个 $t\ge0$ 有
$$
 \boxed{\begin{aligned}
      \lim_{k\to\infty}\limsup
           \left|\sum_{j\ge0}\frac{t^j}{j!}\|\nu_{1,j}\|
                 -e^{t b(a)}\right|&=0,\\
      \limsup_{k\to\infty}\limsup \|\nu_{2,1}\|
                                      &\le 2d\,b(a).
      \end{aligned}}                                                \tag{1}
$$
极限内用的是新增边的未归一配分，特别第二式相对于两条桥的总质量给出与两份单桥相同的一侧上界。这里不假定错位切口是原图的一枚真实时间，也不需要负强度的新增铁磁边。

## 单臂的两个矩

记 $S$ 为[短边读数](detour.md#一条新增边的读数)。先证每个固定 $p\ge1$，
$$
              \int S^p\,d\pi_1-\|\nu_{1,p}\|\longrightarrow0
                              \qquad\text{在每个固定 }k .          \tag{2}
$$
按 (1) 的格路展开，中心距大于 $2b_a+2$ 的项逐一相同。新增边表里近对项趋零，由[实色换标记](detour.md#移动实色标签)中碰撞中心的界，全部换色边限于开放链即可。在 $S^p$ 中取有近对的项，在 $\mathcal E_L$ 上其和至多为
$$
              C_{p,a}\big(\max_i\lambda_iD_i^{\rm op}\big) S^{p-1}.
$$
最大值在此事件上一致趋零，补集由[重数尾 (2)](detour.md#一条新增边的读数)略去。由 $p=1$ 起归纳及[有限阶上界 (5)](detour.md#转为两根实色的展开)即得 (2)。

单枚边的质量恰为
$$
      \|\nu_{1,1}\|
          =\tfrac12\sum_i\lambda_i
                   \langle z_i z_{i+a}\bar z_F\bar z_W\rangle ,
                 \qquad z=s^1+\mathrm i s^2 .
$$
两个方向都已计入。右边的两个复配对各比插一枚无额外系数的实边多因子二，因实端原只在 $F,W$ 各带 $\sqrt2$。用[一个错位切口 (4)](../arrival/offset.md#从光滑内窗出发)，格距极限为
$$
                 \frac{\alpha c_a}{a_2}\int v^{(k)}(X)p_f(X)\,dX ,
                   \qquad p_f=G*f,\quad G(X)=1/|X| ,
$$
再送 $k$ 趋于 $b(a)$。

两枚有编号边的质量按沿开放链先后顺序分开。内壳中心 $i/L\to X$，外壳中心 $j/L\to Y$，倍率分别为 $B,D$，$C=D/B\ge8$。两种先后次序的和由[错位切口 (5)](../arrival/offset.md#从光滑内窗出发)上控。具体去掉 $\lambda_i\lambda_j$，除以 $g_L^2$ 后上极限至多为
$$
      c_a^2 G(Y-X)p_f(X)+O_f\big(1/(BD\sqrt C)\big) .
$$
因为每次指定接法多了两枚复配对端的单位，与真实边相比两次有四倍，故该页的六腿上界在这里除以四。反序另付 $O(1/D^2)$ 已并入误差。放回两个壳测试，暂不计 $k^{-2}$，得
$$
                    b(a)^2+O_f(B^{-1}+C^{-1/2})
$$
的上界，用了 $G(Y-X)=G(Y)(1+O(1/C))$。这计算的是给定两个编号各自的壳，交换两个编号的壳选择还要再计一次。

同壳与相邻壳的贡献每对壳一致有界。直接用[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)对上面两种顺序的平面六腿表逐对抽取。$F$ 接壳点付 $O(\sqrt{g_L}/B)$，$W$ 接壳点付 $O(\sqrt{g_L})$。$F$ 接 $W$ 时还需两条跨中心线，其余项至少一条。格距极限后相应的积分由
$$
                 C_f\big(G(X-Y)^2+G(X-Y)/B\big)
$$
控制，固定格移不影响极限，近对角用向内指数 $\rho<3/2$ 的平方一致可积性。两枚壳测试与此核积分由缩放有常数上界。因此按 $k^{-2}$ 对全部壳对求和，
$$
               \limsup_{k\to\infty}\limsup\|\nu_{1,2}\|
                                                       \le b(a)^2.
$$
结合 (2) 和一阶式，$\int |S-b(a)|^2\,d\pi_1$ 在这两步极限趋零。任意固定阶的上极限在 $k$ 充分大时一致有界，因 (2) 右边的质量由[双重极限的矩界 (9)](detour.md#两种次序的用途)控制。故每个固定 $p$ 有 $\|\nu_{1,p}\|\to b(a)^p$。在格距极限前及之后分别用[有限图尾 (5)](detour.md#转为两根实色的展开)及 (9)，在两倍所需强度下控制级数尾，得到 (1) 第一式。

## 正边和横向差分

取平面 $s^1,s^2$，再取 $Z=s^3$，均为实际分量。令 $T=\operatorname{diag}(1,1,-2,0,\ldots)$ 及
$$
 \begin{aligned}
       \mathcal A&=\sum_i\lambda_i
           \big[s_i^1s_{i+a}^1+s_i^2s_{i+a}^2-2 Z_i Z_{i+a}\big],\\
       \mathcal B&=\sum_i\lambda_i(Z_i-Z_{i+a})(Z'_i-Z'_{i+a}).
 \end{aligned}
$$
在一般 $N$ 下为实现这个无迹作用，先加的是作用于**全部轴**的正边。对每个第三轴以外的横向坐标也须消去这份正边。具体取独立标准实正态 $\xi_{i,b}$，$b=3,\ldots,N$，$c_3=3$、$c_b=1$ 对 $b>3$。在原图加入
$$
 \begin{aligned}
       \mathcal H={}&t\sum_i\lambda_i s_i\cdot s_{i+a}\\
           &+\sum_i\sum_{b=3}^N
              \left[\sqrt{t c_b\lambda_i}\,\xi_{i,b}
                       (s_i^b-s_{i+a}^b)
                   -\tfrac12 t c_b\lambda_i
                                  \big((s_i^b)^2+(s_{i+a}^b)^2\big)\right].
 \end{aligned}
$$
第二个和遍历全部格点 $i$ 和 $3\le b\le N$。两份表共用正态数时，退火后的合并指数为
$$
          t\big(\mathcal A+\mathcal A'+
                   \textstyle\sum_{b=3}^N c_b\mathcal B_b\big),
$$
$\mathcal B_b$ 用两份表的第 $b$ 轴，$\mathcal B_3=\mathcal B$。

在每份实场下令 $Z_j=\langle z_F^j\bar z_W^j e^{\mathcal H}\rangle/j!$。正边和各点横向负二次作用允许用[平面荷源锥管](../../continuity/cone-source.md#两个独立荷源及定向作用)，故 $Z_2 Z_0\le Z_1^2$。把
$$
            d\nu_r(t)=\sum_{j\ge0}\frac{t^j}{j!}d\nu_{r,j}
$$
只用于在指定开放链上插入新边。按[横向场的配对](../reconnect/degree.md#共同轴的次数)，每份读完开放链以后，全部未读正边及其它场留在含半径的余图，均保留原来指数，$j!$ 已由 $Z_j$ 内的同号接法消去。这里有限图的指数展开绝对可积。两份表上对正态场平均，左边给定两份路径后，各个 $\mathcal A$ 的余图均值由无迹为零，各 $\mathcal B_b$ 亦为零。按 Jensen 即得
$$
 \boxed{\quad
        \|\nu_2(t)\|
           \le\iint
              \left\langle\exp(t\mathcal J)\right\rangle_{q,q'}
                               d\nu_1(t)\,d\nu_1(t),
        \qquad
        \mathcal J=\mathcal A+\mathcal A'
                                +\sum_{b=3}^N c_b\mathcal B_b .
        \quad}                                                      \tag{3}
$$
特别不需要单张图中带 $T$ 的奇数圈有正号。先读开放链、再对余图用 Jensen 避开了此问题。

## 余图项和回到两臂

在 (3) 右边的测度上，
$$
         \lim_{k\to\infty}\limsup\int\mathcal J^2=0,\qquad
         \limsup_{k\to\infty}\limsup\int e^{2t|\mathcal J|}<\infty .
                                                                    \tag{4}
$$
这里积分包括两份余图。逐项说明。$\mathcal A$ 是两份平方差的和，给定路径后，分别作平面旋转，每一份平方差和[实色换色边](detour.md#转为两根实色的展开)的余图 $A$ 同分布。$\mathcal B_b$ 的偶次矩用逐项非负的实色展开取系数绝对值后，由该处 $B$ 的偶次矩上控，因两份表各自可旋转到第三轴。平方用平方和上界，绝对值指数用凸性拆成有限个单项指数，再用 $e^{|x|}\le2\cosh x$。于是只须估计该页 (4) 的余图偶次项乘 $t^j/j!$ 和 $t^{j'}/j'!$ 后求和。任一固定正偶次的逐项极限为零，由该页 (8)。对 $j,j'$ 以及指数的偶次作共同求和时，把路径上和余图上的标记数并为一组，两个阶乘间只损失一个二项式系数，至多为 $2^{j+v}$，另一份同理。由该页 (5) 先传到格距极限，用 (9) 在放大两倍的强度上控制剩余系数，可再送 $k\to\infty$。这证明 (4)。

由 $|e^{t\mathcal J}-1|\le t|\mathcal J|e^{t|\mathcal J|}$ 和 Cauchy，(3) 右边的两步极限为 $e^{2t b(a)}$，用了 (1) 第一式。由[两臂正边下界 (3)](detour.md#一条新增边的读数)，对每个固定 $t>0$ 都有
$$
        d\exp\left(\frac{t}{d}
                    \limsup_{k\to\infty}\limsup\|\nu_{2,1}\|\right)
                          \le e^{2t b(a)} .
$$
这里先在固定 $k$ 选择实现一阶质量上极限的子列，在这列上用下界即可。令 $t\to\infty$，得到 (1) 第二式。
