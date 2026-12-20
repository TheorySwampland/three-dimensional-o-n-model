# 温度、正场和远端同时变化时的一荷系数

沿用[指定温度的秩一](separation.md)与[融合分支](fusion.md)的三维最近邻铁磁 XY 自由穷竭。记 $I=[\beta_\chi,\beta_m]$，在指数中加入齐次纵场 $h\ge0$，写
$$
 c_{s,h}(p)=\mu_{s,h} Z_p,\quad
 F_{s,h}(x)=c_{s,h}(x-0),\quad G_s=F_{s,0},\quad M_s(h)=\mu_{s,h}z_0 .
$$
$Z_p=e^{\mathrm i p\cdot\theta}$，$0$ 在荷表中是原点一单位荷，$s$ 是逆温度。全篇使用[零磁化](../continuity/onset.md)和[零场平移不变态唯一](../continuity/state.md)的研究推导。以下结论尚待复核。

## 一荷的联合极限

对每个固定一荷表 $p$，每个 $\beta\in I$，有
$$
 \boxed{\quad
 \frac{c_{s,h}(p-b)}{F_{s,h}(b)}\longrightarrow a_p(\beta)
  \qquad (I\ni s\to\beta,\ h\downarrow0,\ |b|_\infty\to\infty).
 \quad}                                                             \tag{1}
$$
这里允许一直取 $h=0$。另允许 $b$ 是共同鬼点，此时取 $h>0$，分子分母分别改为 $c_{s,h}(p),M_s(h)$。三个极限之间没有速率约束。于是 $a_p$ 在 $I$ 上连续，[固定温度的单端比值](separation.md)在此闭区间一致收敛。下文还证明 $\kappa(\beta)$ 上半连续，并给出邻近零值点的统一同号三点上界。

## 正场二点的平移

