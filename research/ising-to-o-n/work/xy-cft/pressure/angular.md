# 稀疏完整真角的旋转信息

取有限铁磁 XY 图，$X_i=\cos\theta_i$，$Y_i=\sin\theta_i$，纵场 $h\ge0$。$S$ 为内部无边的任意一张点表，要求其上加权度与场强有固定上界 $D$。给定 $S$ 的全部真实角度。记
$$
   m_i=\mathbb E_h X_i,\qquad
   G_{ik}=\mathbf1_{\{i\ne k\}}\mathbb E_0(s_i\cdot s_k),
                        \qquad i,k\in S .
$$
特别地，$G$ **对角为零**。以 $I_S$ 表所有外场共同旋转的 Fisher 信息。以下为研究推导，待复核。

## 结论

有只依赖 $D$ 的 $c,C>0$，使
$$
 \boxed{\quad
        \|G\|_{\rm op}\le c
       \quad\Longrightarrow\quad
          I_S\le C\left(\sum_{i\in S}m_i^2+
                                   \operatorname{Tr}G^2\right).
       \quad}                                                        \tag{1}
$$
不要求 $\sum_i m_i^2$ 小。该式允许改成对点表自旋作旋转，甚至给每个点任一模至多一的固定旋转速度，此时只要求在实际零角律上计算。证明将每个真角变成一份正的二维高斯报告的确定函数，再用[旋转信息与熵](rotation.md)。下文需要的高斯输入逐点条件独立，但**没有**假定原来的取样角独立。

## 同点标签的阶乘

写 $\zeta_i=e^{\mathrm i\theta_i}$，取整数表 $q$，$n_i=|q_i|$，$L=\sum n_i$。在位置 $i$ 放 $n_i$ 枚不同标签。记 $M(n)$ 为对这些标签的所有部分匹配求和，每条配对付权 $G_{ik}$，每枚单独标签付 $m_i$。则
$$
         0\le \mathbb E_h\prod_i\zeta_i^{q_i}
                     \le\frac{C^L}{\prod_i n_i!}\,M(n).            \tag{2}
$$
此处的阶乘允许较大的固定指数底数。特别地，固定点表上不会因重复高次谐波损失收敛半径。

