# 第一根以内任意多枚同号标签的逐步比较

研究推导，待复核。沿用[首根处的二阶读数](spread.md)的有限连通铁磁图、普通正边强度和度数界。至少两个点，$N\ge2$。写
$$
  z_j=X_j+\mathrm iY_j,\qquad
  \mathcal F(p,q)=\mathbb E_0\exp\left[
       \sum_{\{i,j\}}J_{ij}(1+s_i\cdot s_j)
                   +\sum_j (p_j z_j+q_j\bar z_j)\right],
  \qquad F(y)=\mathcal F(y\mathbf1,\mathbf1).
$$
场归一为 $y=h^2/4$，$-s$ 是 $F$ 的第一根。$A$ 是有限的格点多重集。记
$$
         H_A(y)=\left.\partial_{p_A}\mathcal F(p,q)\right|_{
                                p=y\mathbf1,\ q=\mathbf1}.
$$
这里不除配分。$A+i$ 表示再放一枚标签，即使 $i$ 已出现也一样。

## 结论

固定 $S>0,\ k\ge1$。在 $0<s\le S,\ -s\le y\le S$，对 $1\le |A|\le k$，任意位置 $i$ 和它的任一邻点 $j$，有
$$
 \boxed{\qquad
        H_A(y)>0,\qquad
        H_{A+i}(y)\ge c_k H_A(y),\qquad
        H_{A+i}(y)\asymp_k H_{A+j}(y).
        \qquad}                                                     \tag{1}
$$
常数只依赖 $N,k,S$ 与所给图的局部强度及度数界。尤其在首根处，隔任意远的已加标签都可保留，允许重合。与实场图上的局部添腿不同，$y<0$ 时对应纯虚物理场，不能按原配对律作正概率局部改动。

## 在已经有标签的位置重新分槽

