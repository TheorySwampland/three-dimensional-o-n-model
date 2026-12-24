# 任意分量的 Bethe 精度与两端向量球谐

研究推导，待复核。将原单元 [XY 的全图 Bethe 比较](../../../ising-to-o-n/work/non-gaussianity/extension/bethe.md#两个符号)的两个逐项符号推广到任意整数 $N\ge2$。这里的证明不使用平面净流。不同边的两项用两枚独立复零向量。同一边出现两次时，余下一个标量核，用球谐特征值上的凹性。

## 结论

有限零场铁磁球面图，单位自旋，权为 $\exp(\sum_{ij}J_{ij}s_i\cdot s_j)$，每条无向边计一次。令 $d=N-1$，$G_{ix}=\langle s_i\cdot s_x\rangle$。在每条边 $e$ 上记
$$
    u_e=\frac{I_{N/2}(J_e)}{I_{N/2-1}(J_e)},\qquad
                 k_e=\frac{u_e}{1-u_e^2}.
$$
$u_e$ 是只保留这一条边时的点积均值；边强为零时两数都取零。定义实对称阵
$$
       P_{ii}=1+\sum_{j}k_{ij}u_{ij},\qquad P_{ij}=-k_{ij}\quad(i\ne j).
$$
则无条件有
$$
 \boxed{\quad M=I-PG\ \text{逐项非负},\qquad
                 R=P-PGP\ \text{非对角逐项非正} .\quad}             \tag{1}
$$
特别地，$P\succ0$ 时，
$$
                 \boxed{\qquad G^{-1}\succeq P .\qquad}             \tag{2}
$$
还有 $G\le P^{-1}$ 的逐项比较。确实此时 $P^{-1}$ 逐项非负，可取 $c$ 充分大展开 $I-P/c$ 的几何级数。故 $G=P^{-1}-P^{-1}M$ 得到逐项比较。取 $v=P^{-1}\mathbf1>0$，则 $Rv=M\mathbf1\ge0$，故 $\operatorname{diag}(v)R\operatorname{diag}(v)$ 非对角非正、行和非负，必半正定。由 $PGP\preceq P$ 即得 (2)。

对三维偶环面令 $u=u(\beta)$。由 (1)，
$$
           5u<1\quad\Longrightarrow\quad
                 \chi_L(\beta)\le\frac{1+u}{1-5u}.
$$
这直接用 $P\mathbf1=(1-5u)\mathbf1/(1+u)$。下面的 (1) 本身不要求 $5u<1$。本页未证明任意两条普通键的协方差非负，也未将磁化率上界推进到实际临界点。

## 二种向量球谐

以 $P_l$ 记归一带状球谐，$P_l(1)=1$，与上面的矩阵按下标区别。写 $c=s\cdot t$。取独立于自旋的均匀正交二标架 $a,b$，记 $v=a+\mathrm i b$，则 $v\cdot v=0$，内积按复双线性延伸。定义
$$
       W_l(s,t)=
       \frac{\mathbb E_v\left[\bar v (v\cdot s)^{l+1}
                                         (\bar v\cdot t)^l\right]}
                 {\mathbb E_v |v\cdot s|^{2l+2}} .
$$
分母是正常数。两变量的球谐次数为 $(l+1,l)$，交换位置另得 $(l,l+1)$。由正交协变性，$W_l$ 是 $s,t$ 张成空间内的实向量。分别与 $s,t$ 作内积，用另一变量的带状球谐及在两方向相等时的值，可得
$$
             W_l(s,t)\cdot s=P_l(c),\qquad
             W_l(s,t)\cdot t=P_{l+1}(c).
$$
特别 $W_0=s$。以下用 $\nabla_s$ 表示关于第一球面的梯度。由 $(1-c^2)P_l'=l(P_{l-1}-cP_l)$ 及三项递推，
$$
     W_l(s,t)=sP_l(c)-\frac{\nabla_sP_l(c)}{l+d-1},\qquad
     W_{l-1}(t,s)=sP_l(c)+\frac{\nabla_sP_l(c)}{l}
                    \qquad(l\ge1).
$$
记
$$
   A_l=\frac{l+d-1}{2l+d-1},\qquad B_l=\frac{l}{2l+d-1},
     \qquad A_0=1,\ B_0=0 .
$$
因此
$$
 \begin{aligned}
  sP_l(c)&=A_l W_l(s,t)+B_l W_{l-1}(t,s),\\
  \nabla_sP_l(c)&=-l A_l W_l(s,t)+(l+d-1)B_l W_{l-1}(t,s).           \tag{3}
 \end{aligned}
$$
次数为负的项总是省去。全体 $W_l$ 及其交换在两独立球面上两两正交，因各自的有序次数不同。由 (3)，它们可以展开形如 $s f(c)+t g(c)$ 的向量多项式。以下解析核的展开也绝对一致收敛。具体地，所用标量函数为多项式乘固定指数，截断 Taylor 级数的余项有阶乘衰减。第 $l$ 次标量投影的上确界至多为球谐维数乘该次以前的截断余项上界。维数只随 $l$ 多项式增长，(3) 第一行的系数至多为一，$W_l$ 的上确界也至多多项式增长，例如由 $|P_l|\le1$ 与多项式导数界可见。

### 在任意图上的非负配对

让其余边各带非负整数次的点积幂。取任意两个上述向量球谐，放在任选的两对点上，点允许重合。它们的内积乘其余全部因子后，对各点独立球面积分得到非负数。只放一个向量球谐和一根自旋时也成立，因为自旋本身可用 $W_0$。

事实上，固定两枚复零向量 $v,w$，在各点作球面偶矩配对。原有点积及全部配对只形成圈和在外腿之间的路径，圈给正因子，路径两端的向量直接作双线性内积。还计入两个向量球谐的自由端 $\bar v,\bar w$ 相互作的一次内积。于是 $v,\bar v$ 的总数相等，$w,\bar w$ 的总数相等。同向量互配给零，$v$ 与 $\bar v$ 或 $w$ 与 $\bar w$ 给二。剩余的配对中，$v\cdot w$ 和 $\bar v\cdot\bar w$ 的次数必相等，$v\cdot\bar w$ 和 $\bar v\cdot w$ 的次数亦相等。所以每项都是非负数。对复标架平均即得结论。

同理可以同时放两枚标量 $P_l$，或只放一枚。用 $\mathbb E_v[(v\cdot s)^l(\bar v\cdot t)^l]$ 除以在 $s=t$ 处的常数即可。下文用到一枚标量的结论。对其余普通边按指数展开再求和，正号保持。这里控制的是两枚特殊读数，不能把任意多个独立复标架的交叉内积都成对取模。

## 单边比值的两个差分

设 $J>0$ 固定，$c$ 在两独立均匀球面下的律为 $\omega_N$，令
$$
    h_l=\int e^{Jc}P_l(c)\,d\omega_N(c),\qquad
    r_l=h_{l+1}/h_l,\qquad u=r_0,\quad k=u/(1-u^2).
$$
以下证明
$$
 \boxed{\quad
      k(u-r_l)\le l/d,\qquad
      k(1/r_l-1/u)\ge l/d,\qquad
      A_l(1/r_l-r_l)-B_l(1/r_{l-1}-r_{l-1})\le1/k .
        \quad}                                                       \tag{4}
$$

由[单球面指数读数](jack.md#卷积的有限格点)，
$$
    h_l=\sum_{j\ge0}\frac{J^{l+2j}}{2^{l+2j} j!(N/2)_{l+j}} .
$$
因此 $h_l>0$ 且 $h_l= (2/J)^{N/2-1}\Gamma(N/2)I_{N/2+l-1}(J)$。直接用级数可得
$$
   a_l:=h_l'/h_l=l/J+r_l,\qquad
   1/r_l=(N+2l)/J+r_{l+1},\qquad
   r_l'=1-r_l^2-(d+2l)r_l/J .
$$
撇号在本节均对 $J$ 微分。

**前两个差分。** 记 $\Delta_l=r_l-r_{l+1}$。有 $\Delta_l>0$，且随 $l$ 递减。第一条在小 $J$ 成立，两递推首次相等时 $\Delta_l'=2r_{l+1}/J>0$，不可能从上接触。再由倒数递推
$$
      1/r_l-1/r_{l-1}=2/J-\Delta_l>0\qquad(l\ge1).
$$
$\Delta_l-\Delta_{l+1}$ 在小 $J$ 也为正，若首次为零，记共同值为 $v$，则由三条 Riccati 式得到导数 $4v/J-2v^2>0$，仍矛盾。这里用 $v=\Delta_{l+1}<2/J$。因此 $1/r_l$ 的相邻增量递增。

只须检查 $l=1$。写 $q=h_2/h_0=1-Nu/J$，有
$$
                  (Nu^2-1)/d\le q\le d u^2/(N-u^2).                \tag{5}
$$
下界是 $c$ 在指数倾斜下的方差非负。上界等价于 $H=u(N-u^2)-J(1-u^2)\ge0$。在零附近，
$$
       H=\frac{N-2}{N^3(N+2)}J^3+O(J^5)\quad(N>2),\qquad
       H=J^5/192+O(J^7)\quad(N=2).
$$
若 $H=0$，用 $u'$ 的递推及 $J=u(N-u^2)/(1-u^2)$ 得
$$
               H'=\frac{u^2(1-u^2)(N+u^2-2)}{N-u^2}>0 ,
$$
排除首次为零。把 $r_1=q/u$ 代入 (4)，$l=1$ 的头两条恰为 (5)。

**最后一个差分。** 令 $\lambda_l=l(l+d-1)$。对数导数有
$$
       a_l'=1+\lambda_l/J^2-(d/J)a_l-a_l^2 .
$$
故 $a_{l+1}>a_l$，因为零附近严格，接触时差的导数严格正。再令
$$
       z_l=\frac{a_{l+1}-a_l}{2l+d},\qquad
             z_l'=\frac1{J^2}-(d/J+a_{l+1}+a_l)z_l .
$$
$z_l$ 随 $l$ 递减。确实在零附近 $z_l\sim1/[(2l+d)J]$，首次相等时 $z_l'-z_{l+1}'>0$。注意
$$
       1/r_l-r_l=(2l+d)(1/J+z_l),\qquad
       A_l(2l+d)-B_l(2l+d-2)=d .
$$
因此 (4) 末式的左边至多 $d(1/J+z_l)\le d(1/J+z_0)=1/k$。

## 单边余项

对单边 $e$ 的两个端点，先按某个方向写 $s,t$，定义
$$
       V(s,t)=k(t-u s)-\frac{J}{d}(t-cs),\qquad c=s\cdot t .
$$
在图中记为 $V_{ij}$，取 $s=s_i,t=s_j$ 及此边的参数。$e^{Jc}V(s,t)$ 在两种向量球谐上的系数全非负。只须看内积的符号。确实，
$$
 \begin{aligned}
 \int e^{Jc} V(s,t)\cdot W_l(s,t)
       &=k(h_{l+1}-u h_l)+\frac l d h_l,\\
 \int e^{Jc} V(s,t)\cdot W_l(t,s)
       &=k(h_l-u h_{l+1})-\frac{l+d}d h_{l+1}.
                                                                    \tag{6}
 \end{aligned}
$$
这里积分都用两独立球面先验。两式的 $k$ 项直接用 $W_l$ 的两个内积。另一项用 $J(t-cs)e^{Jc}=\nabla_s e^{Jc}$ 及梯度分部。例如第一式中 $W_l$ 的切向部分为 $-\nabla_sP_l/(l+d-1)$，梯度配对给 $-l h_l$；第二式中 $W_l(t,s)$ 的切向部分为 $\nabla_sP_{l+1}/(l+1)$，给 $(l+d)h_{l+1}$。结果由 (4) 头两式非负。

还需要同一边的标量余项。令
$$
     D(s,t)=\frac1d\operatorname{tr}\big((I-tt^{\mathsf T})
                                      \partial_t V(s,t)\big),
     \qquad B(c)=V(s,t)\cdot V(t,s)-D(s,t).
$$
$\partial_t$ 是对第二个向量的欧氏导数，$D=k-J/d+J(1-c^2)/d^2$。则
$$
                  \boxed{\qquad \int e^{Jc} B(c) P_l(c)\ge0
                                        \qquad(l\ge0).\qquad}        \tag{7}
$$

**同边计算。** 置 $b=1+k u=1/(1-u^2)$。在第二个端点对向量场 $V(s,t)P_l(c)$ 作球面分部。投影到切向后，散度等于欧氏导数与切投影收缩再减 $d$ 倍法向分量，故 (7) 左侧等于
$$
        \int e^{Jc} V(s,t)\cdot
             \left[(k s-bt)P_l(c)+\frac1d\nabla_t P_l(c)\right].       \tag{8}
$$
这里 $V(t,s)$ 中的 $-J(s-ct)/d$ 正好与分部时指数的梯度抵消。

对 (3) 的两项记
$$
 \begin{array}{c|ccc}
      \sigma & p_\sigma & v_\sigma & b_\sigma\\ \hline
      + & A_l & r_l          & b+l/d\\
      - & B_l & 1/r_{l-1}    & b-(l+d-1)/d
 \end{array}
$$
$l=0$ 时整行负号项略去。将 (3)、(6) 用于 (8)，除以 $h_l$ 后恰得
$$
 \begin{aligned}
      &\sum_\sigma p_\sigma
           \left[(k^2+b_\sigma^2)v_\sigma-k(2b-1)\right]\\
     ={}&\sum_\sigma p_\sigma\,\frac{(k-b_\sigma v_\sigma)^2}{v_\sigma}
                +k^2\left[\frac1k-
                         \sum_\sigma p_\sigma(1/v_\sigma-v_\sigma)\right].
                                                                    \tag{9}
 \end{aligned}
$$
为核对第一行，正号项由 $kW_l(s,t)-b_+ W_l(t,s)$ 给出。与 $e^{Jc}V$ 的两个球谐内积除以 $h_l$ 后为 $k(v_+-u)+l/d$ 和 $k-b_+ v_+$。负号项改为 $k W_{l-1}(t,s)-b_- W_{l-1}(s,t)$，对应两数为 $k(v_--u)-(l+d-1)/d$ 和 $k-b_- v_-$。平方配方时用 $\sum_\sigma p_\sigma b_\sigma=b$。方括号由 (4) 末式非负，于是 (7) 成立。

## 全图收缩

记
$$
    U_i=s_i-\sum_j\frac{J_{ij}}d(s_j-C_{ij}s_i),
         \qquad C_{ij}=s_i\cdot s_j,\qquad
    (Ps)_i=U_i-\sum_j V_{ij}.
$$
对任意依赖全部自旋的光滑向量 $F$，在 $i$ 点的球面分部给
$$
       \langle U_i\cdot F\rangle=
           \frac1d\left\langle
                \operatorname{tr}\big((I-s_i s_i^{\mathsf T})
                                            \partial_{s_i}F\big)\right\rangle .
                                                                    \tag{10}
$$
取 $F=s_x$ 得 $\langle U_i\cdot s_x\rangle=\mathbf1_{i=x}$。因此
$$
                  M_{ix}=\sum_{j\sim i}\langle V_{ij}\cdot s_x\rangle\ge0 .
$$
每项的符号由 (6) 及两枚向量球谐的非负配对得到，要把 $ij$ 这条边的指数放在 $V_{ij}$ 上展开。

对 $i\ne x$，由 $R=MP$ 得
$$
 \begin{aligned}
 -R_{ix}
     &=\sum_{j\sim i,\ y\sim x}
                      \langle V_{ij}\cdot V_{xy}\rangle
                     -\sum_{j\sim i}\langle V_{ij}\cdot U_x\rangle\\
     &=\sum_{\substack{j\sim i,\ y\sim x\\
                      \{i,j\}\ne\{x,y\}}}
                      \langle V_{ij}\cdot V_{xy}\rangle
                   +\mathbf1_{i\sim x}\langle B(C_{ix})\rangle
       \ \ge0 .
 \end{aligned}
$$
第二个和由 (10) 至多留下 $j=x$，正是 $D(s_i,s_x)$ 的均值。异边的两指数各放在其余项上，用 (6) 及非负配对。两边即使共一个端点，复零向量的配对仍然适用。同边由 (7) 与一枚标量球谐的非负配对。至此完成 (1)。
