# 平面上允许带号预测的增长判据与任意删点次序的费用

**研究推导，待复核。** 这里把 [Narwhal 的单层预测](https://hexagonmath.org/pdf/2612.01832v1#page=3)和 [Huang 的面质量](https://hexagonmath.org/pdf/2612.02399v2#page=18)结合。对全部固定有限 $N\ge3$，证明严格超线性相对增长等价于一列指定半径上平面线性预测保留固定比例。系数可以带号。若相对增长失败，则在这列中的一条子列上，不论按什么确定次序删点，[两点证明](pair.md)中的方差费用都必须比最佳线性预测大任意多倍。这个结论不需要四点 Wick 反设。

## 只检验向右取近下确界的半径

取[偶周期端点和临界态](../README.md#阈值态与单位)，本页取点积 $G$，等价地用 $Y_i=\sqrt N\,s_i^1$。取盒和 $X_R=\sum_{Q_R}G$，下列半径均为不小于一的二进数。写
$$
 A_R=X_R/R,\qquad P_R=\sum_{\ell\le R} A_\ell,\qquad
 a_R=X_R/R^3,\qquad
 \mathcal R=\{R:A_R\le(4/3)\inf_{\ell\ge R} A_\ell\}.
$$
由[端点定理](../../../continuity/endpoint.md)有 $A_R\gtrsim1$，$A_L\lesssim(L/R) A_R$ 于 $L\ge R$。对每个 $r$ 都可以在 $R\ge r$ 选到 $R\in\mathcal R$ 且 $A_R\le(4/3)A_r$。

取固定非负光滑函数 $c$ 支在 $(-1/16,1/16)^2$，积分为一。以 $c(z/R)$ 归一成平面上的概率 $\nu_R(z)$。当 $R$ 充分大，令
$$
    F_R=\sum_{z\in\mathbb Z^2}\nu_R(z)Y_{(R/4,z)},\quad
    B_R=\mathbb E F_R\theta F_R,\qquad L_R=\|\Pi F_R\|_2^2 .
$$
$\theta$ 是关于零层的反射，$\Pi$ 投到该层上 $Y$ 的闭线性张成。$L_R$ 是允许带号系数的最佳线性预测的方差，全文不用其系数的符号。则
$$
 \boxed{\qquad
 B_R\asymp a_R,\qquad
    \frac{A_R}{P_R}\ \lesssim\ \frac{L_R}{B_R}
       \ \lesssim\ \frac{A_R}{P_R}\big(1+\log(P_R/A_R)\big)
          \qquad (R\in\mathcal R).
 \qquad}                                                              \tag{1}
$$
特别地以下三条等价。

1. 存在 $\delta>0$，任意 $L\ge r\ge1$ 有 $X_L/X_r\gtrsim(L/r)^{1+\delta}$。
2. 对所有 $R$，$P_R\lesssim A_R$。
3. 在 $\mathcal R$ 的所有充分大半径上 $L_R\gtrsim B_R$。

事实上第一条可直接求和。第二条使 $P_{R/2}\le(1-c_0)P_R$，迭代就是第一条。第三条由 (1) 保证 $P_R\lesssim A_R$ 于 $\mathcal R$，再用 $P_r\le P_R$ 和上述选取即得第二条，反向用 (1) 左界。固定倍率舍入允许第一条取任意实半径。

## 证明 (1)

记 $g_m=G(me_1)$。用[离轴谱和空间比较](../../../infrared/sharpness/extension.md#去掉绝对可和性条件)在端点的版本。对 $R\in\mathcal R$，$X_{2R}\ge3X_R/2$，故壳质量和 $G(x)\le g_R$ 于壳上给 $g_R\gtrsim a_R$。两窗间每对点的一范数距离不超过 $R$，最大模至少 $R/2$。结合另一侧的轴比较得 $B_R\asymp a_R$。把同一概率窗平移到零层，与 $F_R$ 的协方差也至少 $c_1a_R$。零层窗方差至多 $C P_R/R^2$，因为每个半径 $\ell$ 的面壳至多 $C\ell^2$ 项，每项至多 $C X_\ell/\ell^3$，每个点的权至多 $C/R^2$。给出左界。

对横频 $k\in[-\pi,\pi]^2$，令 $K_n(k)$ 为 $\widehat G(p,k)$ 关于法向频率 $p$ 的第 $n$ 个 Fourier 系数，$n=R/4$。平面投影公式给
$$
       L_R=\int |\widehat\nu_R(k)|^2
                  \frac{|K_n(k)|^2}{K_0(k)}\frac{dk}{(2\pi)^2}.          \tag{2}
$$
可直接将三角多项式在权 $K_0$ 下取闭包，权可积，$|K_n|\le K_0$。谱比较给 $\widehat G(p,k)\asymp X_{1/(|p|\vee|k|_\infty)}$，尺度向下舍到二进且至少为一，离低频的部分用奇偶两类条件方差正下界及红外上界。记 $l$ 为对应于 $1/|k|_\infty$ 的尺度。把 $p$ 分壳得 $K_0(k)\asymp P_l$。在 $|p|\le1/R$ 直接积分，在其外用 $\widehat G(p,k)$ 在 $0<p\le\pi$ 单调不增，Dirichlet 估计给 $C X_{R\wedge l}/R$，故
$$
   |K_n(k)|\lesssim
    \begin{cases}
       \sum_{R\le s\le l}A_s,& l\ge R,\\
       X_l/R,&l<R .
    \end{cases}                                                       \tag{3}
$$
在 $l=2^jR,\ j\ge0$，第一行至多 $C2^j A_R$。频壳面积 $O(l^{-2})$，故该壳对 (2) 的贡献至多
$$
       C a_R\min(2^{-j},\, A_R/P_R)
$$
（第一项用 $|K_n|\le K_0$）。求和得到右侧的对数。在 $l<R$，有
$P_R\le C(R/l)P_l$ 和 $|\widehat\nu_R(k)|\le C_m(l/R)^m$，后式用离散分部。由 $X_l\le X_R$，壳贡献至多
$C_m a_R(A_R/P_R)(l/R)^{2m-3}$，取 $m=3$ 即可。此处允许横频极小时 $K_0$ 无界，未以一个统一有限数替代它。


## 把判据变成任意次序的删圈检验

先在有限偶周期图计算，取与 [镜面切口 (13)–(14)](plane.md#只需一项切口积分) 相同的两层 $S$，用上面的两窗，$B,L$ 分别指有限体积的镜像协方差和平面投影方差（同时用两层）。取 $u$ 为 $F_R+\theta F_R$ 的系数。按任意确定次序排列 $S$，写 $A$ 为已经删去的前缀，$y$ 为下一点，$A'=A\cup\{y\}$。定义
$$
 V_A=\min_{h:\,\operatorname{supp} h\subseteq S\setminus A}
                 K^A(u-h,u-h),\qquad f_{A'}=u-h_{A'}
$$
其中 $h_{A'}$ 用**删完这一步之后**的最优解。核由[删圈混合公式](pair.md#第三点以后需付的方差)半正定，有限维最小值可达。对 $y\notin A$，零步桥使 $K^A(y,y)>0$。

对每个前缀用该文 (8) 的删圈版本，$q,\eta,\ell_q,B_q$ 都只按本步定义，测试为 $f_{A'}$。置
$$
  E_{A,y}= K^A(y,y)\operatorname{Var}_{\eta}(\ell_q)
                -\mathbb E B_q(f_{A'}),\qquad
  E=\sum_{A,y}(E_{A,y})_+ .
$$
则
$$
       \boxed{\qquad 2 B\le 4L+E .\qquad}                            \tag{4}
$$
确实，配方给
$$
 V_{A'}=\inf_{c\in\mathbb R}K^A(f_{A'}-cy,f_{A'}-cy)-E_{A,y}
               \ge V_A-E_{A,y}.
$$
又 $V_\varnothing=G(u,u)-4L$，而 $V_S=K^S(u,u)\le G(u,u)-2B$，因为所有跨面桥都被删去，同侧窗非负。望远镜相加即得 (4)。前两步由[两点定理 (1)](pair.md#结论)完全不付费。可以取所有次序下 $E$ 的最小值，或取独立随机次序的期望；不必让各个前缀共用一次删圈抽样。

固定 $R$，先沿热力学子列送偶周期边长趋于无穷，再从下方送 $\beta\uparrow\beta_*$，对 $E$ 取逐次下极限，记为 $E_R$。由[镜面投影极限](plane.md#只需一项切口积分)，(4) 左侧趋于 $2B_R$，右侧第一项趋于 $4L_R$。此处固定窗只在一张离散层上，固定 $R$ 时仍是有限系数列，横频积分的控制可直接用 $|K_n|\le K_0$ 和一致红外界；不需要临界温度下对变化图取极限。

若严格超线性相对增长失败，则有 $R\in\mathcal R$ 趋于无穷，$P_R/A_R\to\infty$。沿这列必有
$$
 \liminf E_R/B_R\ge 2,\qquad
 \frac{E_R}{L_R}\gtrsim
         \frac{P_R/A_R}{1+\log(P_R/A_R)}\longrightarrow\infty .         \tag{5}
$$
因此只在 $\mathcal R$ 上证明 $E_R\le (2-\epsilon)B_R+C L_R$ 即可得到严格超线性相对增长，无须逐个前缀证明方差被完全吸收。即便只在 $P_R/A_R$ 充分大时证明也够。这个估计尚未取得。

## 和四点问题的逻辑关系

(5) 给出慢增长情况下的必要费用。与[单窗镜面损失](plane.md)不同，这里即使没有任何 Wick 假设也能界定需要付多大费用才会失去严格下增长。反之，证明严格下增长也只完成单层预测路线的第一段。$1+\delta$ 可能不超过 $3/2$，并且四点下界还需要独立输入。
