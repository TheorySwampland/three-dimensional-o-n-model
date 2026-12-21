# 用普通根闭迹截断一对纯二荷

**研究推导，待复核。** 三维最近邻临界自由 XY，$G_{\rm lat},g_R$ 为点积核及其轴值，$b_R^2=K_{\rm lat}(R e_1)$ 为二荷轴值。设 $R$ 对 $3/2<\rho<3$ 合格，即
$$
          b_l\le C_0(R/l)^\rho b_R\quad(1\le l\le R),
                       \qquad m_R=R^3 b_R .
$$
不要求磁场高斯。设 $x$ 为格点，$E$ 在 $cR\le |y-x|_\infty\le CR$ 内，$0<c<C<\infty$ 固定。以 $\mu^J_{xx}$ 表任意有限图 $0\le J\le\beta_\chi$ 的普通有向流，起终点是 $x$ 上两枚不同标号的磁腿，仍按真空配分归一，故总质量一。$T_E$ 是它在 $E$ 内的实际时间，允许重访。

对每个固定实数 $p\ge1$，有
$$
                  \boxed{\quad \int T_E^p\,d\mu^J_{xx}
                                    \lesssim_p b_R m_R^p .\quad}      \tag{1}
$$
这里最外面是 $b_R$，两枚普通终端虽在同一点，却无需付 $g_R$。在全格取两根同号的开链，正端都在 $x$，负端都在 $y$。记其联合测度为 $\mathcal M_{xy}$，指定两对端的匹配与否都可读，**总质量**为 $K_{\rm lat}(x-y)$。对 $L>2C+2$，令 $D=x+Q_{\lfloor LR\rfloor}$。则
$$
 \boxed{\begin{aligned}
 \sum_{y\in E}\mathcal M_{xy}\{\text{有开链离开 }D\}
   &\lesssim_p R^3 b_R^2
            \left(b_{\lfloor LR\rfloor}/b_R\right)^{1-1/p},\\
 0\le\sum_{y\in E}
        \left(K_{\rm lat}(x-y)-\langle z_x^2\bar z_y^2\rangle_J\right)
   &\lesssim_p R^3 b_R^2
            \left(b_{\lfloor LR\rfloor}/b_R\right)^{1-1/p}
                          \qquad (J|_D=\beta_\chi).
 \end{aligned}}                                                     \tag{2}
$$
第一行先在有限自由盒取上极限。第二行只要求 $D$ 内最近邻边完整，其余任意削弱。若 W 且无纯接触子列，由[区间荷比](../spectrum/transfer.md#普通二点与荷二的区间比较)和 $g_{\lfloor LR\rfloor}\lesssim g_R/L$，括号为 $O(1/L)$。因此在[任意弱外端](response.md)的改图上，**不带外腿**的二荷对在分离窗上可直接用原极限核 $K$，平均绝对误差趋零，一端固定亦可。

## 同号的两枚根标签

由[带符号切口 (2)](../branch/cumulant.md#带符号的格点恒等式)，对互异的 $x,y_1,\ldots,y_k$，$k$ 为奇数，
$$
  2^k\int\prod_{i\le k} T_{y_i}\,d\mu^J_{xx}
       \ \le\sum_{\substack{\epsilon_i=\pm1\\\sum_i\epsilon_i=-1}}
                     \left\langle z_x^2\prod_i z_{y_i}^{2\epsilon_i}
                                                           \right\rangle_J .
                                                                    \tag{3}
$$
确实在普通根闭迹上，每组停留按实际次序有唯一一组交替符号，使原来两枚普通磁腿都取正号。未用到的真空项非负。这里两枚同号磁腿就是一个二荷，故右侧用 Ginibre 放大到全格后，若 $k+1$ 个位置互距至少 $l\le R$，由[二荷行和 (1)](../../embedding/association/harmonic-row.md)可估为
$$
                         C_k b_R^{k+1}(R/l)^{\rho(k+1)} .
$$
该文偶极长度取 $l$ 的小固定倍数。$l$ 有界时用 $b_R R^\rho\gtrsim1$。特别 $k=1$ 时 (3) 等号成立，
$$
                2\int T_y\,d\mu^J_{xx}
                            =\langle z_x^2\bar z_y^2\rangle_J .
                                                                    \tag{4}
$$

## 分格

选奇数 $k>p$ 且 $(3-\rho)k>3+\rho$。把含 $E$ 的一座边长 $O(R)$ 立方盒按每轴 $M$ 等分逐级细分，停在边长有界处，格点以半开盒归属。记第 $j$ 层尺度 $d_j\asymp R M^{-j}$，
$$
           U_j=\sum_{B\text{ 在第 }j\text{ 层}}
                             \int T_{B\cap E}^k\,d\mu^J_{xx}.
$$
从每个 $B\cap E$ 依时间独立取 $k$ 个位置。若互距至少 $d_j/M$ 的概率不足一半，则某个子胞承担了固定比例的时间。确实某一对过近的概率至少 $1/k^2$，给定第一点时第二点只在有界个邻胞中取值。此比例与 $M$ 无关。取 $M$ 大到与 $x$ 的间隔自动满足要求。在其余情形只需支付两倍的分离积分，按 (3) 估计，则
$$
 U_j\le C_k U_{j+1}
       + C_{k,M}R^3 d_j^{3(k-1)} b_R^{k+1}
                                        (R/d_j)^{\rho(k+1)} .
$$
底层用 $T_{B\cap E}\le |B|$ 及 (4) 得 $U_j\lesssim_{k,M} R^3 b_R^2$。取 $M$ 使 $M^{3(k-1)-\rho(k+1)}>C_k$，迭代得 $U_0\lesssim b_R m_R^k$。在 (4) 的一次矩与第 $k$ 矩之间插值，得到 (1)。

## 完整的两条路

在 (4) 中可保留根闭迹所到的点集。具体地，在 $y$ 的一次停留中选一个切口，反向从此处回到 $x$ 的部分，增加两枚不同标号的负腿并在 $y$ 补配，得到从 $x$ 到 $y$ 的两条开链。两种标签选择给出因子二。反向不改步列所经位置，实际时间拆成切口两侧的时间后总和也不变。故在有限自由盒中
$$
 \sum_{y\in E}\mathcal M_{xy}\{\text{有开链离开 } D\}
               =2\int_{\{\text{根闭迹离开 }D\}} T_E\,d\mu_{xx}.    \tag{5}
$$
在无限全格，[根闭迹触面 (4)](../../continuity/real-wick.md#反射图和二阶球谐)给右侧事件概率上界 $6 b_{\lfloor LR\rfloor}$，用六张格点面及轴值单调。说明穷竭次序。每个固定有限步列的权由[配分比 (3)](../../large-charge/twotrail.md#一条和两条开迹的权)传到自由极限。根闭迹留在固定盒中的全部步列可一起传递，因局部阶乘给出可和的长度尾。对任一面也可先取关于该面对称的穷竭，固定步列用 Fatou。没有逃向无穷的额外根闭迹质量，由[普通桥六面界](../mirror/window.md#穿过窗口与绕开窗口)在趋于无穷的辅助盒上得到。故每个面可分别用所引触面上界，再取并。

于是由 (1)、(5) 与 Hölder 得到 (2) 第一行。对于全在 $D$ 中的两根开链，改动 $D$ 外的耦合只需对未用边作削弱，步权不变，配分比不减，见[未动内盒上的路径比较](trial.md#在原图的自由内盒中保住一次标记)。全格与改图可先放在同一大盒内，放开改图的步列限制只增加质量，得第二行。这里的比较尚未允许在 $D$ 内删去一根任意弱的有源链。
