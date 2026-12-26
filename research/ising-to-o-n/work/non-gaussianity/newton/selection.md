# 按真起点分别筛选切口的磁相关

**研究推导，待复核。** [起点定位](locate.md)保留真起点后比较两组分离的切口。以下允许切口高度集中，按起点逐个筛选，比较所得切口窗与远窗的条件磁相关。代价只用一条外桥的两访，距离求和在所有 $\rho<3$ 可用。

## 两张确定图

固定两张同顶点集的有限零场铁磁球面图，半径和边强可各自不同。第一张分量数至少一，用 $K$ 表单实色二点，实色含实际半径并乘 $\sqrt2$。第二张是圆周图，用 $V$ 表同一单位的二点，$z$ 是两个含半径的实坐标的复组合，不乘 $\sqrt2$。给非负窗 $F,W$ 和非负表 $\lambda$。令
$$
 \begin{gathered}
  h_i=V(i,W),\qquad L=V(W,W),\qquad
  d_{ij}=\tfrac12\langle z_i z_j\bar z_W^2\rangle,\qquad
  D=\sum_{ij}\lambda_i\lambda_j K(i,j)d_{ij},\\
  p_x(i)=\lambda_i K(i,x),\qquad
  \mathcal R(q)=\frac{V(q,W)}{\sqrt{V(q,q)L}}\quad(q\ge0).
 \end{gathered}
$$
分母零时取零，下同。$0\le\mathcal R\le1$。则有绝对常数 $C$ 使
$$
 \boxed{\quad
   \sum_x\frac{F_x}{K(x,F)}
           \sup_{0\le q\le p_x}\big[V(q,W)\mathcal R(q)\big]^2
       \ \le\ C D .
       \quad}                                                       \tag{1}
$$
各个 $x$ 的筛选可以不同。两张图除使用相同的位置以外无需相容。特别还给出
$$
       \sum_x F_x\sup_{0\le q\le p_x} V(q,W)\mathcal R(q)
                         \le C\sqrt{K(F,F)D} .                       \tag{2}
$$
确实 $F_x>0$ 时，若 $K(x,F)=0$ 则 $K(x,x)=0$、$p_x=0$，故可用 Cauchy。

### 逐项平方与算子平方

记 $D_0$ 为对角阵，对角元 $a_x=F_x/K(x,F)$。由可逆 Markov 核 $K(x,y)F_y/K(x,F)$ 或逐项用两数平方和，有
$$
                0\preceq D_0^{1/2}KD_0^{1/2}\preceq I .
$$
此处只在 $a_x>0$ 的支撑上看转移，正权固有向量为 $(\sqrt{F_x K(x,F)})_x$。任取 $q_x(i)=c_{xi} p_x(i)$，其中 $0\le c_{xi}\le1$。对于非负 $t_x$ 置
$$
 \begin{aligned}
   P_{ix}&=c_{xi} K(i,x),\qquad
   A=\operatorname{diag}(a_x t_x),\\
   M&=P A P^{\mathsf T},\qquad
   H=P A K A P^{\mathsf T}.
 \end{aligned}
$$
对每个 $i,j$ 在[逐点停报 (1)](../onset/clock.md)使用两端 $i,j$ 及速率 $a_x t_x c_{xi}c_{xj}$，得
$$
      M_{ij}^2\lesssim K(i,j) H_{ij}.
