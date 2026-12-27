# 全纯相位速度的双向停止

**研究推导，待复核。** 在[全纯相位轴](../../../ising-to-o-n/work/longitudinal-zero/phase.md)选出的四分量图上，用一个只依赖当前次数和当前位置的标量递推来停止。递推的预算已由单次磁化控制。若普通自由盒固定中心异常，则必须有一批额外的二次代价。下面把它限制到两类游走。一类是在前缀中给表增加至多三次便可改变停止决定。另一类是只在反向出发时停止的游走。最后给第二种试验，将两类都变成先前的停止被后缀取消。两种试验都有精确散度，第二种试验的场项也可能有余量。

## 允许的对称核

沿用[正倾斜试验](../../../ising-to-o-n/work/longitudinal-zero/probe-tilt.md)的二分图、第一轴场 $2h_i$、第二轴场 $2k_i$、边强 $2B_{ij}$、两组次数 $n=(q,p)$、总次数 $\nu=q+p$、波函数 $E$ 与次数律 $\mathbb P$。两轴场和边强均非负。以下系数函数只读 $\nu$，$e_i$ 在总次数表的第 $i$ 项加一。写
$$
  a_i(\nu)=\nu_i+2,\qquad
  b_i=1+h_i+k_i+\sum_j B_{ij}.
$$
任取逐表对称的非负核 $C_{ij}(\nu)$，定义
$$
 \begin{aligned}
    T_{ij}(\nu)
      &=\frac{\mathbf 1_{i=j}+\sum_l B_{jl} C_{il}(\nu+e_j)}
                     {a_j(\nu)}-C_{ij}(\nu),\\
    g_i(\nu)&=\sum_j C_{ij}(\nu) h_j,\qquad
    T_{ij}^+(\nu)=\max_{\alpha\ge0,\,|\alpha|_1\le2}
                                T_{ij}(\nu+\alpha).
 \end{aligned}                                                       \tag{1}
$$
这里 $\alpha$ 为整数表。假设 $T\ge0$ 逐项成立，$C$ 在固定图上一致有界。把 $C,T,g$ 都当成单项式基下的对角乘子，令
$$
     \eta_i V_i=g_i E+
         \sum_{j:\eta_j=\eta_i}T_{ij}\partial_j E+
         \sum_{j:\eta_j=-\eta_i}\partial_j^*(T_{ij}E),
$$
其中 $\eta$ 为二分号，$\partial$ 为第一轴的全纯偏导。则
$$
   \boxed{\quad
       \sum_i D_i^*V_i=P,\qquad
       \|V_i\|^2/\mathcal Z\le
         C_0\mathbb E_{\mathbb P}
               \left(g_i+\sum_j b_j T_{ij}^+\right)^2 .
         \quad}                                                       \tag{2}
