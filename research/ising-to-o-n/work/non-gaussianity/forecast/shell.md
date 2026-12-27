# 三个颜色的薄球壳排除径向余核

**研究推导，待复核。** 本页是连续核引理。只用三个颜色、逐点实横向报告和两枚非负方向。检验的是同一个零方向分量形成的双线性型。两端球壳让磁核本身在二阶比较里接近取等，第三壳产生严格负项。

## 设定与结论

在 $\mathbb R^3$ 上取非零正 Yukawa 混合 $G$，即为 $e^{-m|x|}/(4\pi|x|)$ 的正测度混合，且 $G(t)\lesssim t^{-\rho}$ 于 $0<t\le1$，$\rho<2$。设 $M$ 是径向局部有限正测度，不要求有密度。对两者以差核卷积配对。例如
$$
           M(f,h)=\int dM(z)\int f(x)h(x+z)\,dx.
$$
假设
$$
          M(B_r)\le C\int_{B_r}G(z)\,dz\qquad(0<r<\infty),          \tag{1}
$$
$B_r$ 为原点球。令
$$
  A(r)=\int_0^r tG(t)\,dt,\qquad
  D(r)=\frac1{4\pi}\int_{0<|z|\le r}|z|^{-1}\,dM(z),\qquad
  H(r)=D(2r)/A(2r).
$$
由分部和 (1)，$D\lesssim A$，在零处两者都趋零，$M$ 无原点原子。

取 $J=\operatorname{diag}(1,-1,-1)$，$\ell=(1,1,0)$ 为行，$\mathscr C$ 是闭未来锥。$B$ 是有限行的逐点连续实矩阵，紧支，置
$$
             Q=B^\top B,\quad
       \Gamma=I-BJG B^\top,\qquad P_Q=(I-QJG)^{-1}.
$$
$G$ 逐色作用，$\Gamma$ 在二阶空间估计。只在 $\Gamma$ 有严格正底时考虑该报告。假设对紧支连续的逐点闭未来列 $n,m$，
$$
         \boxed{\qquad
                M(\ell P_Q n,\ell P_Q m)\ge0 .
              \qquad}                                              \tag{2}
$$
实际只用下节的二、三张同心壳，$B$ 在每壳上只有一行，时间分量为零，壳间互离，$n,m$ 各在一张端壳。算子只需限制在包含所有支撑的固定盒上，盒可任意大。

则
$$
  \boxed{\begin{aligned}
          &H(r)\longrightarrow0 \qquad(r\downarrow0),\\
          &\limsup_{r\to\infty}\frac{r^2G(r)}{A(2r)}>0
                                 \quad\Longrightarrow\quad M=0 .
  \end{aligned}}                                                     \tag{3}
$$
例如 $A(r)$ 在无穷远有严格正的上增长指数就足够。若同一上极限在零处为零，按 $A(2r)\le2 A(r)$ 及 $A'(r)=r G(r)$，在小半径积分会得到 $A(r)$ 比任意正幂都大，违背 $A(r)\lesssim r^{2-\rho}$。因此在零处总有无限多个上述比值有正下界的半径。无穷远处的假设也蕴含 $A(\infty)=\infty$，因为 $tG(t)$ 不增。

## 从薄壳到分立矩阵

半径 $r_i$ 的均匀概率球面记作 $\sigma_i$。令 $K_{ij}=G(\sigma_i,\sigma_j)$，另用 $L_{ij}$ 记 $M$ 的相应读数。用两个均匀球面点之差的长度密度 $t/(2r_i r_j)$，得到
$$
   K_{ij}=\frac{A(r_i+r_j)-A(|r_i-r_j|)}{2r_i r_j},\qquad
   L_{ij}=\frac{D(r_i+r_j)-D(|r_i-r_j|)}{2r_i r_j}.                 \tag{4}
$$
在 $D$ 的端点为跳点时只取邻近的连续半径。以下对 $r_i$ 及所需的和与差均避开相应可数例外。置
$$
     P_i=K_{ii},\quad
     k_{ij}=\frac{K_{ij}}{\sqrt{P_iP_j}},\qquad
     m_{ij}=\frac{L_{ij}}{K_{ij}},\qquad m_{ii}=H(r_i).
$$
这里 $m_{ij}$ 与输入列 $m$ 无关。若 $r_i\ll r_j$，则
$$
      K_{ij}\lesssim P_j,\qquad
      P_j\le(r_i/r_j)P_i,\qquad
       k_{ij}\lesssim\sqrt{r_i/r_j}.
                                                                    \tag{5}
$$
第一式用 $G(r_j/2)\lesssim P_j$，第二式用 $A$ 的凹性。

在每张球面取固定类空列 $\rho_i$，$\rho_i^\top J\rho_i=-1$。固定 $0<\alpha<1$，令 $S_i=I+\alpha\rho_i\rho_i^\top J$。对球面列 $n_i$，解
$$
   f_i=S_i n_i+(S_i-I)\sum_{j\ne i}k_{ij} f_j .                    \tag{6}
