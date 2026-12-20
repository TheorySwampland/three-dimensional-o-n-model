# 普通臂削弱后的精确剩余系数

取三维最近邻铁磁 XY 自由态，$\beta_\chi\le\beta\le\beta_m$。用[普通单臂](../../xy-threshold/arm.md)的逐点时间，$\mathbb P_i$ 表示从 $i$ 出发的单臂律，$T_x$ 为总停留时间，$p_x=\sqrt{1-T_x}$。记 $G(x)=c(0-x)$，$A(x)=a_{2x-0}$，$X_R=\sum_{x\in Q_R}G(x)$，位置在荷表内表示单位荷。假设
$$
              \kappa=\lim_{|x|\to\infty} A(x)/G(x)>0.
$$
用[保留的远腿](tail-cost.md) $\Lambda_i(p)$。对任意确定的 $0<r\le1$ 和任意总荷一的有限整数表 $P$，记
$$
  a_P(r)=\inf_{D\text{ 有限}}
       \lim_{|b|\to\infty}\frac{c^{r|_D}(P-b)}{G(b)} .
$$
零场自由态上标 $r$ 表示耦合 $\beta r_v r_w$，$r|_D$ 表示仅在 $D$ 内改半径。极限和下确界由[一荷秩一](../../xy-threshold/separation.md)与 Ginibre 可用。特别是 $a_i(r)=\Lambda_i(r)$。全文不要求两份合并配对中任何方向的无穷线唯一。

## 结论

在根 $0$ 有
$$
                   \boxed{\quad \mathbb E_0[p_0\Lambda_0(p)]=\kappa/2.\quad}     \tag{1}
$$
对整条链本身还有逐样本的远点极限和两荷读数，令
$$
       h=p_0\Lambda_0(p),\quad
       L_x=p_0p_x\frac{G^p(0,x)}{G(x)},\qquad
       D_x=p_0p_x^2\frac{a_{2x-0}(p)}{A(x)} \qquad (x\ne 0).
$$
有
$$
 \begin{aligned}
 &\lim_{|x|\to\infty}\mathbb E_0 |L_x-h|=0,\qquad
            \limsup_{|x|\to\infty} L_x=h \quad\text{几乎处处},\\
 &\lim_{R\to\infty}\frac{1}{X_R}
       \sum_{0<|x|\le R}G(x)\,
                    \mathbb E_0(|D_x-h|+1-\Lambda_x(p))=0.                  \tag{2}
 \end{aligned}
$$
第一行的几乎处处上极限适用于每一预先给定的远点列，不声称整格逐点下极限相同。特别是[逐链剩余磁化率](../../xy-threshold/remaining.md)中的 $C_R$ 在每个有限阶均值趋于 $h$。

## 远腿在局部未改动处融合的上界

先给出适用于独立选择的环境的估计。若 $r_n\in(0,1]^{\mathbb Z^3}$ 逐点趋于一，$|x_n|\to\infty$，则
$$
 \boxed{\quad
 a_{2\cdot 0-x_n}(r_n)
    \ \le\ \kappa G^{r_n}(0,x_n)\Lambda_0(r_n)+o(G(x_n)).
 \quad}                                                                    \tag{3}
$$
右边用 $2\cdot0$ 表示原点两枚单位荷。允许 $r_n$ 在原点以外的移动位置有任意强的削弱。