$$
$P=\sum_i\eta_i h_i(M_i-M_i^*)E$，$C_0$ 为绝对常数。确实在[对称改动 (4)](../../../ising-to-o-n/work/longitudinal-zero/probe-stop.md#对称的两端矩阵)取 $U_{ij}=C_{ij}E$ 于异侧。同侧的 $C$ 只供递推使用。对降次和升次分别代入 $a_j(C_{ij}+T_{ij})=\mathbf1_{i=j}+\sum_l B_{jl} C_{il}(\nu+e_j)$ 及 $(q_j+1)E(n+\delta_j)=h_j E(n)+\sum_l B_{jl} E(n-\delta_l)$，其中 $\delta_j$ 增第一轴次数。正是[正倾斜的两项误差](../../../ising-to-o-n/work/longitudinal-zero/probe-tilt.md#两项误差)的算式，未用 $T_{ij}/C_{ij}$ 与 $i$ 无关。该页[二次上界 (4)](../../../ising-to-o-n/work/longitudinal-zero/probe-tilt.md#不用系数比的上界)同样只需逐项非负和至多两次的上移。故 (2) 对本节一般核成立。

对含首末点的游走 $\pi=(v_0,\ldots,v_s)$，写 $d_{<r}=\sum_{k<r} e_{v_k}$，$d_{>r}$ 对称定义，$d=d(\pi)=\sum_{k=0}^s e_{v_k}$。游走权为
$$
         L_\pi(\nu)=
            \frac{\prod_{k=1}^s B_{v_{k-1}v_k}}
                 {\prod_j(a_j(\nu))_{d_j}},
$$
下标表示上升阶乘。零步游走也在内。给游走取 $0\le W(\pi,\nu)\le1$，倒读不变，且满足
$$
                W(\pi,\nu)\le W(\pi^-,\nu+e_{v_s}),
$$
$\pi^-$ 为去掉最后一个顶点的表，空表的 $W$ 取一。取
$$
 \begin{aligned}
      C_{ij}(\nu)&=\sum_{\pi:i\to j} L_\pi(\nu) W(\pi,\nu),\\
      T_{ij}(\nu)&=\sum_{\pi:i\to j}L_\pi(\nu)
                       [W(\pi^-,\nu+e_j)-W(\pi,\nu)] .
 \end{aligned}                                                       \tag{3}
$$
第一式按末步分解即给第二式，所以满足 (1)。固定图上一致有界由至少一处被访问 $\lceil(s+1)/|V|\rceil$ 次给出的阶乘得到。下文也用 $W=1$ 的场项
$$
       \phi_i(\nu)=\sum_{j,\pi:i\to j} L_\pi(\nu) h_j,\qquad
       \mathbb E_{\mathbb P}\phi_i=m_i=\mathbb E_\mu \Re x_i,
$$
最后一步用[未停止速度及一阶公式](../../../ising-to-o-n/work/longitudinal-zero/probe-stop.md#交错和只读一条迹)。

## 标量预算

取任意 $c_i\ge b_i$，定义
$$
    u_i(\nu)=\min\left(c_i,
          \frac{h_i+\sum_j B_{ij}u_j(\nu+e_i)}{a_i(\nu)}\right),
       \qquad A_i(\nu)=\mathbf1_{\{u_i(\nu)=c_i\}}.                  \tag{4}
$$
从零作非负迭代，函数随迭代步数上升，随每处次数下降。极限存在。两个有界解之差按游走展开，以同一阶乘界送长度至无穷便得零。令
$$
       I_r(\pi,\nu)=A_{v_r}(\nu+d_{<r}),\qquad
       J_r(\pi,\nu)=A_{v_r}(\nu+d_{>r}).
$$
两者分别在正向和反向抵达该次访问时，判断是否已经碰到预算上限。$I_r$ 在正向抵达以前只读已走部分及出发时的表。对 $s$ 步游走 $\pi:i\to j$，置
$$
  P_\pi(\nu)=\prod_{r<s}(1-I_r),\qquad
  D_\pi(\nu)=P_\pi(\nu) I_s .
$$
逐步使用 (4)，在第一次碰上限时停止，得
$$
 \begin{aligned}
  u_i(\nu)&=\sum_{j,\pi:i\to j} L_\pi(\nu)
   \big[ P_\pi(1-I_s)h_j + D_\pi c_j\, a_j(\nu+d_{<s})\big],\\
  0&\le u_i\le\min(c_i,\phi_i),\qquad
       \mathbb E_{\mathbb P} u_i^2\le c_i m_i .                      \tag{5}
 \end{aligned}
$$
碰上限时付 $c_j$，末点分母还没有用，故方括号中须补回 $a_j(\nu+d_{<s})$。不碰上限的游走余项仍由阶乘消掉。第二行也可直接由 (4) 从零迭代比较。这个预算不要求**两端停止的决定一致**，单用它未得到 (2) 的精确散度。

## 同时检查两个方向

第一种试验取
$$
         W(\pi,\nu)=\prod_{r=0}^s(1-I_r)(1-J_r).
$$
对 $r<s$，删末点并在底表上加 $e_j$ 后，$J_r$ 不动，$I_r$ 只能下降。故可用 (3)，且 $g_i\le u_i$。下面按两种条件分别作非负求和。
$$
\begin{aligned}
   U_{ij}(\nu)
     &=\sum_{\pi:i\to j} L_\pi(\nu)\,
           \mathbf1\big\{\exists\, r<s,\ \exists\, \xi\ge0,\ |\xi|_1\le3,\quad
                I_r(\pi,\nu)=1> I_r(\pi,\nu+\xi)\big\},\\
   R_{ij}(\nu)
     &=\sum_{\pi:i\to j}L_\pi(\nu)\,
                  P_\pi(\nu)(1-I_s(\pi,\nu)) A_j(\nu).
\end{aligned}                                                        \tag{6}
$$
第一行可只取**最先**满足 $I_r(\pi,\nu)=1$ 的位置。还可加上 $\xi=e_j+\alpha,\ 0\le|\alpha|_1\le2$ 的限制。两行均可要求存在 $\alpha\ge0,\ |\alpha|_1\le2$，使 $W(\pi^-,\nu+\alpha+e_j)=1$。用此更小的和时，第一行取同一个 $\alpha$。这里所有增量都在非负整数表内。

确实在 (3) 用 $\nu+\alpha$，若方括号为一，取最先正向在**原表**停止的位置。如它在 $s$ 以前，因前缀通过检查，此次停止必被 $e_j+\alpha$ 取消。如它就是末点，则用 $D_\pi$。若正向从未停止，增表后也不会停止。反向的先前检查均已由前缀保证，故只可能在末点有 $A_j(\nu+\alpha)=1$，因而 $A_j(\nu)=1$。又 $L_\pi(\nu+\alpha)\le L_\pi(\nu)$。逐路比较后才取最大值，得到
$$
   T_{ij}^+\le \sum_{\pi:i\to j} L_\pi D_\pi + U_{ij}+R_{ij},
   \qquad
   g_i+\sum_j b_j T_{ij}^+
        \le u_i+\sum_j b_j(U_{ij}+R_{ij}).                           \tag{7}
$$
最后一步用 (5) 中两项分别支配场项和正向停止项。$R_{ij}$ 中端点的上限在原表达到，在正向所走前缀加入后却没有达到。零步不会出现 $U,R$。

## 对同一张总表检查

第二种试验取
$$
       W(\pi,\nu)=\prod_{r=0}^s
                        (1-A_{v_r}(\nu+d-e_{v_r})).
$$
这次 (3) 中前缀与整路在每个旧位置读到的表完全相同。方括号恰是通过全部旧位置，而在末点触及上限的指示。令
$$
 \begin{aligned}
  H_{ij}(\nu)=\sum_{\pi:i\to j} L_\pi(\nu)\,
    \mathbf1\big\{ {}&\text{原表正向最先停止在某个 }r\le s,\\
              & \exists\,\alpha\ge0,\ |\alpha|_1\le2,\quad
                 A_{v_r}(\nu+d-e_{v_r}+\alpha)=0\big\}.
 \end{aligned}
$$
有
$$
       g_i+\sum_j b_j T_{ij}^+
              \le u_i+2\sum_j b_j H_{ij}(\nu).                      \tag{8}
$$
事实上不在 $H$ 中的场项游走正向必无停止。对移位残差项，若末点在移位后的总表上触及上限，则它在原表的正向检查中也触及上限。若原表首次停止在末点，计入 $D_\pi$，否则最先的停止必须被后续访问和 $\alpha$ 消去。再用 (5) 即得。场项和移位项可能都用到同一条路，故取系数二。也可给 $H$ 的条件附加在相应移位表的全部非末点通过总表检查。

## 在实际柱上

取[全纯两相位轴的柱](../../../ising-to-o-n/work/longitudinal-zero/phase.md#在自由柱上)，使用[内场与整柱磁化](../oneaxis/shell.md#整柱求和)的 $w=n^{-2+2\theta}\log^{-2\theta}(2n)$。只在端场尚未加入时用整柱磁化界，此时场只有 $X$ 一个方向。本节 $n$ 为原端距，$I$ 为中间三分之一，截面积为 $S\asymp n^2$。记实际横向二点为 $K^0$。若 $m_*(\beta)=0$ 且普通自由立方盒的居中极限沿柱方向有平移异常，沿相应子列从四图中选出的一张满足
$$
       \gamma=L^{\mathsf T}K^0R\ge c S/(n\log(2n)).
$$
如[双端角速度](../oneaxis/radial.md#有限延伸和齐次场)，将端场改成 $a_0 X+b_0 a$ 和 $a_0 X+b_0 b$，$a,b$ 是另两根轴所张平面内夹角固定在 $(0,\pi/2)$ 的两个单位向量，$a_0,b_0>0$ 固定且平方和为一。三根受场轴和两个空轴已足够，故这里适用 $N\ge5$。不动 $X$ 轴和其余坐标，四分量归一半径记为 $\rho_i$。在两套相位坐标中分别计算 $u,U,R,H$ 等量，以下以 $\overline{\phantom X}$ 表示对半径环境平均。

在 $I$ 中 $b_i$ 有统一上界。可取 $c_i=b_i n^\delta$，$0\le\delta<2\theta$。在 $I$ 外上限可任取 $c_i\ge b_i$。按相位坐标中第一轴的整体转动，$\overline{\rho_i m_i}$ 分别是 $[K^0 L]_i$ 或 $[K^0 R]_i$ 乘以固定常数。对 $X$ 和一根空轴使用[分离面角速度](../../../ising-to-o-n/work/infrared/hodge.md#两个不同平面的整体旋转)，令左端与中带的角速度差为一，再对右端照做，得 $a_0w\sum_{i\in I}[K^0(L+R)]_i\le C S/n$。这一步允许三根受场轴。故 (5) 给
$$
      \overline{\sum_{\rm 两轴}\sum_{i\in I}
             \rho_i\mathbb E_{\mathbb P}u_i^2}
        \le C n^{3+\delta-2\theta}\log^{2\theta}(2n)
                           =o(n^2\gamma).
$$
将 (2) 的精确速度用于[全纯距离平方比较](../../../ising-to-o-n/work/longitudinal-zero/phase.md#距离平方)。两套轴可分别取上述任一种试验。因几何平均不超过算术平均，(7) 和 (8) 迫使
$$
    \boxed{\qquad
       \overline{\sum_{\rm 两轴}\sum_{i\in I}\rho_i
           \mathbb E_{\mathbb P}\left(\sum_j b_j Z_{ij}\right)^2}
          \ge c' n^2\gamma,\qquad
       Z_{ij}=U_{ij}+R_{ij}\quad\text{或}\quad H_{ij}.
         \qquad}                                                     \tag{9}
$$
允许把上限选成给定半径环境后的可测函数，只须内带有上述统一增长界。未得 (9) 左侧的反向小量估计。尤其正向预算 (5) 只管第一次停止，不能再把沿路任意多次被取消的停止都向同一个场端收费。