$$
相同地以 $m_i$ 为输入得 $g_i$。当非对角 $k_{ij}$ 按 $\alpha$ 和所用的有限个方向足够小时，(2) 蕴含
$$
              \sum_{i,j}m_{ij}k_{ij}(\ell f_i)(\ell g_j)\ge0 .     \tag{7}
$$

为证明，用径向光滑概率密度 $v_i$ 逼近 $\sigma_i$，支在趋薄的邻域内。取 $t=\alpha/(1-\alpha)$，报告行及两列输入分别为
$$
        \sqrt{t v_i/P_i}\,\rho_i^\top,\qquad
              \sum_i v_i n_i/\sqrt{P_i},\quad
              \sum_i v_i m_i/\sqrt{P_i}.
$$
$\Gamma$ 的自块为单位加非负算子，异块范数至多 $C t(k_{ij}+o(1))$，后式由径向行列和或带权 Schur 估计得到。确实在 $L^2(v_i)$ 与 $L^2(v_j)$ 之间，积分 $G$ 的行与列分别为对应半径的球面势再按另一球半径平均，(4) 的 $A$ 式随两半径连续。故有严格正底。输入和报告都径向，第一输出写成 $\sum v_i f_i(\cdot)/\sqrt{P_i}$。在各薄层的半径变量上，$f_i$ 满足
$$
      f_i=n_i+t\rho_i\rho_i^\top J\sum_j \mathcal K_{ij} f_j .
$$
$\mathcal K_{ij}$ 在半径概率下的核是一对球面势除以 $\sqrt{P_iP_j}$，一致趋于常数 $k_{ij}$。常数核的方程在各层平均零空间是恒等，在层平均上恰是 (6)，因为 $(I-t\rho_i\rho_i^\top J)^{-1}=S_i$。所以各层的解一致趋于 (6) 的向量。第二输出同理。$M$ 为正测度，层间积分由 (4) 的 $D$ 式按半径平均，所用端点连续即得收敛。一致小误差也就可以去掉。这证明 (7)。以下让 $\alpha$ 趋向一时总是先选好 $\alpha$，再按需要拉开半径。

## 两端取等的条件

用编号 $1,3$ 的两张壳。第一列输入只在最小壳上取 $u$，第二列只在最大壳上取 $v$，其中
$$
 \begin{gathered}
       u=\tfrac13(2,1,\sqrt3)^\top,\qquad v=\tfrac13(2,1,-\sqrt3)^\top,\\
       \rho_1=\tfrac12(0,\sqrt3,-1)^\top,\qquad
       \rho_3=\tfrac12(0,\sqrt3,1)^\top .
 \end{gathered}
$$
因此 $S_1u=u,\ S_3v=v$，$\ell u=\ell v=1$，且
$$
         \ell(S_1-I)v=\ell(S_3-I)u=-\alpha/2 .
$$
用 (6) 展开到一阶，在 (7) 中除以 $k_{13}$，得到
$$
        0\le (1+O(k_{13}^2)) m_{13}
                  +(-\alpha/2+O(k_{13}^2))(H(r_1)+H(r_3)).
$$
所以对任意 $\epsilon>0$，只要 $r_1/r_3$ 充分小，就有
$$
        m_{13}\ge (1/2-\epsilon)(H(r_1)+H(r_3)).                  \tag{8}
$$
不要求 $m_{13}$ 的一致上界。

若 $A(\infty)=\infty$，则
$$
       H(r)\longrightarrow L=\sup_{s>0} H(s)
                           \qquad(r\to\infty),                      \tag{9}
$$
上确界取连续半径即可。事实上固定 $r_1=r$，在 (8) 令 $r_3=s$。乘以
$$
           \frac{A(s+r)-A(s-r)}{2r}\,ds
$$
从充分大的固定半径积到 $R-r$。左端至多 $D(R)$，因为区间平均的核质量至多一。右端来自 $A$ 的权总和为 $A(R)-o(A(R))$，用凹性去掉两端的固定宽。取 $D(R)/A(R)$ 趋向 $\liminf_{s\to\infty} H(s)$ 的列，在充分远处用这个下极限减 $\epsilon$ 下控 $H(s)$。送 $\epsilon\downarrow0$ 得下极限至少为 $(H(r)+\liminf H)/2$。这对每个固定的连续半径成立，给出 (9)。跳点处的值可由右连续恢复。

另在零处无须关于无穷远的条件，也有 $H(r)$ 收敛。取连续半径 $r_1\to0$ 使 $H(r_1)$ 趋向零处上极限 $L_+$。在 (8) 乘和刚才相同的权（$r=r_1$），对任一固定区间 $0<u<s<v$ 积分，端点避开 $D$ 的跳点。左端趋于 $D(v)-D(u)$，右端让 $\epsilon\downarrow0$ 后趋于
$$
                 \tfrac12\int_u^v [L_++H(s)]\,dA(s).
