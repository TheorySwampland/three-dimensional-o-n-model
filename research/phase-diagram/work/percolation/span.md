# 冻结弱侧磁化率的温差积分与同簇两种尺度

研究推导，待复核。三维最近邻零场，固定有限 $N\ge2$，$\beta\in\mathcal D_N$ 且 $m_*(\beta)=0$。沿用[可见簇截断](stop.md)的全格记号。$\Xi_\delta$ 是在真实记录上把隐块逆温改到 $\beta-\delta$ 后的单轴磁化率，$X_L$ 用原温度的全点积，记
$$
             D_L=X_L^2/L^3,\qquad H_\delta=\delta\Xi_\delta .
$$
常数可依赖 $N,\beta$。这里允许 $\Xi_\delta$ 无穷。没有将 $\beta$ 的记录换成 $\beta-\delta$ 的记录。

## 温差积分必发散

对任意 $0<\delta_0<\beta$，
$$
 \boxed{\qquad
    \int_0^{\delta_0}\Xi_\delta\,d\delta=\infty,\qquad
    \limsup_{\delta\downarrow0} H_\delta\log(1/\delta)>0 .
          \qquad}                                                     \tag{1}
$$
若 $\limsup_{L\to\infty}\log X_L/\log L\ne3/2$，第二式可去掉对数。

设 $L_n=2^n,\ D_n'=D_{L_n}$。下文只需两项输入。由[冻结增压 (4)](window.md#三维真实温度抽到的记录)，
$$
   \Xi_{c_0 L_n^{-3/2}}\gtrsim X_{L_n}.
                                                                    \tag{2}
$$
若 $S_n=\sum_{k\ge n}D_k'<\infty$，由[隐图截断 (6)](../doubling/shell.md#截断隐图)送外半径沿二进尺度到无穷，
$$
                 X_{L_n}\le C(\Xi_\delta+\delta L_n^3 S_n).          \tag{3}
$$
这里外层项为 $L_n^3 D_k'/L_k$，趋于零。$N=2$ 本来即有 $H_\delta\ge1/6$，也可按[两块的格条件](../doubling/column.md#没有外场时的核)得到 (3)。

若 $\sum D_n'=\infty$，(2) 给 $H_{c_0 L_n^{-3/2}}\gtrsim\sqrt{D_n'}$，故这些读数之和发散，且乘 $n$ 后上极限无穷。由于 $\Xi_\delta$ 随 $\delta$ 不增，在相邻两温差之间积分便得 (1)。同理，若 $D_n'$ 不趋零就可去掉对数。