由普通边与鬼点边的 Ginibre 比较及[两分量响应](../lee/response.md#正场与分离源)，对 $s\in I$ 有
$$
 F_{s,h}(x)\ge G_s(x)\ge c(1+|x|_\infty)^{-2},\qquad
 0\le F_{s,h}(x)-M_s(h)^2\le G_s(x)\le C(1+|x|_\infty)^{-1}.
$$
普通二点用[闭温带红外界](../infrared/sharpness/extension.md)。对每个固定 $u$，
$$
       \left|\frac{F_{s,h}(b+u)}{F_{s,h}(b)}-1\right|
                \le C_u(1+|b|_\infty)^{-1/2}.                      \tag{2}
$$
说明为何不需要场强依赖的谱锥。设 $r=|b|_\infty$，取[反射正性的一步差分](../continuity/maximal.md#从大盒方差到两块)中的整格基，三个向量 $v$ 各为带符号坐标轴或两轴的和，且 $v\cdot b\ge r$。正场的齐次单点因子保留全部所需反射正性。对两个中心化分量分别用该证明，在 $|x-b|_\infty\le r/10$，中段保留 $l\asymp r$ 层转移，改用 $\|(1-T)^2 T^l\|\le C/l^2$。两侧镜像平方范数各至多 $C/r$，这是前述两分量截断上界。故 $F=F_{s,h}$ 沿 $v$ 的二阶差分至多 $C/r^3$。取 $m=\lfloor\sqrt r\rfloor$，从 $x$ 沿正负方向各推 $m$ 步，两端值均非负，得到
$$
           |F(x+v)-F(x)|\le F(x)/m+C m/r^3 .
$$
右侧至多 $C F(x)/\sqrt r$，对任意固定平移作有界次复合即得 (2)，小半径用单边比较。此处反射估计只使用有正间隙的转移与实际二点的截断上界。

## 固定壳只用极限温度

取 (1) 中任意一列参数。由紧性，任何局部弱聚点均为平移不变的 $\beta$ 零场 Gibbs 态，故必为 $\mu_{\beta,0}$。同时可乘任何固定有限组边的有界 Gibbs 修正，只须相应耦合也收敛。

具体地，选固定连通边集 $L$ 含原点和 $p$ 的支撑，把其中耦合减半，读数记作上标 $L$。取支撑在这组顶点上的任意总荷一 $P$，在带鬼点图上仍记 $U=P-0$。以 $b$ 为普通远点或鬼点，$D=c_{\beta,0}^L(U)>0$，$B=F_{s,h}(b)$ 或 $M_s(h)$。在削弱图上用[背景核](../switch/background.md) $K_{ij}=c^L_{s,h}(U+i-j)/c^L_{s,h}(U)$，此处涉及鬼点时按外荷平衡解释。固定 $z,w$，取上述序列极限得到
$$
 \begin{aligned}
 K_{0z}&\longrightarrow c^L_{\beta,0}(P-z)/D,\\
 K_{zw}&\longrightarrow G_\beta(w-z)+O(G_\beta(z)G_\beta(w)),\\
 K_{zb}/B&=1+O(G_\beta(z))+o(1).
 \end{aligned}                                                       \tag{3}
$$
最后一行的中性小团交换在**原带场图**进行。由[两团交换 (6)](separation.md#固定局部更改下的短程项)，局部因子 $Z_Ue^{-(s/2)\sum_{e\in L}C_e}$ 和 $z-b$ 的协方差由 $C_{P,L}$ 乘
$$
       \max_{i\in V(L)} F_{s,h}(z-i)
       \ \max_{i\in V(L)} F_{s,h}(b-i)
$$
控制。若为鬼点，第二个最大值改为 $M_s(h)$。第一因子在极限由 $C G_\beta(z)$ 控制，第二因子由 (2) 渐近于 $B$。未中心化主项的 $F_{s,h}(b-z)/B$ 也趋于一。分母保持正下界，得 (3)。

现在对 $M_{0b}/B$ 应用[分离壳的二阶矩 (9)–(13)](separation.md#多壳下界的系数)，中间壳全取自固定 $\beta$ 的零场好壳。每次只固定有限个壳，故输入正是 (3)，其中的 $o(1)$ 不要求对增长的壳一致。由[单端取等](separation.md#预留的键迫使所有下界取等)已知
$$
       H_L(P)=\lim_{|z|\to\infty}c^L_{\beta,0}(P-z)/G_\beta(z).
$$
多壳估计给出 $\liminf c^L_{s,h}(P-b)/B\ge H_L(P)$。再以[预留键 (14)](separation.md#预留的键迫使所有下界取等)还原当前温度的原始单点恒等式。每个固定流量的展开系数随 $s\to\beta$ 连续，全部系数严格正，外因子也趋于 $\beta$ 零场值，故每个比值达到下界。最后按 $p$ 还原时，各项由 $C\|P\|_1$ 控制，来自单次跨组交换和 (2)。指数展开在紧温区有一致的任意固定次腿数矩，故得到 (1)。

若 $s_n\to\beta$，可在每个 $s_n$ 取充分远的 $b_n$ 使零场比值与 $a_p(s_n)$ 相差至多 $1/n$，由 (1) 得连续性。再用闭温区紧性得一致收敛。

## 融合系数的上半连续性

在固定温度、固定场图中以原点为锚，允许指标为鬼点，取 Gram 向量 $v_u$，
$$
       \langle v_u,v_w\rangle
        =1-\frac{c_{s,h}(2\delta_0-u-w)}
                      {F_{s,h}(u)F_{s,h}(w)},\qquad \|v_u\|\le1,
                                                                    \tag{4}
$$
用[背景矩阵 (2)](../switch/background.md)。相应的鬼点分母按 $M_s(h)$ 解读。记固定零场 $\beta$ 的[弱极限向量](fusion.md#从弱极限读同一臂)为 $v_\infty^\beta$。对 (1) 的任意序列，所有固定指标内积趋于 $\beta$ 的零场内积，且
$$
       \lim\langle v_u,v_{b}\rangle
             =\langle v_u^\beta,v_\infty^\beta\rangle
\qquad (u\ \text{固定}).
$$
因此任何新增远点向量在极限 Gram 空间到原来固定指标闭张成空间的投影恰为 $v_\infty^\beta$。同样可取 $s$ 处零场的弱极限向量 $v_\infty^s$ 为新增向量，因内积的对应公式只含连续的 $a_p(s)$ 与 $G_s(u)$。极限 Gram 可由可数对角抽取实现，范数下界给出
$$
                    \limsup_{I\ni s\to\beta}\kappa(s)\le\kappa(\beta).
$$

若 $b,d$ 是任意两个远点或鬼点，可以相同，令 $s\to\beta$，$h\to0$。在极限 Gram 空间，两向量扣除共同投影后各自范数至多 $\sqrt{\kappa(\beta)}$。故
$$
 \boxed{\qquad
 \limsup
 \frac{c_{s,h}(2\delta_0-b-d)}
      {F_{s,h}(b)F_{s,h}(d)}
                       \le 2\kappa(\beta) .
 \qquad}                                                             \tag{5}
$$
取两个相同指标可将右侧改成 $\kappa(\beta)$。特别在 $\kappa(\beta)=0$ 时有联合的小量。若把 $2\delta_0$ 改为总荷二的任意固定表，零值时同样有小量，由[有限移荷](../embedding/energy.md#有界电荷的局部换位)即可。若只取远处的相同位置、$h=0$，(5) 结合[融合分支](fusion.md)还给
$$
 \kappa(\beta)=0
 \quad\Longleftrightarrow\quad
 \lim_{R\to\infty}
 \frac{\sum_{Q_R}K_\beta(x)}{\sum_{Q_R}G_\beta(x)^2}=0 ,
 \qquad K_\beta(x)=c_{\beta,0}(2\delta_0-2\delta_x).
$$
向右用平方泡图发散并去掉固定内盒，向左用正分支的全尺度比较。

## 对增压估计的改进

若 $\beta\in [\beta_\chi,\beta_m)$ 且 $\kappa(\beta)=0$，对 $s\in I$ 趋于 $\beta$ 和 $h\downarrow0$，令 $r$ 为首个使 $G_s(r e_1)\le M_s(h)^2$ 的正整数，$X_r(s)=\sum_{Q_r}G_s$，$\Delta_s(h)=F_{s,h}(e_1)-G_s(e_1)$。则
$$
 \boxed{\qquad
  \frac{\Delta_s(h)X_r(s)}{M_s(h)^4 r}\longrightarrow\infty .
 \qquad}                                                             \tag{6}
$$
证明用[供体差 (6)](donor.md#近邻两端接收的同号双荷)。在其全部求和位置 $x,y$ 上，两个零场点积均至多 $M_s(h)^2$，故两点都趋远，而正场点积均至多 $2M_s(h)^2$。由 (5) 与有限移荷，$c_{s,h}(x+y-0-e_1)=o(M_s(h)^4)$ 在这些位置上一致。于是该文的 $Q_s(h)=o(M_s(h)^4)$。代入相应的下界即得 (6)。常数可在端点 $\beta_\chi<\beta_m$ 的一个相对紧邻域上选取，因该估计只用[预测尺度比较](../continuity/prediction.md#逐点的尺度比较)、两点位置和单边界，与温度积分无关。

设 $E$ 为某个闭区间 $[a,b]\subset[\beta_\chi,\beta_m)$ 上 $\kappa=0$ 的温度集合。若 $|E|>0$，令 $d_j=2^{-2j}X_{2^j}(b)$，则[磁化五次方上界 (5)](field.md#先积分再选尺度)在低端改进为
$$
        M_a(2^{-n})^5=o\!\left(2^{-n}d_{\lfloor n/6\rfloor}^2\right).
$$
事实上在该区间 $r\gtrsim h^{-1/5}$，稍向上扩大温区来使用原有上界即可。滑动红外界给 $X_r(s)\lesssim d_{\lfloor n/6\rfloor} r^2$，$r\lesssim d_{\lfloor n/6\rfloor}/M_s(h)^2$，故 (6) 意味着 $\Delta_s(h)d_{\lfloor n/6\rfloor}^2/M_s(h)^6\to\infty$ 在 $E$ 上成立。对这一非负量用 Fatou，温度积分趋于无穷。另一方面 $P_s(h)\le hM_s(h)$，$\partial_s P_s(h)=3\Delta_s(h)$，故积分至多 $C d_{\lfloor n/6\rfloor}^2 h/M_a(h)^5$，即得结论。这里仍未控制发散速度，因而尚未排除中间温区。
