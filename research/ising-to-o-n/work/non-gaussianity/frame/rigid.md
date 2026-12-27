# 宽纪录上分离二荷的 Wick 公式

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度的周期热力学极限。设 W，即按自身方差归一的磁场极限都满足四点 Wick 式。在 $3/2<\rho<2$ 的[宽二荷纪录](../tensor/apply.md)上取一条共同分离子列。可积纪录也在范围内。这里不需要高分量的半径单调性，也不对磁谱的总质量作假设。

## 分离词

用 $X=\sqrt{2/g_R}\,s$，$D_T=s^\top T s/b_R$，其中 $T$ 为复对称无迹阵。对互异宏观点上每处任读一枚 $X$ 或 $D_T$ 的词，其格点矩的极限为如下代换的 Wick 值，
$$
       X\mapsto \mathcal X,\qquad
       D_T\mapsto \frac1{2\sqrt2}\,{:}\mathcal X^\top T\mathcal X{:},
       \qquad
       \langle \mathcal X_i(x)\mathcal X_j(y)\rangle
                           =\delta_{ij}G(x-y).                       \tag{1}
$$
这里只在互异处缩并。特别对 $z=s^1+\mathrm i s^2$ 有
$$
    \lim_R\frac{\langle z_{[Rx]}^2\bar z_{[Ry]}^2\rangle}{b_R^2}
                        =G(x-y)^2,\qquad
    \lim_R \frac{b_{\lfloor tR\rfloor}/g_{\lfloor tR\rfloor}}{b_R/g_R}=1
                             \quad(0<t<\infty).                     \tag{2}
$$
第二式沿原宽纪录成立，在任意紧倍率段上一致。它不保证这个比值有正下界。

[混色磁链](../duplicate/mixed.md#混色的分离极限)给含普通磁腿的连通式。原来尚有一个系数 $\alpha$ 和所有纯张量连通式未定。为确定二点及系数，依次用以下结果。

1. [实锥](../blocktilt/boost.md#实锥)允许以不同虚角读不同格点。[稳定矩平方和](../forecast/weight.md#结论)容许条件协方差有任意有界 Hilbert–Schmidt 误差。
2. [一步 Hermite 等式](../forecast/signal.md#恒等式)每次重新扣掉预测均值和协方差。[有号回归](../forecast/complex.md#结论)据此在整段正底上取到一份可用的实记录。
3. 对两个中心放置极近的卫星，用[两行判别式 (3)](../blocktilt/boost.md#核及结论)。[在一个中心外侧的多尺度构造](fan.md#相隔很远的尺度)让两行相等且扣除量趋于全额。故 $K=2\alpha^2 G^2$，由轴向单位 $\alpha=1/\sqrt2$。

得到 (2) 首式后，分离紧集取极限的一致性及 $G$ 处处严格正给第二式。任一子列可进一步取共同分离子列，故比值结论无需预先有唯一磁极限。

对纯张量词按长度归纳，长度一、二已经成立。取第一坐标互异的词，最左点为 $x$，另各点组成词 $F$。选一张坐标面将 $x$ 与 $F$ 以正间隙分开，反射记作 $\theta$。以 $h>0$ 很小，置
$$
         B_h=\frac1{2\sqrt2} X(x-he_2)^\top T X(x+he_2).
$$
在分离极限上，以 $\|U\|_\theta^2=\langle(\overline U\circ\theta)U\rangle$ 记反射半范数。有
$$
   |\langle(D_T(x)-B_h)F\rangle|
             \le\|D_T(x)-B_h\|_\theta\|F\|_\theta .
$$
第二因子固定且有限。第一因子的平方展开只用磁四点、一张量两磁点与两张量。它们都已有 (1)，内部自配因 $\operatorname{tr}T=0$ 消失，跨面距离有正底，故该平方趋零。另一方面 $\langle B_h F\rangle$ 展开时，含磁腿的连通块用混色磁链，纯张量块都比原词短，可用归纳。令 $h\downarrow0$，仍无内部自配，其余各边连续，极限即目标式。由分离核连续性去掉第一坐标互异的附加条件。至此纯词齐备，任意混合全矩再按分拆即得。

## 真面预测

在任意坐标真面取条件期望 $\Pi$。$x$ 到面的距离为正，$m_R(x)=\Pi X(x)$。对每个固定 $1\le q<\infty$ 有
$$
    \boxed{\quad
         \Big\|\Pi D_T(x)-\frac1{2\sqrt2}m_R(x)^\top Tm_R(x)
                \Big\|_{L^q}\longrightarrow0 .
       \quad}                                                       \tag{3}
$$
在[真面二阶矩 (1)](predict.md)取 $x=y$ 和 $U=\overline T$，反射位移未合点，(2) 给余项平方均值为零。再用该文的全部固定阶矩界即可。可在两项外面再对面上任意子资料作条件期望，例如部分自旋与独立加噪记录。此时第二项保留为二次型的条件期望。

更一般地，$F$ 为正侧任意固定分离词。令 $Q_F(m_R)$ 为 (1) 在均值 $m_R(x)$、异点协方差
$$
                 \delta_{ij}\big(G(x-y)-G(x-\theta y)\big)
$$
下的全矩多项式，仍不作同点缩并。则
$$
                    \|\Pi F-Q_F(m_R)\|_2\longrightarrow0.           \tag{4}
$$
用正侧另一词 $F_\delta$ 逼近。把每枚张量先按上面的 $B_h$ 拆成磁腿，再把所有磁腿放进互离的光滑概率窗。令分拆距离为 $\delta$，各窗半径取 $\delta/10$，各中心到原点的偏移至多 $\delta$。由条件独立，
$$
    \|\Pi(F-F_\delta)\|_2^2
           =\big\langle(\overline{F-F_\delta}\circ\theta)
                                      (F-F_\delta)\big\rangle.
$$
先取格距极限，右端全是互离的 (1) 的积分。两条由同一张量分出的磁腿相配时仍乘 $\operatorname{tr}T$。因此再令 $\delta\downarrow0$ 得零。固定 $\delta$ 后对 $\Pi F_\delta$ 用[真面条件高斯](../positive/mirror.md#给定截至一张平面的真自旋)和磁窗的高矩，得相应的高斯多项式，误差在二阶趋零。窗的磁预测在两次极限下于任意固定阶逼近 $m_R(x)$，见[点预测](predict.md#先在第二面作预测)。由同一去迹和分离性，多项式逼近 $Q_F(m_R)$。这证明 (4)。

(1) 至 (4) 没有将宽纪录上的二荷作体积平方积分。若 $\int_{|x|<1}G(x)^2\,dx$ 无穷，单由 (1) 无法定义这个局部 Wick 平方的二阶随机分布。即便可积，另须控制格点重合费用。结论仍只给出 W 的必要条件。
