# 齐次四腿分布的消去

**研究推导，待复核。** 只考虑三维实空间。以下证明[四阶尺度平均](average.md#齐次极限)和[两次 Laplace 的支撑](double.md#结论)彼此矛盾。这里的分布允许有集中在重合点上的部分。

## 分布命题

令 $\mathcal S(x_1,x_2;x_3,x_4)$ 是温和实分布，关于共同平移及空间立方群不变，包括同时反演，且
$$
 \begin{gathered}
      \mathcal S(t\mathbf x)=t^{-2}\mathcal S(\mathbf x)
                                      \quad(t>0),\\
      \operatorname{supp}\Delta_i\Delta_j\mathcal S
                  \subset\{x_i=x_j\}\quad (i\ne j).
 \end{gathered}                                                      \tag{1}
$$
它在每对内对称，交换两对不变。对任意实光滑紧支 $f$、非负光滑紧支 $h,k$，
$$
                       \mathcal S(f,f;h,k)\ge0 .                     \tag{2}
$$
则 $\mathcal S=0$。

## 同时微分四个位置

令 $F=\Delta_1\Delta_2\Delta_3\Delta_4\mathcal S$。由 (1) 它支在四点全重合处。平移不变使之在三个三维差变量上是支在原点的分布，次数为 $-10$。故只能是九维点质量的一阶导数的线性组合。同时反演不变迫使
$$
                               F=0 .                                \tag{3}
$$

下文也用到这两个基本事实。平移不变的分布在共同平移变量上为常数，这是其沿所有共同平移的一阶导数为零的直接结果。在若干线性坐标为零的子空间上支撑的温和分布，可以唯一写成这些坐标中点质量的有限阶导数乘其余坐标的温和分布之和。后一事实可在法向变量对测试函数展开至分布的阶数，乘一个在零附近等于一的截断。余项再乘半径趋零的截断后，至该阶的全部导数在紧区趋零，故分布读不到余项。用法向多项式乘截断即可逐项提取系数及看出温和性。

## 三次微分不再依赖第四点

固定实光滑紧支 $\varphi$。只在第一对代入测试，令
$$
                 K(y,z)=\mathcal S(\Delta\varphi,\Delta\varphi;y,z).
$$
对任意非负光滑紧支 $p$，$K(p,z)$ 为非负分布。由 (1)，它在 $\operatorname{supp}\varphi$ 以外关于 $z$ 调和，因 $\Delta_1\Delta_4\mathcal S$ 的支撑包含条件。于是它在大球以外有界。一种直接证明是，在球外非负调和函数的球面平均为 $a+b/r$，在球冠用半径 $r/4$ 的球平均即由邻近球面平均控制。这里无需预先假定极限趋零。

对任意实光滑紧支 $p$，$K(\Delta p,z)$ 在大球外也有界，因为 $\Delta p$ 可写成两个非负测试之差。由 (3)，它在**整个**空间调和，故为常数。于是 $\Delta_y K$ 与 $z$ 无关。对 $\varphi$ 极化并用乘积测试的稠密性，得到
$$
             \Delta_1\Delta_2\Delta_3\mathcal S
                         \quad\text{与 }x_4\text{ 无关}.             \tag{4}
$$
任取三枚编号，总有一对完整包含在内，同样得 (4)。这里用到了带号窗的正性，尤其是 (2) 中允许 $f=\Delta\varphi$。

## 只剩两种三点核

(4) 左侧支在 $x_1=x_2=x_3$，与共同平移及第四点无关，在两个差变量的次数为 $-8$，故只能含总阶二的点质量导数。由空间立方对称，它是各 Laplace 和混合点积导数的线性组合，因为坐标反号消去异轴，坐标置换使三轴系数相等。再用 $\nabla_1+\nabla_2+\nabla_3=0$ 化掉混合项。前两点对称，所以存在 $\lambda,\mu\in\mathbb R$ 使
$$
     \Delta_1\Delta_2\Delta_3\mathcal S
                =\big[\lambda(\Delta_1+\Delta_2)+\mu\Delta_3\big]
                             \delta(x_1-x_2)\delta(x_1-x_3).
                                                                    \tag{5}
$$
其它三元组用同一系数，$\lambda$ 对应该组中完整的一对。

令 $P_{ij}=1/(4\pi |x_i-x_j|)$，故 $-\Delta_i P_{ij}=\delta(x_i-x_j)$。将编号 $i$ 在原分割 $12;34$ 中的同伴记为 $i'$，另两点记为 $k,l$，置
$$
       \mathcal S_*=\sum_{i=1}^4\left[
            \lambda P_{ii'}(P_{ik}+P_{il})+\mu P_{ik}P_{il}\right].
                                                                    \tag{6}
$$
所有项都局部可积。对含三个位置的单项 $P_{ij}P_{ik}$，先对两个叶子各作 Laplace，再对中心作 Laplace，得 $\Delta_i[\delta(x_i-x_j)\delta(x_i-x_k)]$，故 (6) 满足全部 (5)。各单项也满足 (1) 的支撑条件。对两个叶子微分便得到两个点质量，对中心和一枚叶子微分可先在叶子形成点质量，再动中心，支撑仍在这对重合处。

## 没有齐次余项

令 $U=\mathcal S-\mathcal S_*$。由上节，$\Delta_i\Delta_j U$ 支在 $x_i=x_j$ 且在另外两个变量分别调和。以 $x_j$ 为共同原点，在差变量 $x_i-x_j$ 展开为点质量的导数。每个系数在其余两个差变量上调和，因温和而为多项式，例如在这两个变量上作 Fourier 变换，频率支撑只有零。若法向导数阶数为 $m$，由 $-6$ 次齐性，其系数只能为 $m-3$ 次齐次多项式。每个非零项在同时反演下都带符号 $(-1)^{2m-3}=-1$，与反演不变矛盾。因此全部 $\Delta_i\Delta_j U=0$。

固定 $i$，$\Delta_i U$ 在其余三个变量的 Laplace 之和下调和，平移不变后便在九个差坐标上调和。负次数齐性与全空间光滑性给 $\Delta_i U=0$。对 $U$ 自身再做一次即得 $U=0$。

## 带号测试迫使两系数消失

取 $f$ 实光滑紧支，$I=\int f$，$V=P*f$，其中 $P(x)=1/(4\pi|x|)$。对 $c\ne d$，(6) 代入 (2)，由非负近似单位可得
$$
 \begin{aligned}
  0\le \mathcal S(f,f;c,d)
      ={}&2\lambda\int f V(P_c+P_d)
                   +2\lambda P(c-d) I\big(V(c)+V(d)\big)\\
         &+2\mu I\int f P_c P_d +\mu\big(V(c)^2+V(d)^2\big),
 \end{aligned}                                                       \tag{7}
$$
$P_c(x)=P(x-c)$。取 $f$ 的支撑避开 $c$。令 $d\to c$，仅第二项可能无界。可使 $I V(c)$ 为任一符号，故 $\lambda=0$。再指定
$$
                 I=1,\qquad V(c)=0,\qquad \int f P_c^2=\pm1 .
$$
这些条件可同时达到，因在离 $c$ 三个不同半径处取三个充分窄的单位小窗，三个线性泛函形成接近可逆 Vandermonde 矩阵的表。取其实线性组合即可。此时 (7) 的极限分别为 $\pm2\mu$，故 $\mu=0$。证毕。