为证，用[实颜色开路](../arm/vacuum.md#记号与抽路)，给各标签向量 $(1,\pm\mathrm i)$。同号互配给零，异号给二，通向场端给一。故只须处理实际配对所指定的部分匹配。设各点已有振幅 $p_i\in[0,1]$，它乘到每个读数、每个场和每个边的相应端。单抽一条异号标签路时，包含因子二的质量至多是削弱后零场点积核；抽一枚标签通场路时，质量为削弱后磁化。这两项分别至多
$$
                 C p_i^2 p_k^2 G_{ik},\qquad C p_i^2 m_i .
$$
确实在相关分子中先只把所列端点的振幅恢复到一。非零项在每个这种端点都含插入，共有正偶数次幂。配分比只付固定常数，因改变的总相互作用与场有界。其余点的恢复用 Ginibre 单调性，异号路径还用撤场的横向核上界。配对标签必在不同点，因同一点标签同号。

现在固定要抽的路径，令 $t_x$ 表余图在 $x$ 的振幅平方相对于原来 $p_x^2$ 的比。路径在 $x$ 访问 $k_x\ge1$ 次时，根据[路径余图积分](../../large-charge/defect.md#三个精确读数)，其条件权相对 $\operatorname{Beta}(1,k_x)$ 乘积只多余图配分因子。固定其它 $t_x$ 后，只在本步删去标签的一个或两个端点上看这条条件律，归一密度比至多为固定常数。故对于每个删去一枚标签的端点，余下 $n_i-1$ 枚标签所需的幂 $t_i^{n_i-1}$ 在积分中至多付 $C/n_i$，两个端点同时成立。对路径总数归纳，这证明 (2)，更精确地已有削弱时右侧另乘 $\prod_i p_i^{2n_i}$。通向场端的路也按同一积分处理，可先指定场端位置，再求和。最后放宽到一切部分匹配只增加上界。

## 正的高斯输入

以 $\gamma$ 记二维标准高斯律。对 $0<\rho<1$ 取
$$
      a_n(\rho)=
           \mathbb E e^{\mathrm i n(\arg U-\arg V)},\qquad
       V=\rho U+\sqrt{1-\rho^2}\,N,\qquad U,N\sim\gamma
$$
两者独立。$a_0=1$，$a_{-n}=a_n$。对 $n\ge1$，
$$
          a_n(\rho)\ge \rho^n\frac{\Gamma(1+n/2)^2}{n!}
                         \ge (\rho/C)^n .                           \tag{3}
$$
确实相关 $\rho$ 的 OU 算子是相关 $\sqrt\rho$ 的自伴算子的平方。$z(U)^n/\sqrt{n!}$，$z(U)=(U_1+\mathrm i U_2)/\sqrt2$，是后一算子的单位特征向量，特征值为 $\rho^{n/2}$。将 $e^{\mathrm i n\arg U}$ 投到此向量并用极坐标积分即得，末步由 Stirling 估计。

先按真实边缘抽取 $S$ 外的全部自旋。给定它们后，各 $i\in S$ 相互独立，各自相对于均匀角的条件密度 $p_i$ 是参数向量模不超过 $D$ 的 von Mises 密度。将它的第 $n$ 个 Fourier 系数除以 $a_n(\rho)$，所得函数记作 $p_i^\sharp$。取只依赖 $D$、充分接近一的固定 $\rho<1$，则所有 $p_i^\sharp$ 均为严格正的密度。因为原密度有统一正下界，原系数模至多 $C_D^{|n|}/|n|!$，由 (3) 以及 $a_n(\rho)\to1$ 得一致逼近。

给定同一外界后，独立生成 $U_i$，相对于 $\gamma$ 的密度为 $p_i^\sharp(\arg U_i)$。记无条件的输入律为 $P^\sharp$。再给各点独立叠加标准高斯得到 $V_i=\rho U_i+\sqrt{1-\rho^2}\,N_i$。给出 $(\arg V_i)_{i\in S}$ 恰好得到原始的整表真角联合律。事实上输出角的第 $n$ 谐波作用到输入的角密度上就是乘 $a_n$，逐点验证后用条件独立性即可。整个构造与逐点旋转等变。

## 输入熵与旋转

由 Parseval 和 (2)、(3)，
$$
 \begin{aligned}
     \int\left(\frac{dP^\sharp}{d\gamma^{\otimes S}}\right)^2
                             d\gamma^{\otimes S}
       &=\sum_q\left|\mathbb E_h\prod_i\zeta_i^{q_i}\right|^2
                                      \prod_i a_{n_i}^{-2}\\
       &\le \sum_{n_i\ge0}\frac{C_1^{\sum n_i}}{\prod_i n_i!}
                                               M(n)^2 .
 \end{aligned}
$$
每份重数的符号选择至多 $2^L$，已计入 $C_1^L$。对 $t\|G\|_{\rm op}<1$、$t\ge0$ 有
$$
    \sum_n\frac{t^{\sum n_i}}{\prod_i n_i!}M(n)^2
       =\det(I-t^2 G^2)^{-1/2}
             \exp\!\left[t m^{\mathsf T}(I-tG)^{-1}m\right].
$$
这只是两份独立高斯的重叠矩母函数的幂级数。先对正定对称矩阵 $G$ 作高斯积分验证，每次项都是多项式，故系数等式延至任何实对称矩阵。右端在 $|t|\|G\|_{\rm op}<1$ 解析，因而适用于这里的零对角核，无须将它当成协方差。取 $C_1\|G\|_{\rm op}<1/2$，再用 Jensen，得到
$$
       D(P^\sharp\Vert\gamma^{\otimes S})
                  \le C\left(\sum_i m_i^2+\operatorname{Tr}G^2\right).
$$
最后在[旋转信息式 (1)](rotation.md)取 $A=I$，输入律 $P^\sharp$，精度 $t=\rho^2/(1-\rho^2)$。其 $3t$ 时的匹配高斯熵由数据处理至多为刚得的输入熵。该式对无界输入可先在旋转不变的球内截断归一，令半径增加时输入熵收敛；高斯平滑密度及转角导数逐点收敛，Fisher 积分用 Fatou 即可。最后取角不会增加信息，证明 (1)。

## 超过一维的中面点表

假设三维 $\beta_\chi$ 有非零全格距磁极限，取标准柱曲率的无界纪录 $T$。任取
$$
                   0<d<\frac{4\Delta}{1+2\Delta}.
$$
因 $2\Delta>1$，右端严格大于一。在真中面取任一互距至少 $c R^{1-d/2}$ 的点表 $S$。则有某个 $\kappa>0$ 使
$$
                         I_S\le C R^{-\kappa}T^{1-\delta}.            \tag{4}
$$
选 $1<q<2\Delta$ 且 $d<2q/(1+q)$。由点数上界 $C R^d$ 和[二点幂界](../normalization.md#由格点直接取低维磁迹)，最大行和至多 $C R^{d-q}$，而 $\operatorname{Tr}G^2\le C R^{d-(2-d)q}$，两指数均为负。由[一臂增益](../charge/soft.md)还有 $\sum m_i^2\le C R^d a_R^2 T^{1-\delta}$。这证明 (4)。

由[真中面的角信息](angle.md#真实角场的预测)，$H$ 在该点表上的预测平方均值至多 $C R^{-\kappa}T^{-\delta}$。积分 Fisher 界，所有固定局部角位移 $h/\sqrt T$ 都不能在这张**完整真角表**上分辨。因而有[正态路径的条件独立](orbit.md#三高斯报告不能检出这一模式)。亦可将中面改成中段内同样大小的平面，保留 (4) 及共同角不可辨结论。与[只读纵向](dilute.md#三维中面上的应用)相比，(4) 的指数范围更小，原因是平方迹尚未扣除。