$$
因此作为正测度有 $dD\ge(L_++H)\,dA/2$。积分到零并取 $v\downarrow0$，零处下极限至少为两极限的平均，得收敛。

## 中壳的严格负项

在 $r_1\ll r_2\ll r_3$ 再插入一壳，输入列在此为零。取
$$
       \rho_2=(0,1,0)^\top .
$$
记 $D_i=S_i-I$（此处带下标的 $D_i$ 是色矩阵），令
$$
 \begin{gathered}
       d=\ell D_2u=\ell D_2 v=-\alpha/3,\\
       e=\ell D_3D_2u=\ell D_1D_2v=\alpha^2/4,\\
       w=\frac{k_{12}k_{23}}{k_{13}}
                   =\frac{K_{12}K_{23}}{P_2 K_{13}} .
 \end{gathered}
$$
以下要求 $w$ 有固定的正上下界。按 (6) 求和，记 $\delta=\max_{i\ne j}k_{ij}$，有
$$
  \begin{aligned}
          \ell f_1&=1+O(\delta^2),\\
          \ell f_2&=k_{12}\big(d+O(\delta^2)\big),\\
          \ell f_3&=k_{13}\big(-\alpha/2+w e+O(\delta^2)\big).
  \end{aligned}
$$
第二列交换 $1,3$。确实在 Neumann 展开里，走一步付相应 $k_{ij}$。到第三点保留直达和经第二点一次的两条路，到第二点只保留直达；其余项用 $k_{13}\asymp k_{12}k_{23}$，都多付至少两份 $\delta$。代入 (7) 并除以 $k_{13}$，
$$
 \begin{aligned}
 0\le{}&(1+O(\delta^2))m_{13}
     +\big(-\alpha/2+w e+O(\delta^2)\big)(H(r_1)+H(r_3))\\
    &+w\big(d+O(\delta^2)\big)(m_{12}+m_{23})
                     + w\big(d^2+O(\delta^2)\big)H(r_2).           \tag{10}
 \end{aligned}
$$
因 $d<0$，且在 $\alpha=1$ 有
$$
              2e+2d+d^2=\tfrac12-\tfrac23+\tfrac19=-\tfrac1{18}<0 .
$$
因此在指定的 $w$ 区间上先取 $\alpha<1$ 足够接近一，使
$$
                  1-\alpha+w(2e+2d+d^2)<-c_0<0 .
$$
若三份 $H(r_i)$ 都趋于同一个 $L>0$，由 (8) 在 (10) 中下控 $m_{12},m_{23}$，其系数为负。于是对充分拉开的三壳，只要 $H(r_i)$ 与 $L$ 足够近，便有
$$
                         m_{13}\ge(1+c_1)L .                       \tag{11}
$$
$c_1>0$ 仅取决于指定的 $w$ 区间与上述色参数，所需的靠近程度可以相对于 $L$ 取定。

## 选择半径

先证无穷远结论。设 (9) 的 $L>0$。$A(\infty)=\infty$ 蕴含 Yukawa 质量支撑的下端为零，故对固定 $u$ 有 $G(t+u)/G(t)\to1$。具体地，$tG(t)$ 的负对数导数是以 $e^{-mt}$ 换权后的平均质量，趋于零，固定质量门槛上方按指数压低即可。于是将 $r_1$ 固定为充分大的连续半径，在 (3) 第二行规定的比值有正下界的列中取 $r_2$ 充分大。$K_{12}/P_2$ 就有正下界；用 (5) 也有统一上界。再让 $r_3$ 足够大，$K_{23}/K_{13}\to1$。可从一开始就给 $w$ 取同一个紧的正区间，故 (11) 对此后几乎每个 $r_3$ 成立。按 (9) 证明中的权积分即得 $L\ge(1+c_1)L$，矛盾。因此 $L=0$，由 (9) 知 $D=0$。

零处设 $L_+>0$。先取一段 $r_3\in[v/2,v]$，$v$ 足够小。令 $r_2$ 沿零处比值有正下界的列取得充分小，则在这段中 $K_{23}/G(r_3)$ 一致接近一。再令 $r_1\downarrow0$，$K_{13}/G(r_3)$ 也一致趋于一，$K_{12}\to G(r_2)$。仍有同一类正紧区间控制 $w$，半径微调可避开所有跳点，因 $G,A$ 连续。只须 $v$ 足够小，三份 $H$ 就一致接近 $L_+$。由 (11) 及区间平均，送 $r_1\downarrow0$ 得到
$$
           dD\ge(1+c_1)L_+\,dA\qquad\text{于 }(v/2,v).
$$
具体可对该区间的任意连续紧支非负函数乘权积分取极限。对一切充分小的 $v$ 都成立，故零的一个穿孔邻域满足此式，违背 $D(v)/A(v)\to L_+$。这证明 (3)。

全部报告行都只用两根实横色，故实际只须考虑 $\Gamma\succeq I$ 的情形。在三张壳中，第一与第三行的空间色方向不同。若先把三根类空列投到同一个二维时空平面，(10) 中用于严格改进的系数计算不再适用。
