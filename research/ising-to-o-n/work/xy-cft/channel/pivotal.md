# 给定一轴和另一轴的开边后估计远端角导数

**有限图定理，研究推导待复核。** 铁磁 XY，$h=u+v$ 为非负纵场，$U,V$ 是两组场各自的支撑。记 $X_i=\cos\theta_i,\ Y_i=\sin\theta_i$，$Y_v=\sum_i v_iY_i$。取 $P\subset A$，$A\cap(U\cup V)=\varnothing$。写 $F$ 为 $A$ 的内沿，即在 $A$ 内与外部相邻的点。$T(A,V)$ 取无背景的两端硬钉曲率。

给出 $A$ 内全部 $Y$ 真坐标与 $X$ 色内部的全部 FK 开闭，记资料为 $\xi$。内开簇中同时碰 $P,F$ 的数目记作 $N$，即使在外部已合并也分开计。可再要求这些簇中任一批均取正号。则
$$
  \boxed{\qquad
      \big|E_h[Y_v\mid\xi,\ \text{指定的簇均为正}]\big|
                       \le 2 T(A,V).
       \qquad}                                                       \tag{1}
$$
给定值按相应的条件核读取，可忽略零概率的条件。这里的 $Y_v$ 是旋转远端 $v$ 的一阶导数。特别对任意满足 $0\le a_x\le1$ 的实数，
$$
   H=\sum_{x\in P}a_x\sin(2\theta_x)
   \quad\Longrightarrow\quad
   \boxed{\quad
             |E_h[H Y_v]|\le
                    6 T(A,V)\sqrt{E_h N}\sqrt{E_h H^2}.
          \quad}                                                     \tag{2}
$$
若 $T(A,F')$ 在两组 $F'=U,V$ 上均不超过 $M$，且 $T(P,F)$ 也不超过 $M$，$P\cap F=\varnothing$，则
$$
   \boxed{\quad
          |E_h[H Y_v]|\le C_M T(A,V)
            \left(\sum_{x,y\in P}
                   E_{\rm free}\cos(2\theta_x-2\theta_y)\right)^{1/2}.
        \quad}                                                       \tag{3}
$$
右端在同一图、无场和自由边界计算。空集的曲率取零。

## 把条件角导数推到正交端

给 $d_i=X_i^2$ 后两色符号独立。已给的 $A$ 上 $Y$ 真值，在外面第二色产生任意实场。各场的绝对值不超过把 $A$ 全部固定到 $Y+$ 时的值。第一色在 $A$ 上只留下内部合并与若干正号，还带有原来的 $h$。按[单轴真坐标的振幅比较](../risk/background.md#任意带号横向真坐标)，条件下其余 $d$ 的律随机大于 $A$ 全钉 $Y+$ 时的律。具体地，相对于后者，第一色的符号配分比随 $d$ 增大，由非负场的 Griffiths 单调性。第二色配分比也随 $d$ 增大，由[绝对场上界的对数导数](../risk/half.md#一个投影的全部磁矩)。参照振幅律有格条件。

固定 $d$ 时，每个 $Y_j$ 的均值绝对值亦不超过 $Y+$ 参照在该 $d$ 的均值，后者随 $d$ 减小。因而 (1) 左端至多
$$
                        E_h[Y_v\mid A\text{ 全钉 }Y+].
$$
现在给 $A$ 一组额外强度为 $w$ 的场，将它从 $X+$ 旋至 $Y+$。按[三标签的带标记因子 (4)](../../walsh/finite/release.md#一条带标记的角因子)，或[已有背景的正交端估计](../risk/background.md#移动一个端分别看另两组)，在该角度
$$
                E[Y_v]\le 2v^\mathsf T K_{u+v+w}w
                               \le 2T(A,V).
$$
第二步用横向核随场减小及两端曲率随场增大。令 $w$ 在 $A$ 各点趋于无穷就有 (1)。

## 每个内簇只付一次

对每个 $X$ 色内开簇 $C$，记其符号为 $\sigma_C$，置
$$
            b_C=2\sum_{x\in P\cap C}a_x |X_x|Y_x .
$$
它由 $\xi$ 确定，且 $H=\sum_C b_C\sigma_C$。若 $C$ 不碰内沿，符号是独立公平号，故其贡献为零。否则由 $\sigma_C=2\mathbf1_{\sigma_C=+}-1$ 及 (1)，
$$
          \big| E_h[\sigma_C Y_v\mid\xi]\big|\le6T(A,V).
$$
在不超过 $N$ 个求和项上用 Cauchy，得到
$$
      |E_h[H Y_v]|\le6T(A,V)
                        \sqrt{E_h N}\left(E_h\sum_C b_C^2\right)^{1/2}.
$$
给定全图 $d$ 与第一色全部开边，包括通向外场的边。此时 $E_h[\sigma_C\sigma_{C'}\mid d,\text{开边}]\ge0$，而所有第二色二点均非负，第二色独立于这些第一色资料。由 $a_x\ge0$，即使两个内簇在外部合并，展开 $E_h H^2$ 后的不同簇交叉项期望也非负。因此
$$
                    E_h\sum_C b_C^2\le E_h H^2 ,
$$
即得 (2)。这一步保留了二荷的方差单位。若在求和前先将 $Y_x$ 逐点取绝对值，就不能得到同一结论。

## 两个自由图读数

真角边缘在 $A$ 上相对自由图的密度至多
$$
                 \exp\{2\log(2)\,[T(A,U)+T(A,V)]\}.
$$
事实上沿场强积分，[全对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)表明最大值在 $A$ 全钉 $X+$ 取得，继而用[相对角压强](../../lee/phase/angle.md)和分片。给定真角后内开闭使用相同的私有随机数。因此 $E_h N,E_h H^2$ 都至多比自由图增大固定倍数。由[截断穿越数 (1)](../risk/truncated.md#只给带外振幅与开边)，自由图的 $N$ 有均匀几何尾。自由图中 $E H^2$ 按整体转角等于二荷双和带权 $a_xa_y/2$，各项非负，得到 (3)。
