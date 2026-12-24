# 在同一个混色取点处同时发生两块响应变化

**研究推导，待复核。** 在[有号差报告](bipolar.md)中改用两个磁平方的门槛。可使同一张矩形的一个交错角两块磁平方都大，另一个交错角两块都小。于是同时有正的两色响应变化和趋零的格条件混合差。所需两响应可在同一个格点取出。

## 设定

三维最近邻 $N=3,4$，取[周期磁化率端点](../../continuity/endpoint.md)、W 及可积二荷牛顿纪录上的[磁极点图列](../arrival/polemode.md)。把颜色分成维数 $d,e\le2$ 的非空两块 $A,B$，给出全有限图的第一块平方振幅 $x$，帽表示条件平均。$f,w$ 分别为磁极点页的 $F,H$，用实际单位自旋。取 $X,Z$ 各为 $A,B$ 中一根实轴，记
$$
 \begin{aligned}
     M&=\sum_i f_i s_i,&
     R_A&=\widehat{|M_A|^2}, &
     R_B&=\widehat{|M_B|^2},\\
     k_i&=\widehat{X_i X_f},&
     l_i&=\widehat{Z_i Z_f},&
     H&=\sum_i w_i(x_i-d/N).
 \end{aligned}
$$
$k_i,R_A$ 递增，$l_i,R_B$ 递减，这是[条件角单调性](../../os/vector/cluster.md#振幅单调差与正链权)。用 $x_{ij}$ 表一张矩形的四个振幅点，$k^{ij}_u=k_u(x_{ij})$ 等。

## 结论

对每个充分小的固定 $\delta>0$，在所说图列上可取质量至少 $c\delta^{N/2}$ 的联合子概率，四角的各自边缘均受两倍原振幅律支配。两条位移 $a=x_{10}-x_{00}, b=x_{01}-x_{00}$ 非负，逐点 $a_i b_i=0$，且 $x_{11}=x_{00}+a+b$。可同时保证
$$
 \begin{gathered}
      1\le R_A^{10},R_B^{10}\le2,\qquad
      R_A^{01},R_B^{01}\le\delta,\qquad
                R_B^{00},R_A^{11}\le\delta^{-1/2},\\
      \sum_i w_i a_i\ge c,\qquad \sum_i w_i b_i\ge c,
                                                                    \tag{1}\\
   \boxed{\qquad
     \sum_i w_i (k_i^{10}-k_i^{00})(l_i^{10}-l_i^{11})
                  \ge \frac1{de}-C\sqrt\delta .
            \qquad}                                                 \tag{2}
 \end{gathered}
$$
同时[矩形混合差 (4)](bipolar.md#两个读数各占一边)趋零。特别是对真实振幅密度的任一块角配分 $Z_E$，
$$
       \int_0^1\int_0^1
          \sum_{i\ne j}a_i b_j
              (\partial_i\partial_j\log Z_E)(x_{00}+s a+t b)
                                    \,ds\,dt\longrightarrow0          \tag{3}
$$
于该子概率下依概率成立。$Z_E$ 总是写作全表 $x$ 的函数，故第二块的两次导数同时带负号。常数 $c,C$ 不依赖 $\delta$，图列的起点可依赖它。

### 极点上的恒等量

$(R_A,R_B)$ 联合收敛到独立的 $\chi^2_d,\chi^2_e$，各固定阶矩收敛，且
$$
    H=\frac eN R_A-\frac dN R_B+o(1),\qquad
                  \sum_i w_i k_i l_i=\frac1{de}R_A R_B+o(1).
                                                                    \tag{4}
$$
这里及下文的极点误差可先固定 $\delta$。第一项由[凸恢复的格点应用](../arrival/rectify.md#高矩与格点应用)及条件收缩，因而给出全部平方的条件集中。第二项把无迹二次型 $X_i Z_i$ 的极点极限乘 $X_f Z_f$，再对振幅取条件期望。两块条件独立，分块的角旋转不变，故得到精确系数 $1/(de)$。此处不用两个块都有两根轴。

### 先选两个交错角

在有号差报告中取连续递增的 $F,G$，以任意充分窄的过渡层逼近
$$
          \mathbf1_{\{R_A>\delta\}},\qquad
          \mathbf1_{\{R_B\le\delta\}} .
$$
用 $F-G$ 保持均值。取过渡宽度趋于零的对角列，由极限无原子及 (4)，两个误差趋零于所有固定阶。由该页 (1)，末值 $\pi F,\pi G$ 分别趋于相应的极限均值，并且 $\operatorname{Cov}_\pi(F,G)\to0$ 于一次平均。故
$$
     \pi\{R_A,R_B\le\delta\}
        =\pi[(1-F)G]+o_{L^1}(1)
           \longrightarrow
              \Pr(\chi^2_d\le\delta)\Pr(\chi^2_e\le\delta)
                                    \gtrsim \delta^{N/2}.
$$

同一后验中独立抽两份，第一份要求两读数在 $[1,2]$，第二份要求都不超过 $\delta$。因前一事件的后验概率平均有固定正下界，联合事件有至少常数倍 $\delta^{N/2}$ 的质量。两个样本不可能有序，因 $R_A$ 与 $R_B$ 单调性相反。故必处在严格交错的两个角上，按需要标为 $x_{10},x_{01}$。单调性给出
$$
                 R_A^{00}\le\delta,\qquad R_B^{11}\le\delta .
$$
由[定量矩形不等式 (2)](bipolar.md#定量矩形不等式)，另两角的边缘也受两倍原律支配。按 (4) 的高矩，$R_B^{00},R_A^{11}$ 超过 $\delta^{-1/2}$ 的质量至多 $C_p\delta^{p/2}$，取 $p>N$ 后可删。由 (4) 第一式及两种单调性，
$$
       H^{10}-H^{00}\ge(e/N)(1-\delta)+o(1),\qquad
       H^{11}-H^{10}\ge(d/N)(1-\delta)+o(1).
$$
误差可在删去趋零的质量后取小。由于交错角上 $F,G$ 的两份差都趋于正负一的端值，[矩形的证明](bipolar.md#不退化的矩形)给出混合差趋零，进而有 (3)。

### 同点的两个变化

全表放在 $x_{10}$ 处的混色质量至少是 $1/(de)+o(1)$。另由单调性及 (4)，
$$
    \sum_i w_i k_i^{00}l_i^{10}
           \le\sum_i w_i k_i^{00}l_i^{00}
           \le\frac{\sqrt\delta}{de}+o(1),\qquad
    \sum_i w_i k_i^{10}l_i^{11}
           \le\sum_i w_i k_i^{11}l_i^{11}
           \le\frac{\sqrt\delta}{de}+o(1).
$$
展开乘积，保留右边最后一枚乘积的非负性，即得 (2)。特别在 $x_{10}$ 按 $w_i k_i^{10}l_i^{10}$ 归一化取点时，以至少 $1-C\delta^{1/4}$ 的条件概率有
$$
               k_i^{00}\le\delta^{1/4}k_i^{10},\qquad
               l_i^{11}\le\delta^{1/4}l_i^{10}.
$$
这两种变化可以一起发生在 $a_i=b_i=0$ 的位置。要与 (3) 矛盾还需把同点相乘的普通磁响应变化传到两组位移之间的热响应，本页未证这一步。
