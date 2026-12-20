# 两种条件端点概率的能量与角流量

有限连通铁磁 XY 图，内部点集 $V$。取两组非负场 $L,H$，均不恒零，可以重叠。增添两个角度固定为零的端点 $l,h$，对 $i\in V$ 写 $J_{il}=L_i,J_{ih}=H_i$，端点间无边。记 $K(i,j)=\langle Y_iY_j\rangle$ 为两组场同向时的横向核，
$$
                      T=L^{\mathsf T}K H .
$$
它是[相对角配分曲率](../../lee/phase/angle.md)。只保留边强严格正的边，所有涉及端点的边也计入。

写
$$
       X_i=r_i\sigma_i,\qquad Y_i=u_i\tau_i,\qquad
       r_i=\cos\alpha_i,\quad u_i=\sin\alpha_i,\quad
                        0<\alpha_i<\pi/2 .
$$
给定全部 $\alpha$，第一色 Ising 核 $P$ 有正端点，第二色核 $Q$ 无场。记振幅角的边缘密度为 $p$，与两个配分之积成正比。以下的 $\mathbb E$ 只对 $p$ 取平均。

## 两份分解

对内点 $i$，置
$$
 \begin{aligned}
  m_i&=P\sigma_i, &f_i&=r_i m_i,\\
  n_i^A&=\sum_{s\in V}J_{sA}u_s Q(\tau_i\tau_s),
      &g_i^A&=u_i n_i^A,\qquad A\in\{l,h\}.
 \end{aligned}
$$
无上标的 $n,g$ 表示两项之和。将 $f_i$ 也分成两项。取第一色 Ising Taylor 展开，内部边每枚副本的强度是 $J_{ij}r_i r_j$，端点边是 $J_{iA}r_i$。在 $i$ 插入一枚外腿，内部各点含外腿的总度数必须为偶数。按这个带标号展开的概率抽样，各内部点独立均匀配对，两个端点不配对。由外腿出发的轨道必在其中一端停止。令
$$
     m_i^A=m_i\Pr(\text{在端点 }A\text{ 停止}\mid\alpha),
                         \qquad f_i^A=r_i m_i^A.
$$
从而 $f_i^l+f_i^h=f_i$。在端点 $a$ 本身取 $f_a^A=g_a^A=\mathbf1_{\{a=A\}}$。定义
$$
  k_i=\frac{f_i^h}{f_i},\qquad b_i=\frac{g_i^h}{g_i},\qquad
   a_{ij}=J_{ij}g_i f_j,\qquad c_{ij}=a_{ij}+a_{ji},
                   \qquad d_{ij}=a_{ij}-a_{ji}.
$$
分母在开角区域严格正，$k,b\in[0,1]$，在端点同为零或一。第二色的 $b_i$ 也是端点概率。在 $i$ 插入第二色外腿，再插入一枚接到某一端点 $A$ 的第二色场腿，按无场重数展开，求和场腿位置、端点及全部重数。对这两份外腿所加的配对，必有一条有限迹连接它们。对两种端点的总权归一化，即得 $b_i$。

## 互伴随方程

在内部点令 $v_i=m_i n_i$，$\partial_i=\partial_{\alpha_i}$，则
$$
 \boxed{\begin{aligned}
     p^{-1}\partial_i(p v_i)&=\sum_j(a_{ji}-a_{ij}),\\
          v_i\partial_i k_i+\sum_j a_{ij}(k_j-k_i)&=0,\\
         -v_i\partial_i b_i+\sum_j a_{ji}(b_j-b_i)&=0 .
 \end{aligned}}                                                     \tag{1}
$$
求和包括两个端点。设 $Z_X,Z_Y$ 是对应符号配分。对每一端有
$$
   \partial_i(Z_X m_i^A)=-u_i Z_X \sum_j J_{ij} f_j^A,\qquad
   \partial_i(Z_Y n_i^A)= r_i Z_Y \sum_j J_{ij} g_j^A.
$$
第一式可先对 $r_i$ 微分。固定重数后给出 $i$ 所接副本数除以 $r_i$，乘上均匀外腿伙伴选择，恰好相当于标记第一步的副本。删除该副本，留下的新外腿在另一内部端 $j$，仍须走到 $A$。若首步就到固定端点，则必须是 $A$，删除后只剩真空。下降阶乘和剩余均匀配对给出所列项。第二式直接对 $u_i$ 微分，导数也可落在第二色场腿上。诸展开均绝对收敛，在闭盒上任意固定次导数也可逐项取。对两端求和及相除即得 (1)。

两式给出两种相反方向的调和函数。它们各有一个精确凸函数恒等式。对任意 $C^1$ 凸函数 $\Phi:[0,1]\to\mathbb R$，记
$$
             D_\Phi(s,t)=\Phi(s)-\Phi(t)-\Phi'(t)(s-t).
$$
对每条边的两个方向求和，则
$$
 \boxed{\quad
    \mathbb E\sum_{ij} a_{ij} D_\Phi(k_j,k_i)
    =\mathbb E\sum_{ij} a_{ji} D_\Phi(b_j,b_i)
    =T[\Phi'(1)-\Phi'(0)].
 \quad}                                                            \tag{2}
$$
特别地两者的普通平方差能量均为 $2T$。

## 交换两条带标号的迹