把[高斯单槽式](vacancy.md#从独立的二次因子开始)中的单点函数加分量下标，
$$
     \Phi_\alpha(u)=\sum_{n\ge0}\frac{u^n}{n!(\alpha)_n},
         \qquad \alpha=N/2.
$$
先在所有点用两个共用平面坐标，$Y^l$ 在以下表示辅助高斯各轴，$\xi_j=Y_j^1+\mathrm iY_j^2$，
$$
       u_j=(\xi_j+p_j)(\bar\xi_j+q_j)+\sum_{l=3}^N(Y_j^l)^2 .
$$
点 $j$ 已有 $r_j$ 枚 $A$ 标签时，积分中该点的因子为
$$
      (\bar\xi_j+q_j)^{r_j}\Phi_\alpha^{(r_j)}(u_j)
       =\frac{(\bar\xi_j+q_j)^{r_j}}{(\alpha)_{r_j}}\,
                                      \Phi_{\alpha+r_j}(u_j).        \tag{2}
$$
将最后的 $\Phi$ 按它自己的根分槽，各槽的两荷变量可以独立微扰。普通高斯的实际轴数仍为 $N$。真实配分及其各点偏导都忽略辅助对角带来的同一正常数。每次只在要观察槽的点 $i$ 取辅助方差为零，其余点的槽可以先全部按整点合计。由[任意本点方差](jump.md#任意本点方差)这和直接在该点给定邻点、用实际星场相同。

固定 $A$，将 (2) 已含的标签保留，在此基础上再求导。用 $\mu_b,D_{bc}$ 记一阶、二阶正荷偏导，此处**不除** $F'$。仍以点下标表示合计。因 (2) 前面的幂不含正荷变量，
$$
               \theta_i:=\sum_{b\in\mathcal I_i}\mu_b=H_{A+i},
        \qquad D_{ij}=H_{A+i+j}.
$$
这里 $\mathcal I_i$ 由新参数 $\alpha+r_i$ 编号。以下每步使用
$$
         \mu_b,D_{bc}\ge0,\qquad D|_{\mu^\perp}\preceq0 .            \tag{3}
$$
说明稳定条件。额外的每个线性因子 $\bar\xi_j+q_j$ 在[锥变量](vacancy.md#多一根辅助轴)中是闭锥方向上的一次式，略去常相位后其初值为实线性式，以单独的槽实现。沿每一严格未来方向其最高项非零，故与其它槽一起仍可使用同一组波算子。均值展开系数由实高斯与平面异号配对非负。固定全部 $q=1$ 后，所得正荷实稳定多项式在全一方向的最大根决定对数凹区。确实齐次化后，该根右侧各点可沿实线移向正正交象限而不经过零点，处于同一双曲方向锥中。这里用[实根与双曲方向](../../../ising-to-o-n/work/continuity/cone-heat.md#三个实根事实)。故在最大根右侧 Hessian 满足
$D\preceq\mu\mu^{\mathsf T}/H_A$，各偏导非负。

对完整 $H_A$，沿共同正荷变量的根均为实，最大根至多为 $-s$，因为可从原球面有限积对正荷逐次求导再取极限，见[首根处的正性](exclusion.md#首根处的正性)。重新分槽的截断也在复紧集上一致收敛。为得 (3)，先取 $y>-s$，其右侧至零的紧区间无根，有限截断充分大时亦然，正实轴由系数非负。在 $y=-s$ 用连续性，切向向量可以通过减去一份趋零的常表保持正交，因为下文归纳在每步开始时已有 $\theta_i>0$。辅助方差置零按同样的连续性处理。

## 一次到二次的统一步骤

以下三个前提中的常数可随 $|A|$ 变化，
$$
 \theta_i>0,\qquad
 \theta_j\asymp\theta_i\quad(j\sim i),\qquad
          \mu_b\le C\theta_i/v_b\quad(b\in\mathcal I_i).             \tag{4}
$$
$v_b$ 是 **(2) 的新根参数**。有 (4) 时，[二阶展宽的估计](spread.md#只在有限多个槽吸收)仍给
$$
 \begin{gathered}
     D_{ii}\ge c\theta_i,\qquad
             D_{ii}\asymp D_{ij}\asymp D_{jj}\quad(j\sim i),\\
     D_{bi}\le C D_{ii}/v_b,\qquad
     D_{bc}\le C D_{ii}/(v_b v_c)\quad
                              (b,c\in\mathcal I_i,\ b\ne c).          \tag{5}
 \end{gathered}
$$
确实 (3) 给原页 (5)–(6)。该页 (7) 在此处只需将最后一式的系数改为 $\alpha+r_i$。高斯分部中的额外因子 $(\bar\xi_j+q_j)^{r_j}$ 被 $\partial_{Y_j^1}-\mathrm i\partial_{Y_j^2}$ 杀掉，故同址差商的 $U_b$ 及其余式子都不变。整个计算只需 $\theta_i,\mu_b$ 的正性、可比与尾界，无须各点的 $\alpha+r_i$ 相同。

对任意 $j$，还可得
$$
       D_{ij}\ge c(\theta_i+\theta_j),\qquad
                 D_{bj}\le C D_{ij}/v_b \quad(b\in\mathcal I_i).    \tag{6}
$$
第一式用
$2D_{ij}\ge(\theta_j/\theta_i)D_{ii}+(\theta_i/\theta_j)D_{jj}$
和 (5)。第二式用同一条件负定性的
$$
        D_{bj}\le 2(\theta_j/\theta_i) D_{bi}
                         +2(\mu_b/\theta_i)D_{ij}.
$$

## 再插入的点也在本点时

由 (5)–(6)，将 $A$ 换成 $A+j$ 时，(4) 的前两项已对所有点成立，第三项在 $i\ne j$ 时也已成立。剩下 $i=j$，这一次本点全部槽须重新编号。

写 $\lambda=\alpha+r_i$，$\Phi=\Phi_\lambda$，旧根参数为 $v_b$，新根参数为 $v'$。$\Phi'=\Phi_{\lambda+1}/\lambda$，故
$$
          \sum_b\frac1{v_b-v'}=0.
$$
这里两根表没有交点，由单球面微分方程的根简单性。令 $\gamma_{bc}$ 为任一非负表，支在 $v_b<v'<v_c$，行和为 $1/(v'-v_b)$，列和为 $1/(v_c-v')$。两份总和相等且有限，可用归一化乘积。直接有
$$
 \boxed{\quad
   \frac{\Phi'(u)}{u+v'}=
       \sum_{v_b<v'<v_c}
             \gamma_{bc}(v_c-v_b)
                      \frac{\Phi(u)}{(u+v_b)(u+v_c)} .
         \quad}                                                     \tag{7}
$$
确实右边除以 $\Phi$ 后是
$-\sum_b[(v_b-v')(u+v_b)]^{-1}$。用上面的零和式与 $\Phi'/\Phi$ 的部分分式即得。取 $u=0$，得权重规范
$$
           \sum_{b,c}\frac{\gamma_{bc}(v_c-v_b)}{v_b v_c}
                                            =\frac1{\lambda v'}.
$$
故级数在复紧集上绝对一致收敛，放回高斯也可用未删槽的正级数控制。对 (7) 乘回 $(\bar\xi_i+q_i)^{r_i+2}$ 与其它因子，左边是新槽的一阶读数，右边是旧双槽的二阶读数之和。由 (5)，这个新读数至多为 $C D_{ii}/v'$，正是剩下的 (4)。

## 归纳的开始

$A=\varnothing$ 时，$y=-s$ 的 (4) 是[连通窗与高阶尾](dirichlet.md#无辅助方差的尾项)及单根性，乘回 $F'(-s)>0$ 即可。现在取 $-s<y\le S$，用 $F(y)$ 作共同分母。按[单槽正谱 (4)](vacancy.md#多一根辅助轴)，取正实轴上 $y_0=2S+1$。在全部根中将根参数 $t\le 2S+1$ 与其它根分开。前一部分在 $y$ 处的权 $1/(y+t)$ 为正，逐根均有邻点可比和槽尾上界，由同一[连通窗](pin.md)和[高阶尾式 (4)](dirichlet.md#无辅助方差的尾项)应用在这些根。大根部分的权至多为在 $y_0$ 处的固定倍，全部根的权则至少是在 $y_0$ 处的权。因此只须在 $y_0$ 有
$$
             \theta_i/F\asymp1,\qquad \mu_b/F\le C/v_b .
$$
确实第一项是实际磁化除以 $\sqrt{y_0}$，下界只留本点场也可直接由给定绝对值后的同号 Ising 符号下界及单点密度界得到。第二项用[无辅助方差 (3)](dirichlet.md#无辅助方差的尾项)中有界的真实星场。由此完成 (4) 的初值。将 (4)–(7) 逐步迭代，(6) 给 (1) 的下界，邻点可比用 (5)。证明没有将首根删槽后的配分视为非负数。

## 从同点比值传到任意位置

记
$$
              R_k(j;y)=\frac{H_{k j}(y)}{H_{(k-1)j}(y)} ,
$$
$k j$ 表示在 $j$ 放 $k$ 枚。$R_1$ 在首根右侧定义，$k\ge2$ 时包括首根。则对任意 $|A|=k-1\ge1$，
$$
           \frac{H_{A+j}}{H_A}\ge 2^{1-k}R_k(j;y).                    \tag{8}
$$
确实对 $A=B+i$，用 (6) 证明中的第一步，以 $B$ 为背景，得
$$
            \frac{H_{B+i+j}}{H_{B+i}}
                  \ge \frac12\frac{H_{B+j+j}}{H_{B+j}}.
$$
分母正性见 (1)。把 $A$ 中原有的标签逐个换成 $j$ 即可，无距离代价。

各 $R_k$ 对 $y$ 不增，对 $k$ 也不增。证明用[同号比值 (3)](../anisotropy/harmonic.md#改变场强的两个界)的稳定多项式二阶符号，保留 $q=\mathbf1$，在 $H_{(k-1)j}$ 上取正荷方向。有限逼近时在任一实无根点都可对 $\partial_{p_j}\log H_{(k-1)j}$ 沿另一非负方向取导，所得非正，因其在上半平面的虚部非正。非负方向有零坐标时可先用严格正方向逼近。取全一方向与 $j$ 方向，分别给两个单调性。再由 (1) 通过极限即可。

## 真周期立方图的二至四阶比值

下取三维最近邻偶周期立方、正紧逆温区间。由平移略去 $j$。对 $0\le h\le1$，写
$$
       S_h=M(h)/h,\qquad l_k=R_k(h^2/4)/2
                   =\frac{c_k(h)}{h c_{k-1}(h)},\qquad
        c_k(h)=\langle z_0^k\rangle_h,\qquad M=c_1 .
$$
等号用总荷平衡，零场取右极限，$S_0=\chi_L/N$。此时有
$$
 \boxed{\quad
      l_2^8 l_3^5 l_4\gtrsim S_h^9,\qquad
      l_2 l_3^{16} l_4^2\gtrsim S_h^9,\qquad
      l_2^2 l_3^2 l_4^4\gtrsim S_h^3.
        \quad}                                                       \tag{9}
$$
特别地
$$
       l_2\gtrsim S_h^{9/14},\qquad
       l_3\gtrsim \max\{S_h^{3/2}l_2^{-4/3},\
                             S_h^{1/2}l_2^{-1/18}\}
                       \gtrsim S_h^{4/9} .                           \tag{10}
$$
第一条下界已见[开迹均值 (1)](../disorder/duration.md)，$N=2$ 时可换 $2/3$。固定正场时各式也可取体极限。

先说明实场上的同点幂次比较
$$
                 c_2\ge M^4,\qquad
                 c_3\ge c_2^{5/2},\qquad c_4\ge c_3^2.              \tag{11}
$$
给定平面外的全部分量，剩余角为铁磁圆周模型，原点平面半径记为 $r$，原点角的 $k$ 次 Fourier 系数记为 $C_k$。由[双角 Gram 比较](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，$C_{k-1}^2 C_1^2\le C_k C_{k-2}$。同时 $C_2\le C_1^2$，用前节同号比值比较，将本次条件场强表作为非负背景即可。因此
$$
          C_2\ge C_1^4,\qquad C_3\ge C_2^2 C_1\ge C_2^{5/2},
                     \qquad C_4\ge C_3^2 .
$$
最后一步若 $C_2=0$，由同号比值比较也有 $C_3=0$。乘回相应半径幂，因 $r\le1$，再按 Jensen 得 (11)。

设 $s_0=S_h>2$，取 $h<H\le1$ 使 $S_H=s_0/2$。下文写 $l_k(u)$ 表示场为 $u$ 时的值，不带变量的仍是起始值。由[实场平均微分界 (2)](../disorder/average.md#有限图的微分式)，在 $h<u\le H$，
$$
 \begin{aligned}
  -u\,\partial_u\log S_u
     &\le C\frac{c_3(u)^{4/5}c_4(u)^{1/5}}{u^2 S_u}
       = C u^{6/5}l_2(u)l_3(u)l_4(u)^{1/5}\\
     &\le C u^{6/5}l_2 l_3 l_4^{1/5}.
 \end{aligned}                                                       \tag{12}
$$
用 $H^2 s_0^3\lesssim l_2$，即 (11) 的第一式及单调性，按 $du/u$ 积分，再取五次方即得 (9) 第一式。

由 (11) 第二式，$c_2(u)^{3/2}\le u l_3(u)$，所以可在 (12) 上界把 $l_2$ 换成
$$
              \min\{l_2,C u^{-4/3}s_0^{-1}l_3^{2/3}\}.
$$
按 $du/u$ 延伸到 $(0,\infty)$，在
$u_*=(s_0l_2)^{-3/4}l_3^{1/2}$
前后分别积分。两段的幂为 $6/5,-2/15$，于是
$$
              1\lesssim u_*^{6/5}l_2 l_3 l_4^{1/5}
                      =s_0^{-9/10}l_2^{1/10}l_3^{8/5} l_4^{1/5}.
$$
这给 (9) 的第二式。同理由 (11) 第三式，$c_3(u)\le u l_4$，所以 (12) 另有上界 $C u^{-4/5}l_4^{6/5}/s_0$。分段点换成 $(l_4/(s_0l_2 l_3))^{1/2}$，即得 (9) 第三式。当 $S_h\le2$ 时，各 $l_k$ 的正下界由 (1) 给出。这里首根确有一致上界，因为
$$
     2V\sqrt s\ \ge\ \log (F(s)/F(0))
          \ \ge\ \tfrac12 s F'(0)/F(0)=s V S_0 .
$$
中间一步用 $F$ 的一元实根乘积，每根参数至少 $s$，且 $S_0\ge1/N$。至此 (9) 成立，(10) 由 $l_4\le l_3\le l_2\le S_h$ 得出。

## 第一根的后果

令 $-s\le y\le0$。由单调性，(9) 的三项下界对 $l_k=R_k(y)/2$ 仍成立，右边取 $S_0$。用 (8) 还得到
$$
  \frac{H_{a+b}(y)}{H_a(y)}\gtrsim\chi_L^{9/14},\qquad
  \frac{H_{a+b+c}(y)}{H_{a+b}(y)}\gtrsim\chi_L^{4/9}.
$$
这里 $a,b,c$ 可为任意位置，允许重合。在 $y=-s$，$V D_{ii}=R_2(-s)$，故当 $\chi_L$ 充分大，每一普通邻点 $j$ 都有
$$
                   D_{ij}-D_{ii}\asymp D_{ii}
                         \gtrsim \chi_L^{9/14}/V
$$
由[二阶展宽 (2)](spread.md#结论)。同一差的比较对 $-s\le y\le0$ 的 $H_{i+j}-H_{2i}$ 与 $H_{2i}$ 也成立，原页证明将 $1/V$ 换成 $H_i$，其余槽等式和条件负定性见本页 (3)–(5)。这里不能把同号项单独当作真实变温导数。
