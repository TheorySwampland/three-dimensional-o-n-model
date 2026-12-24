# 两枚三荷的五条指定路径在高荷点附近至少留下三臂时间

**研究推导，待复核。** 沿用[真点三荷的普通磁腿](pole.md)及[两色开块](vanishing.md)的三维最近邻球面、固定有限 $N\ge3$、周期磁化率端点 $\beta_*$、W 和相同极限次序。要求[逐端次数](pole.md#单端不超过三次)中固定比例的共同性及[两访短距界 (8)](vanishing.md#短距只在二阶出现)，可取[正比例半径](decade.md)中的进一步正比例选取。这里不用三荷零投影的反设。

## 记号

$A,B$ 取在 $0,e_1$ 附近的两枚充分小的固定空间盒。$U$ 是[普通磁窗](pole.md#普通窗及一枚实张量)中的中面非负平滑紧支窗，横向两坐标都大于二。对 $i/R=x\in A,\ j/R=y\in B$，用有编号的指定配对表
$$
                 \Pi_{ij}=\Pi(ij,iU,iU,jU,jU) .
$$
五根路径以 $p$ 为编号，$L_p(v)=m_R^{-1}\sum_z v(z/R)T_z^p$，$m_R=R^3 b_R$，$T_z^p$ 是未定标的实际时间。

取非负光滑窗 $\psi$ 支于 $\{1<|v|<2,\ v_1>1/4,\ v_2<-1/4\}$，并使 $\alpha \int \psi G=1$。对 $x$ 取如下小壳平均，$l_0$ 固定充分小，
$$
       W_n^x=\frac1n\sum_{k=1}^n w_{k,x},\qquad
       w_{k,x}(z)=l_k^{-2}\psi((z-x)/l_k),\qquad
                   l_k=l_0\,4^{-k}.
$$
$W_n^y$ 同样使用反向母窗 $\psi(-v)$。先固定 $n$ 取格距极限，最后送 $n$。这些窗只占一个角区。

在 $i,j$ 上按 $R^{-6}$ 求和，各个配对表另除以 $k_R$。记所得未归一积分为 $\mathcal J_R$，即
$$
          \mathcal J_R(F)=\frac1{R^6 k_R}
             \sum_{i/R\in A,\ j/R\in B}\int F\,d\Pi_{ij}.
$$
质量有共同上界，由[两枚分离三荷 (1)](vanishing.md#三枚三荷的分离费用)及把两中心放在不同零方向即可。则
$$
           \boxed{\quad
            \lim_{n\to\infty}\limsup_R
               \mathcal J_R\Big(3-\sum_p L_p(W_n^x)\Big)_+=0 .
              \quad}                                               \tag{1}
$$
式中正部取在被积量上，$x$ 换成 $y$ 也成立。这是总时间的单向下界。

## 一枚三荷和三条普通腿

先在 $i/R=x\in A$ 处取三条有编号的 $i\to U$，三桥测度除以 $\sqrt{k_R}$ 后记为 $\mathcal I_i$。有
$$
       \lim_{n\to\infty}\limsup_R\sup_{i/R\in A}
          \mathcal I_i\left(\sum_{p=1}^3
                                  |L_p(W_n^x)-1|^2\right)=0 .       \tag{2}
$$
只读一处高荷就能分别强制三条臂的时间，哪怕在两枚高荷之间还不知道桥的极限。

写 $X,Y,Z$ 为前三根实色，$e=(e_1+\mathrm i e_2)/\sqrt2$，$z=e\cdot\mathbf S$。其余色在以下矩阵中取零。对角无迹 $T$ 的真张量 $D_{R,T}$ 用[所引定义](pole.md#普通窗及一枚实张量)。以 $D^q_{R,T}$ 表三根路径扣量后余图的同一读数，含实际半径。

对任意实多项式 $P$ 有
$$
 \begin{aligned}
  \frac{\langle X_iY_iZ_i X_UY_UZ_U P(D_{R,T}(w))\rangle}{\sqrt{k_R}}
       &=\mathcal I_i\left[
          \left\langle P\left(D^q_{R,T}(w)+
                        \sum_{p=1}^3 T_{pp}L_p(w)\right)\right\rangle_q\right],\\
  \frac{\langle z_i^3\bar z_U^3 P(D_{R,S}(w))\rangle}{6\sqrt{k_R}}
       &=\mathcal I_i\left[
          \left\langle P\left(D^q_{R,S}(w)+
                        \sum_{p=1}^3 L_p(w)\right)\right\rangle_q\right],
                          \qquad S=\operatorname{diag}(1,1,-2).
 \end{aligned}                                                       \tag{3}
$$
第一行三根异色实腿固定三种配对的轴，逐条把狄利克雷时间份额归给本色。第二行两轴势相同，复平面内同号腿不能自配，对侧的 $3!$ 种配法相同。每根所配的臂都在平面内，故都给 $+L_p(w)$。这也可直接用[共同底层测度](../traceaxis/color.md#一份公共的底层测度)在该平面与其余色分块来验证。特别地，余图无迹项的条件均值精确为零，应用平方多项式时可以把它的条件方差舍去。

令 $w=W_n^x$。对第一行用 $P(t)=(t-\sum_{p=1}^3 T_{pp})^2$，第二行用 $P(t)=(t-3)^2$。由[单中心的三次式 (1)](pole.md#结论)和该页的真张量取限，两个左边在固定 $n$ 下只需用高斯 Wick 配对，整个乘同一常数 $a$。具体地把该点换成对应的正规序三次式，每枚张量换成 $\alpha{:}\mathbf X^{\mathsf T}T\mathbf X{:}/2$ 或相应的 $S$ 版本。各对角势保持颜色，故配对中直到终端始终有三根从中心出发的线。系数 $\alpha/2$ 的二腿插入在路上有两种次序，合为 $\alpha$。

核对在送 $n\to\infty$ 时的收缩。令 $p=G U$，在当前盒的邻域有统一光滑界。一条不含标记的线给 $p(x)$，放一枚标记的线给
$$
            \alpha\int G(x-z) w_{k,x}(z)p(z)\,dz
                                      =p(x)+O(l_k).
$$
这里先不乘矩阵本征值。若两枚在同一条线上，$l_k<l_j$ 时从小壳先到大壳给 $p(x)+O(l_j+l_k/l_j)$，反序至多 $C l_k/l_j$。这是第二份牛顿核在小壳作一次替换，以及反向时在小壳积分 $O(l_k)$。同档总费用 $O(1)$。两枚标记另自成闭圈时，上界为
$$
       C\iint w_{k,x}(z)w_{j,x}(z') G(z-z')^2\,dz\,dz'
                       \lesssim \frac{\min(l_j,l_k)}{\max(l_j,l_k)}.
$$
这用到了 $G^2$ 可积，允许同档。所有这些误差按档平均都趋零。故在两行中 $P$ 的读数分别只剩 $P(\sum T_{pp})$ 和 $P(3)$，均为零。取两枚独立的本征值差以及上面的总和，用 (3) 的条件方差正性即得 (2)。

## 允许保留第二处标记

按[余图的两色读数 (4)](vanishing.md#一条普通桥上的非负读数)取 $U\to U$ 的一条普通桥 $\Gamma$，并以 $Y,Z$ 两根实际余图实轴开边。记 $H_A,H_B,S$ 及 $\mathbb E_*$ 同该页。对 $\Gamma$ 中的一次时间标记 $t$ 及其位置 $i$ 记
$$
              W_\pm(t)=\int_{\Gamma\ \text{在 }t\text{ 后、前}}
                                      W_n^{i/R}(\Gamma_s)\,ds ,
$$
以 $+$ 表以后、$-$ 表以前，路径时间按 $m_R$ 定标。固定 $\varepsilon>0$，在 $H_A$ 中只保留 $|W_+(t)-1|+|W_-(t)-1|>\varepsilon$ 的时间，得 $\widetilde H_A$。准确地，在求和中把各 $T_i$ 换成该事件上的未定标停留时长，允许该事件在同一停留内改变。于是
$$
               \lim_{n\to\infty}\limsup_R
                             \mathbb E_*\widetilde H_A=0 .          \tag{4}
$$
确实，按前引 (5) 中单个位置的时间切口等式，保留标记前后的两条路径后，有
$$
         \mathbb E_*\widetilde H_A
                 =\frac2{R^3}\sum_{i/R\in A}
                     \mathcal I_i\{
                       |L_1(W_n^x)-1|+|L_2(W_n^x)-1|>\varepsilon\}.
$$
其中一条可反向读取，时间占用不变。故 (2) 适用。

进一步，
$$
               \lim_{n\to\infty}\limsup_R
                             \mathbb E_*[\widetilde H_A H_B]=0 .    \tag{5}
$$
确实[分离三点界 (6)](vanishing.md#一条普通桥上的非负读数)和[短距二阶界 (8)](vanishing.md#短距只在二阶出现)都不使用零投影。对 $H_B$ 作该页最后一节的截断，在截断以前都以 $\widetilde H_A\le H_A$ 处理，最后 $H_B\le K$ 部分改用 $K\mathbb E_*\widetilde H_A$ 即可。这里先固定 $L,\eta,K$，送格距后送 $n$，再顺次送 $K$、$\eta$ 及 $L$。

将 (5) 中的 $H_A$ 与 $H_B$ 各取一种不同实色，指定在 $\Gamma$ 上先读 $i$ 后读 $j$，其余图的两根臂由不同色强制配对。切开以后，$\Gamma$ 的三段正是
$$
                   U\longrightarrow i\longrightarrow j
                                  \longrightarrow U .
$$
因此在 $\mathcal J_R$ 下，任选一条 $iU$ 及一条 $jU$，有
$$
     L_{iU}(W_n^x)\longrightarrow1,\qquad
            L_{ij}(W_n^x)+L_{jU}(W_n^x)\longrightarrow1             \tag{6}
$$
于先送格距再送 $n$ 的测度意义。两份 $U$ 的同侧臂可交换编号，故 (6) 对每个选择同时成立。把第一式用于两条 $iU$，第二式只用一次，最后一条剩下的 $jU$ 时间非负，已得 (1)，因为被积量至多三且总质量有界。以 $y$ 为中心交换两盒即可。