先考虑有限处改动 $r_n$，另取 $|y_n|\to\infty$。对两个端点 $u=x_n,y_n$，从 $0$ 至 $u$ 的改图归一有向流，若 $G^{r_n}(0,u)/G(u)$ 有正下界，则在原点附近趋于未改动的单源 $\mathcal Q_0$。确实，[尾部无损 (2) 的精确模式证明](tail-cost.md#远去的改动与固定窗的独立性)照用，只把其中先送远的外腿改成随 $n$ 变动的一枚。局部边权现在只需趋于原值，故每个固定模式上的边权乘数趋于一，任一局部极限仍受常数倍 $\mathcal Q_0$ 支配。局部真空律趋于原律是因为任意固定小盒内的边权趋于原值，再将小盒增大即可。尾平凡再次识别归一化极限。

若两个比值都有正下界，把这两份独立流在差方向配对，带 $y_n$ 至 $x_n$ 的开迹，即使两端同址也给两枚外腿。开迹经过原点的概率是
$$
          \frac{c^{r_n}(2\cdot 0-x_n-y_n)}
                 {G^{r_n}(0,x_n)G^{r_n}(0,y_n)}
$$
由[差方向反转](difference-line.md#差方向有限圈的-gram-表示)可知。若开迹经过原点，原点必有一处配对不属于长度至多 $m$ 的闭圈，$m$ 任意。后一事件只看固定窗，极限中两份流独立取 $\mathcal Q_0$。令 $m\to\infty$，所得上界恰为差方向无穷轨道经过原点的概率 $\kappa$。若有一个比值趋零，则原分子已由同一访问公式给出 $o(G(x_n)G(y_n))$。逐子列应用便得
$$
       c^{r_n}(2\cdot0-x_n-y_n)
          \le\kappa G^{r_n}(0,x_n)G^{r_n}(0,y_n)
                +o(G(x_n)G(y_n)).
$$
为得 (3)，对每个 $n$ 先用有限改动逼近三个目标读数到所需精度，再取充分远的 $y_n$。固定两点的 $G^{r|_{Q_m}}\to G^r$ 使用[确定的不均匀削弱](../../xy-threshold/remaining.md#确定的不均匀削弱)。逼近时总可使所取改动在 $Q_n$ 上等于 $r_n$。

## 用一次切开插入第二根远腿

对任意 $i\ne x$ 有精确等式
$$
 \boxed{\qquad
   \mathbb E_i[T_x\,p_i\Lambda_i(p)]
                   =\tfrac12 \mathbb E_x[p_i^2 p_x\, a_{2i-x}(p)] .
 \qquad}                                                                   \tag{4}
$$
为证，先取确定的有限处削弱 $r$。在改图中用从 $i$ 至 $x$ 的普通有限端链，$\hat p$ 是相对这张图的剩余半径。则
$$
          2 G^r(i,x)\,\mathbb E_{ix}^{r}
                        [\hat p_i\Lambda_i(r\hat p)]=a_{2i-x}(r).
                                                                            \tag{5}
$$
在有限图上取荷 $2i-x-b$。两根带标签的正腿中，接到 $x$ 的有两种等权选择。披露这一条普通链及其时间，剩下从 $i$ 至 $b$ 的全部质量按改图 $r\hat p$ 上的二点计算，另乘端点因子 $\hat p_i\hat p_b$，由[普通链时间密度](../../os/vector/suffix.md#时间密度)的逐点单纯形积分即得。于是
$$
     c^r(2i-x-b)
      =2G^r(i,x)\,\mathbb E_{ix}^{r}
                  [\hat p_i\hat p_b G^{r\hat p}(i,b)] .
$$
固定端链在无限图上以有限步完成，可先取自由极限。除以 $G(b)$，积分内 $G^{r\hat p}(i,b)/G(b)\le G(i-b)/G(b)$ 一致有界，且 $\hat p_b$ 最终为一。于是 (5) 成立。

对 $\mathbb P_x$ 的整条后段，取 $r=p$，(5) 仍成立。确实先取 $r=p|_{Q_m}$，再令 $m\to\infty$。固定有限步列和相对时间的密度由有限局部改动给出，逐点趋于整条后段的相应密度，使用[削弱自由态](../../xy-threshold/remaining.md#确定的不均匀削弱)。极限核的总质量仍为一，由[后段上两标号的完成](../../os/vector/suffix.md#在任意时刻切开)即可，故可在这些串和时间的共同空间按总变差收敛。对每一有限的 $\hat p$，$\Lambda_i((p|_{Q_m})\hat p)\downarrow\Lambda_i(p\hat p)$，由沿增大有限集的定义直接得到。这样便可传递 (5)。

在 $\mathbb P_i$ 的每处 $x$ 停留内按时间切开，读整链的 $p_i\Lambda_i(p)$。按[后段移根 (6)–(7)](../../os/vector/suffix.md#在任意时刻切开)，先抽 $\mathbb P_x$ 的后段，以 $p_i p_x G^p(i,x)$ 计权，再按 $p$ 改图接入前段 $i$ 至 $x$。拼回的剩余半径为 $p\hat p$。故 (4) 左边为
$$
  \mathbb E_x\!\left[
       p_i^2p_x G^p(i,x)
          \mathbb E^p_{ix}[\hat p_i\Lambda_i(p\hat p)]
           \right] .
$$
由 (5) 即得 (4)。

## 两个期望的夹逼

以下总在 $\mathbb P_0$ 下，记
$$
          \langle f\rangle_R
             =\frac1{X_R}\sum_{0<|x|\le R}G(x)\, f(x),\qquad
              c_*=\mathbb E_0 h .
$$
由[普通链移根](../../xy-threshold/remaining.md#从时钟到一阶矩)，
$$
                     \mathbb E_0 L_x=\frac{A(x)}{2G(x)}
                                    \longrightarrow\kappa/2 .
                                                                            \tag{6}
$$
对每条链截在前 $k$ 步令 $p(k)$ 为其剩余半径，$\lambda_0(p(k))=\Lambda_0(p(k))$。有
$$
      \limsup_{|x|\to\infty}L_x\le p_0(k)\lambda_0(p(k)).
$$
令 $k\to\infty$ 得上界 $h$，因为有限前段的削弱增至全部，且每个顶点最终停止变化。由 $0\le L_x\le1$ 与 (6)，得到 $c_*\ge\kappa/2$。

另一方面，对任意有界整链测试 $F$，
$$
       \lim_R\left\langle
                   \frac{2\mathbb E_0(T_x F)}{A(x)}
                       \right\rangle_R=\mathbb E_0 F .                    \tag{7}
$$
对有限步测试，在给定该前缀、末点 $l$ 后，足够远的 $x$ 有条件期望
$$
        \mathbb E_0(T_x\mid\mathcal F_k)
           =\frac{a_{2x-l}(p(k))}{2\lambda_l(p(k))},
$$
见[给定前缀的耗时公式](../../xy-threshold/remaining.md#极限链的任意事件)。由[反向单臂 (2)](backward.md#结论)，上式除以 $A(x)/2$ 几乎处处趋一。其均值等于一，故也在均值中收敛。推广至一般测试时，用同一处给出的 $X_R^{-1}\sum_{Q_R}T_x$ 二阶矩一致界及 $A(x)/G(x)\to\kappa>0$，故 (7) 左边作权的随机变量二阶有界。条件期望逼近和 Cauchy 足够。

在 (4) 取 $i=0$，右边以 $x$ 为起点平移并作空间反号。代入 (7)，得
$$
                         \lim_R\langle\mathbb E_0 D_x\rangle_R
                                     =c_* .                              \tag{8}
$$
而对任意远点列，以 $x$ 为中心看 $\mathbb P_0$ 的 $p$，它局部依概率趋于一。这只用每个固定移位 $u$ 的访问概率 $A(x+u)\to0$。故 (3) 给出
$$
                 \mathbb E_0\big[(D_x-p_x\Lambda_x(p)L_x)_+\big]
                                     \longrightarrow0.                   \tag{9}
$$
严格地说，任一远点列可抽子列使局部逐点收敛几乎处处成立，对这条子列用 (3)、$A(x)\sim\kappa G(x)$ 和 $0\le D_x,L_x\le1$ 即可。后两个上界来自 Ginibre。

结合 (6)、(8)、(9)，有
$$
                    c_*\le\lim_R\langle\mathbb E_0 L_x\rangle_R
                           =\kappa/2\le c_* .
$$
这就证明 (1)。因为 $\limsup L_x\le h$ 且期望收敛到 $\mathbb E_0 h$，得到第一行 (2)，任一确定序列还可取几乎处处收敛的子列。由夹逼各项取等还得
$$
       \lim_R\left\langle
         \mathbb E_0\big[|D_x-L_x|+L_x(1-\Lambda_x(p))\big]
                               \right\rangle_R=0 .
$$
最后由[在固定根留下的长腿](../../xy-threshold/remaining.md#在固定根留下的长腿)，$h>0$ 几乎必然。把 $L_x$ 替换为 $h$，先在 $h\ge\epsilon$ 上除以 $\epsilon$，再令 $\epsilon\downarrow0$，便证得 (2) 第二行。

证明对一阶矩取等用了壳内总时间的二阶控制，却由此给出了单点 $L_x$ 的全方向均值结论。对第二行还不能去掉平均，也没有据此断定经过两次普通臂削弱后仍有相同极限。