在对 $\alpha$ 也积分以后有
$$
      \mathbb E f_i^A=\mathbb E g_i^A=(K J_{\cdot A})_i,\qquad
      \mathbb E[g_i^A f_j^B]=\mathbb E[f_i^A g_j^B]
                \quad(i,j\in V,\ A,B\in\{l,h\}).                    \tag{3}
$$
第一式右端直接由条件符号求得。证明两种着色相等时，乘回 $p$ 后分别展开两色的全部边。各色按内部半边独立均匀配对，插入的外腿算入配对。指定其中一条到固定端点的轨道时，将它的最后一枚场腿标号。若该腿是从第一色通常指数展开选出的，它在那组腿中的选择数恰消去阶乘中的一个因子。若来自第二色额外的那枚场腿，其权本来就是一次场强，不改变其余通常场腿的阶乘。因此可先把这些有标号的场腿分出去。

在每条内部边上把两色副本混合编号。编号选择和阶乘只给总重数的阶乘分母。一个内点的两色度数为 $2a,2b$ 时，计入标号和均匀配对后，振幅积分为
$$
          \int_0^{\pi/2}
             \frac{(\cos\alpha)^{2a}(\sin\alpha)^{2b}}
                       {(2a-1)!!(2b-1)!!}\frac{2\,d\alpha}{\pi}
                           =\frac1{2^{a+b}(a+b)!}.
$$
故将一条带标号的第一色迹和两端标记全改为第二色保权，得到第一式。在第二式中两条标记轨道颜色不同，分别到 $A,B$，同时互换两条迹的颜色，含各自两端的标记。其它未标记场腿始终为第一色。这个操作不改任何配对，允许重复访问及两迹共点，也允许 $A=B$。于是得到第二式。当 $i$ 或 $j$ 为端点时，同样的等式按第一式成立。在边上对两端标号求和得到
$$
     \mathbb E a_{ij}=\mathbb E a_{ji},\qquad
     \mathbb E(a_{ij}b_i)=\mathbb E(a_{ji}k_i).
                                                                    \tag{4}
$$

现在证明 (2)。用 (1) 的第二式乘 $\Phi'(k_i)$，得
$$
 v_i\partial_i\Phi(k_i)+\sum_j a_{ij}(\Phi(k_j)-\Phi(k_i))
                      =\sum_j a_{ij}D_\Phi(k_j,k_i).
$$
内部点求和并按 $p$ 积分，角分部积分和 (1) 第一式使全部内部项相消。无角边界项，因为 $v_i$ 在两端皆零，且由 (1) 加权导数有界。在加上从端点出发的两方向相应贡献后，剩下
$$
     \sum_{A=l,h}\sum_{i\in V}
       \mathbb E\left[(a_{iA}-a_{Ai})\Phi(k_A)
                  +a_{Ai}\Phi'(k_A)(k_A-k_i)\right].
$$
第一项由 (4) 为零。第二项从端点 $h$ 得 $\Phi'(1)H^{\mathsf T}K L$，从端点 $l$ 得 $-\Phi'(0)L^{\mathsf T}K H$，这里使用了 (3)。$b$ 的式子把 $a$ 换成转置并将角导数反向即可。

## 角流中的两项

取[带电流量](../../lee/phase/flow.md)的端点 $H$，定义
$$
              j_{ij}=\mathbb E[a_{ij} b_i-a_{ji} b_j].
$$
它恰等于 $J_{ij}\langle(Y_iX_j-X_iY_j)\sum_s H_sY_s\rangle$ 于内部边，端点边按上式定义。任取确定函数 $\eta$，满足 $\eta_h=1,\eta_l=0$。则
$$
         T=\sum_{\{i,j\}}(\eta_i-\eta_j)j_{ij}.
$$
内部散度为零由 (1) 对 $pv_i b_i$ 求导积分得，端点散度由 (3) 得。用 (4) 将同一流量写成 $\mathbb E[a_{ji} k_i-a_{ij} k_j]$，相加除二，有
$$
  \boxed{\quad
   4j_{ij}=\mathbb E\Big[c_{ij}(b_i-b_j+k_i-k_j)
                 +d_{ij}(b_i-k_i+b_j-k_j)\Big].
  \quad}                                                           \tag{5}
$$
令
$$
   E=\sum_{\{i,j\}}(\eta_i-\eta_j)^2\mathbb E c_{ij},\qquad
   U=\sum_{\{i,j\}:\,\eta_i\ne\eta_j}
          \mathbb E\left[\frac{d_{ij}^2}{c_{ij}}
                              (b_i-k_i+b_j-k_j)^2\right].
$$
从 (2) 的平方差和 Cauchy–Schwarz 得
$$
               \left|T-\tfrac14\sum_{\{i,j\}}
                 (\eta_i-\eta_j)\mathbb E[d_{ij}(b_i-k_i+b_j-k_j)]
                      \right|\le\sqrt{T E/2},
         \qquad T\le\sqrt{T E/2}+\tfrac14\sqrt{E U}.                  \tag{6}
$$
其中 $\mathbb E c_{ij}=2J_{ij}\langle X_i X_j-Y_i Y_j\rangle$ 于内边，由 (3) 或对 $Y_i X_j$ 作整体旋转分部积分得到。因而即使该荷二关联给出的能量很小，也仍需处理不同条件端点概率的差。

例如对两平板同尺度分离，若某列截断使 $E/T\to0$，那么 (5) 第二项承担的有向流量除以 $T$ 必趋于一，并且 $U/T\to\infty$。此为条件必要结论，(2) 本身没有将 $U$ 控制在 $T$ 的常数倍之内。