$$
事实上，停报分母以外的两重和中，第一位置 $x$ 的 $c_{xj}$ 和第二位置 $y$ 的 $c_{yi}$ 都可舍去，余者正是 $H_{ij}$。停报比较亦有[一维版本](../onset/clock.md#一维补块)。另一方面，由上面的算子收缩，
$$
          H\preceq P\operatorname{diag}(a_x t_x^2)P^{\mathsf T}.    \tag{3}
$$
这一步没有对矩阵的逐项大小作同方向的断言。

设 $L>0$，$J_x=V(q_x,W)$，$s_x^2=V(q_x,q_x)$。按[逐对双角比较](../arrival/apart.md#有限图上保留位置对)有
$$
             h_i h_j\le\sqrt{2d_{ij}(L V(i,j)+h_i h_j)}.
$$
乘 $\lambda_i\lambda_j M_{ij}$ 后用逐项平方和 Cauchy，得到
$$
 \begin{aligned}
   \left(\sum_x a_x t_x J_x^2\right)^2
       &\lesssim D\sum_{ij}\lambda_i\lambda_j
                                H_{ij}\big(L V(i,j)+h_i h_j\big)\\
       &\le D\sum_x a_x t_x^2(Ls_x^2+J_x^2)
        \ \le\ 2D\sum_x a_x t_x^2 Ls_x^2 .
 \end{aligned}
$$
第二步用 (3)，因为与 $H$ 作迹配对的矩阵半正定。取 $t_x=J_x^2/(Ls_x^2)$，约去一份相同的和，即得 (1)。若 $L=0$ 则左端全零。上确界也可只取有理筛选系数再取极限，因为 $J_x\mathcal R(q_x)$ 在零分母处连续。

## 临界格点的后果

取三维最近邻零场铁磁单位球面模型，固定整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。沿用[两种资料](locate.md#两种资料)的 $r,s,g,b,X,u,v$ 和 $\lambda,F,W$。即
$$
  b_l\lesssim b_r(r/l)^\rho\ (1\le l\le r),\quad
  X_s\lesssim s^3 g_s,\quad 3/2<\rho<3,\qquad
  u=g_s/g_r,\quad v=b_s/b_r .
$$
取充分大的二进 $r$，$s/r$ 足够大。$\lambda$ 是 $Q_r$ 上的均匀概率，$F$ 为 $Q_{C r}$ 上均匀概率除以 $\sqrt{g_r}$，$W$ 为 $3s e_1+Q_{s/100}$ 上均匀概率除以 $\sqrt{g_s}$，$C$ 固定充分大。也可按[厚壳两窗](cross.md#两座窗和一次换色)选内窗使之与 $\lambda$ 分离，保持该处位置与支撑并按以上方式定标。

在大偶周期图上给定一个二维块的平方半径表，用 $V$ 表此圆周图的二点，用 $K$ 表互补球面图的二点。也可把补块再分出任何正维子块，给定各块平方半径，只用这一子块作 $K$。给定所选各表，两张图条件独立。以 $\mathbb E$ 表初图的振幅平均，则
$$
  \mathbb E D=\tfrac12\int T(\lambda)^2\,d\mu_{WW},\qquad
  m=\mathbb E\sum_x F_x V(p_x,W)=\int T(\lambda)\,d\mu_{FW}.
$$
由[按实色拼接](../arrival/apart.md#有限图上保留位置对)，$D$ 中两枚标记保留在同一条桥。取充分大的固定整数 $k$，$\theta=(k-2)/(k-1)$，则
$$
           \limsup_{\rm vol}\mathbb E D\lesssim_k b_r^2 v^\theta,
             \qquad\liminf_{\rm vol}m\gtrsim b_r\sqrt u .
$$
第一式由[两访及固定高矩](../arrival/planes.md#内外尺度)只用其中的外桥，单一圆周加一实色同样适用，或直接由[外桥时间矩](../arrival/apart.md#从外窗出发后在内盒的访问矩)在整盒插值。第二式用[内外一访下界](../arrival/distant.md#内外磁窗)，其厚壳和普通增长只需 $\rho<3$。

在[真实的一访取样](locate.md#保留两组分离切口)中给出真起点 $x$ 和上述振幅资料，联合律相对初图振幅律乘计数是 $F_x V(p_x,W)/m$。以 $\mathbb E_*$ 表该概率平均。给定资料后切口位置的分布为 $p_x(i)h_i/V(p_x,W)$。故筛选 $q_x(i)=c_{xi}p_x(i)$ 的接受率为 $V(q_x,W)/V(p_x,W)$。由 (2) 对振幅取期望，因 $\mathbb E K(F,F)\lesssim 1$，有
$$
 \boxed{\quad
  \limsup_{\rm vol}\mathbb E_*
     \sup_{0\le q\le p_x}
               \frac{V(q,W)}{V(p_x,W)}\,\mathcal R(q)
                     \ \lesssim_k\ \frac{v^{\theta/2}}{\sqrt u}.
       \quad}                                                       \tag{4}
$$
因此若 $v=o(u^{2+\eta})$，$\eta>0$，选 $(2+\eta)\theta>2$，即使按这两张图和起点事后选择，接受率乘磁相关除以 $\sqrt u$ 的上确界也要在一次均值下趋零。反之，若能以固定正概率保留固定比例的切口并使磁相关至少为 $c\sqrt u$，即可在这些尺度得到 $v\gtrsim_k u^{2/\theta}$。这里还没有证明这种筛选存在。对本节的三维格点，后来的[无损跨距](../onset/ratio.md)已直接排除 $v=o(u^{2+\eta})$，不依赖这种筛选。
