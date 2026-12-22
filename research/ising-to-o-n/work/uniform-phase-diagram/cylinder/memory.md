# 任意有限分量的有序长柱方向极限

三维最近邻铁磁单位球面，$2\le N<\infty$，固定有序点 $m>0$，偶周期方截面面积 $A=L^2$。先取时间无穷长的零场平稳柱。用 $\bar S_t$ 表示第 $\lfloor At\rfloor$ 层的整层平均，谈连续路径时在相邻层间线性插值。以下为研究推导，待复核。

## 定理

过程 $\bar S/m$ 在紧时间区间上紧。每个子列极限都是均匀起始、生成元为 $b\Delta_{S^{N-1}}$ 的球面布朗运动，其中
$$
         \boxed{\qquad
                       \frac1{2\rho}\le b\le\frac1{2\beta m^2}.
                       \qquad}                                      \tag{1}
$$
$\rho$ 是[体刚度](../../continuity/stiffness.md)。这里包括圆周，此时生成元为 $b\,\partial_\phi^2$。所有这些维数都有[实场压强极限](tower.md#一从有限时间窗到整条柱)
$$
    A\log\big\|e^{h X\cdot M/(2A)}P e^{h X\cdot M/(2A)}\big\|
          \longrightarrow\lambda_{\max}(b\Delta_{S^{N-1}}+hm X\cdot n)
                                                                    \tag{2}
$$
及[层均值球谐所见的单一能量](tower.md#二层均值在极限中看到的能量) $b\,q(q+N-2)$，按能量乘 $A$ 计。$X$ 是单位方向，$M$ 是层平均，$P$ 为真空平稳转移。没有在 (1) 中确定不同柱宽子列的 $b$ 是否相同。

紧性、(1) 的常数及短时律见[弦长定理](chord.md)。$N\ge3$ 的过程结论已有[稳定子证明](rotor.md)。以下证明无需非平凡稳定子的圆周情形。在该情形中，已知极限是圆值过程仍允许过去和未来共享方向以外的信息。我们通过一次单层加场使任意两侧的这种联系趋零。

## 一　用能量很小的一段过渡

用[正交两色的输运](pin.md)的 $s<0<t$ 及三个场层，固定 $H=2^{4k}$。取[电阻估计](resistance.md)给出的同一事件 $G$ 和 $\delta=2^{-j},\,k\le j\le2k$，写 $R=R_\delta$，$l=\lfloor\delta A\rfloor$。$\mathcal E_R$ 计入 $R$ 向外各二十层中的边。下面证明
$$
       \gamma\le C(H+2)\mu(G^c)+C\delta^{1/4}
                  +C\sqrt{\mu\mathcal E_R}+o_L(1) .                 \tag{3}
$$
常数不依赖 $k,j$，误差对固定 $k$ 下的有限个选择一致。

由[角度输运式 (6)](pin.md#三剩下的一项是实际电流)及[层平均式 (3)](potential.md#一沿时间读出层均值)，只需控制
$$
                \frac1l\,\mathbb E_h\left[
                   \mathbf1_G\sum_{i\in R} J_i w_i\right],
                  \qquad w_i=u_i z_i .
$$
按[电流的空间分解](potential.md)逐样本写成
$$
       \sum_{i\in R}J_i w_i
         =\left(\sum_{i\in R}J_i\right)\operatorname{av}_R w
                          +\sum_{b\subset R}\Psi_b\nabla_b w.
$$
第一项除以 $l$ 后用电流四阶矩和 $0\le w\le1$，绝对贡献至多为
$$
      C\sqrt{A/l}\,(\mu[\mathbf1_G\operatorname{av}_R w])^{3/4}
                    \le C'\delta^{1/4}+o_L(1).
$$
第二项对边 $b=ij$ 写
$|\nabla_b w|\le z_i|\nabla_b u|+u_j|\nabla_b z|$。用[绕路式 (2)](resistance.md#结论)和[电流估计 (1)](potential.md#结论)作加权 Cauchy，绝对贡献至多为
$$
  \frac{C}{l}\sqrt{\mu\mathcal E_R}
          \left(\mathbb E_h\,\mathbf1_G\sum_{b=ij\subset R}
                           D_b |\Psi_b|^2(z_i^2+u_j^2)\right)^{1/2}
       \le C'\sqrt{\mu\mathcal E_R}+o_L(1).
$$
最后用了 $Al\delta\asymp l^2$。从而 (3) 成立。

这些带的固定增厚至多有有界重叠。由[总能量 (3)](pin.md#一两个端点概率)，对每个充分大 $L$ 可选其中一条带使 $\mu\mathcal E_R\le C/(k+1)$。先取 $L$ 的上极限，(3) 右端至多为
$$
              C(H+2)e^{-c2^k}+C2^{-k/4}+C(k+1)^{-1/2} .
$$
让 $k\to\infty$ 即得[单层隔离 (1)](pin.md#目标)。

## 二　从两点到给定方向后的独立性

去掉两张端层的场，只留零层的 $H e\cdot\bar S_0$。端点二点 $\mathbb E_h[\bar Y_s\bar Y_t]$ 至多放大 $e^4$ 倍。确实各场同向，横向二点可由[实场标记路](../../continuity/real-wick.md#被标记的一条路)精确读出。每条标出的路的剩余自旋配分及未删配分分别至多损失 $e^2$ 因子。故单层隔离仍成立。

取任一过程极限 $n$。固定 $H$ 的重权先传到极限，再令 $H\to\infty$，给出条件于 $n(0)=e$ 的横向交量为零。条件版本可由共同正交对称性连续选取。由时间平移，这给出[横向交量](interval.md#一一个时刻的完整分布) $p_{s,t}(u)=0$ 对所有 $s<u<t$ 成立。

按[从一个交量到全体实场的论证](interval.md#四由一条路检验整个方向过程)，给定任一时刻方向后两侧独立。具体地，给两侧任意有限组的层平均各加固定向量场，这些场可以不同向。实场标记路上界与单独留中层场相比至多乘固定倍，故两侧任意两个端点读数的协方差都趋零。对两组场强积分，即得给定中层方向的两侧联合矩母函数分解。Markov 性与弦长的短时高斯律决定各次球谐的热半群，证明 (1) 的过程结论。此时[有限时间窗的压力比较 (2)](tower.md#一从有限时间窗到整条柱)直接给出 (2)。

特别地，[开路式 (1)](interval.md#定理)中的零占用原子在圆周的通过区间内也消失。对每个给定的中间时刻，唯一开路径的归一化占用在归一化后为 $[0,1]$ 均匀分布。在两端以外距离近端 $r>0$ 处，正占用的相对质量为 $e^{-4br}$，代入二次谐波及外侧的一次谐波即可。这一项只涉及固定时刻，还未由一次投影恢复圆周删路后的全部多时刻方向。