现设 $\sum D_n'<\infty$。取
$$
          a_n=\frac{D_n'}{S_n},\qquad
          t_n=\frac{c X_{L_n}}{L_n^3 S_n}
                       =\frac{c a_n}{X_{L_n}}.
$$
有 $t_n\to0$，取固定 $c>0$ 足够小，(3) 给
$$
                       H_{t_n}\gtrsim a_n.                           \tag{4}
$$
$S_n\to0$ 且 $S_{n+1}/S_n=1-a_n$，故 $\sum_n a_n=\infty$。若 $a_n$ 不趋零，沿几何分离子列积分即得第一式，且第二式可去掉对数。若 $a_n\to0$，对充分大的 $n$ 和全部 $k\ge1$，用[滑动红外界 (2)](../doubling/critical.md#每个尺度区间保留一定比例的尺度)得
$$
 \frac{t_{n+k}}{t_n}
  =\frac{X_{L_{n+k}}}{X_{L_n}}\,2^{-3k}\frac{S_n}{S_{n+k}}
                      \le C\,2^{-k/2}.
$$
按一个足够大的固定整数对 $n$ 分余类，至少一类的 $a_n$ 之和发散，在这一类上 $[t_n/2,t_n]$ 两两不交。各区间的积分至少为 $H_{t_n}/2$，得第一式。

第二式可设 $H_\delta\log(1/\delta)\to0$，否则已经成立。由 (2)，$D_n'=o(n^{-2})$，故 $S_n=o(1/n)$。另一方面 $\log(1/t_n)\gtrsim n$，由 (4) 有 $a_n=o(1/n)$，从 $S_{n+1}/S_n=1-a_n$ 得 $S_n=n^{-o(1)}$，矛盾。若盒和上指数小于 $3/2$，则 $S_n$ 至少按几何速率趋零，故 $a_n$ 不趋零。上指数大于 $3/2$ 时 $D_n'$ 不趋零，用 (2) 即可。上指数可在二进尺度计算，因 $X_L$ 非降。

## 若有单个温差的缺损

在原温取可见轴 $X$ 的符号 FK 图，记 $u_i=|x_i|$，$C_i$ 为其全格开簇，
$$
   \theta(r)=\mathbb E[u_0\mathbf1_{\{C_0\not\subset Q_r\}}],
       \qquad V_L=\mathbb E\sum_{i,j\in Q_L}
                           u_i u_j\mathbf1_{\{i\leftrightarrow j\}}
                  \asymp L^3 X_L .
$$
固定充分小的 $\epsilon>0$。若 $\delta$ 充分小且 $H_\delta\le c\epsilon^3$，则可取整数 $L,B,R$，使
$$
 \begin{gathered}
   X_L\asymp\Xi_\delta/\epsilon,\qquad
      B\asymp L/\epsilon,\qquad R\asymp\epsilon^2 L/H_\delta,\qquad
                   2B\le R,\\
 \boxed{\quad \mathbb E\sum_{i,j\in Q_L}u_i u_j
       \mathbf1_{\{i\leftrightarrow j\ {\rm in}\ Q_B,\
                             C_i\not\subset Q_R\}}
                    \ge (1-C\epsilon)V_L .\quad}                    \tag{5}
 \end{gathered}
$$
这里两项事件读取**同一张开边图**。还必有
$$
 \boxed{\quad
   \sup_{L\le s\le R}D_s\le C H_\delta\epsilon^{3/2},
       \qquad
   \frac{\theta(R-L)}{\sqrt{X_{R-L}/(R-L)^3}}
                      \ge c\epsilon H_\delta^{-1/2} .
         \quad}                                                       \tag{6}
$$

证明取 $L$ 为首个达到 $X_L\ge\Xi_\delta/\epsilon$ 的二进尺度，$B=\lceil L/\epsilon\rceil,\ R=\lceil \epsilon^2 L/H_\delta\rceil$。由 $X_{2L}\lesssim X_L$ 有所称比较，$H_\delta$ 的条件保证 $2B\le R$。由[可见簇截断 (2)](stop.md#盒截断)及 $D_s\lesssim(s/L)D_L$，
$$
  \frac{|Q_L| Z_L(R)}{V_L}
        \lesssim\frac{\Xi_\delta}{X_L}+\delta X_L R/L
        \lesssim\epsilon .
$$
另一方面，在同一开图上将 $i\leftrightarrow j$ 限制为 $Q_B$ 内连通，损失至多为全格连接与 $Q_B$ **自由**连接之差。确实给定各点振幅后，限制到 $Q_B$ 的开边律支配内部自由 FK。再由[留盒开迹 (6)](bridge.md#求盒和)在可见符号轴上取温差零，所失至多为 $C(L/B)V_L$。两种损失相加即得 (5)。若将 (5) 中被平均的和记作 $U$，由独立簇号及[同轴四阶矩](../../../ising-to-o-n/work/periodic-threshold/field.md#盒子比较)，
$$
     \mathbb E U^2\le\mathbb E\Big(\sum_C m_{C,Q_L}^2\Big)^2
                   \le\pi\Big(\sum_{i\in Q_L}x_i\Big)^4\le3 V_L^2 .
$$
故 $U\ge V_L/2$ 的联合概率也有一致正下界。

令 $l$ 为不超过 $(c_0/\delta)^{2/3}$ 的最大二次幂。由 (2) 和冻结单调性，$X_l\lesssim\Xi_\delta$，所以 $L\ge l$。滑动红外界给 $L/l\gtrsim\epsilon^{-1/2}$。于是
$$
     D_L\lesssim H_\delta^2\epsilon^{-1/2},\qquad
     D_s\lesssim (R/L)D_L\quad(L\le s\le R).
$$
这是 (6) 第一式。由 (5)，触壁簇的二阶矩至少为 $V_L/2$。如[单臂条件](stop.md#一个足够的单臂条件)，对触壁簇在 $Q_L$ 的质量用一、四阶矩插值，得到 $\theta(R-L)\gtrsim\sqrt{X_L/L^3}$。最后再用一次滑动红外界给 (6) 第二式。

若有 $H_\delta\to0$ 的子列，(5) 因而迫使近盒内已连接的点对几乎全在伸到更远处的簇里。同时 (6) 迫使这段尺度上的盒量 $D_s$ 一致趋零，单臂与盒涨落的比却无界。未能排除这种情形。式 (1) 不要求单臂条件。
