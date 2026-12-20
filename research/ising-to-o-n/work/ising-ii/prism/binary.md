# 一根未观察轴与每边一个二值读数

采用[超平面密度比](hyperplane.md)中的模型和假设。以下仍然比较零场铁磁图及其局部极限。记 $v_i$ 为正交于给定单位向量 $e$ 的投影，$d_i=\sqrt{1-|v_i|^2}$，写 $s_i=v_i+\sigma_i d_i e$。取每条旧边上的观测系数为 $\beta$，在高斯半径标记后再独立地以概率 $\exp(-r_{ij}^2/2)$ 报告一，否则报告零。所见信息为全部 $v_i$ 和这些二值报告 $B_{ij}$。它仍满足该文 (1)。

## 有界恢复

取固定有限最近邻连通集 $D$ 及其中一棵生成树。对任意有界 Borel 测试 $H(s_D)$，存在只读 $D$ 上的投影与树边报告的有界测试 $T_H$，满足
$$
 \boxed{\qquad
    \widehat\lambda(T_H)=\lambda(H),\qquad
    \|T_H\|_\infty\le C_{D,N,\beta}\|H\|_\infty
 \qquad}                                                            \tag{1}
$$
对**所有共同正交不变的自旋律** $\lambda$ 成立。这里 $\widehat\lambda$ 按同一通道取样。$\lambda$ 不必是 Gibbs 态。恢复只针对测试的期望，允许使用带符号的测试，不是从一份记录精确解出样本。

先按共同 $O(N)$ 平均 $H$，不变其期望和上界。取固定小 $\delta>0$，对每个 $s_D$ 令
$$
    a(s_D)=\Pr_{u\sim{\rm Haar}(S^{N-1})}
                 \{\,|s_i\cdot u|\ge\delta\text{ 对所有 }i\in D\,\}.
$$
按并合界可取 $\delta=\delta(D,N)$ 使 $a\ge1/2$，并且 $a$ 是正交不变函数。固定 $e$ 后记 $E=\{\min_{i\in D}d_i\ge\delta\}$。由共同旋转平均，
$$
                     \lambda(H)=\lambda(\mathbf1_E H/a).             \tag{2}
$$
现在固定投影。在 $E$ 上把 $H/a$ 按有限符号立方体作 Walsh 展开。所有系数都是投影的有界函数，绝对值至多 $2\|H\|_\infty$。因共同反射 $e\mapsto-e$，只需偶数个符号的乘积。每个这样的乘积可写成树上一组不同边的 $\sigma_i\sigma_j$ 的乘积，把相应顶点两两配对后沿路取模二和即可。

由高斯积分，给定自旋后报告一的概率为
$$
      2^{-N/2}\exp[-\beta(1+s_i\cdot s_j)/2]
               =c_{ij}(v)\exp[-b_{ij}\sigma_i\sigma_j],
 \quad b_{ij}=\beta d_i d_j/2,\quad
 c_{ij}(v)=2^{-N/2}e^{-\beta(1+v_i\cdot v_j)/2}.
$$
故在 $E$ 上用
$$
                \frac{\cosh b_{ij}-B_{ij}/c_{ij}(v)}
                           {\sinh b_{ij}}
$$
替换 $\sigma_i\sigma_j$，恰好条件无偏且一致有界。各边在给定自旋后独立，故可在每个乘积里同时作此替换。乘上 $\mathbf1_E$，在补集上定义为零，就由 (2) 得到 (1)。同一个构造对每个平移使用，若原测试支撑不连通，先补一固定有限连通集。

## 梯度的幂和

设 $\eta$ 是[超平面密度比](hyperplane.md#结论)的任一图律或局部极限，$\pi$ 是同温度同时平移及内部正交不变的参考态，取偶周期极限。对任意固定有限集 $D$、$s>2$，有
$$
 \boxed{\quad
     \sum_{x\in Q_L}\sum_{i=1}^3
        \|\eta_{x+D}-\eta_{x+e_i+D}\|_{\rm TV}^{\,s}
                         \le C_{s,D,N,\beta}L\log^2(2L) .
 \quad}                                                              \tag{3}
$$
有限图情形要求在 $Q_{128L+5}$ 保留原格，$L$ 充分大。两个边缘移回同一位置。也可改用任意固定阶的光滑密度范数。对 $N=2$ 去掉对数。

令 $p=s/(s-1)$。对固定有界测试 $H$ 及方向 $e_i$，取 (1) 的读数 $T_H$。在参考态加观测后有
$$
              \log\widehat\pi\exp\left(\sum_x b_x\nabla_i T_{H,x}\right)
                      \le C\|H\|_\infty^p\sum_x |b_x|^p .              \tag{4}
$$
事实上给定自旋，$T_{H,x}$ 的条件期望是固定有界局部读数的平移，对其用[梯度指数界](../../continuity/slope.md#任意局部读数的梯度指数界与边缘律的平移)。余下条件中心化噪声按固定网格分组后各组条件独立，用有界中心变量的二次和一次界，以及组间的 Hölder 得到 (4)。

当 $b$ 支在 $Q_L$ 时，(4) 只用 $Q_{2L}$ 内的记录。令 $D_L^*=L\log^2(2L)$，$N=2$ 时令它等于 $L$。由记录的双向密度比及 (1)，
$$
 \sum_x b_x\eta(\nabla_i H_x)
     \le C D_L^*+C\|H\|_\infty^p\sum_x |b_x|^p.
$$
逐项优化即得 $\sum_{x\in Q_L}|\eta(\nabla_i H_x)|^s\le C D_L^*\|H\|_\infty^s$。再用[一次更新读取密度](../../continuity/slope.md#统一读出局部密度)及其导数得 (3)。此步只有固定窗支撑和常数上的放大。

(3) 是对真实局部边缘的定量结论。它没有将整个大盒的密度比从有噪声的记录转回完整自旋，也没有单独给出原点的收敛。
