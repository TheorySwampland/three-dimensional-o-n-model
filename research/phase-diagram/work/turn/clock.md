# 两根强空轴下用一份预测控制三条指定路

研究推导，待复核。有限图，$N\ge2$，两根强空轴 $X,Y$，其余坐标的实场、负半定单点二次势和受强边支配的矩阵键允许同[单根强轴](slot.md)。记原期望为 $\mu$。取非负窗 $b$，$X_b=\sum_i b_i X_i$，其余轴类似。写
$$
    K_{ij}=\mu(X_i X_j),\quad
    H_i(j,b)=\mu(X_i X_j Y_iY_b),\qquad A_i=H_i(b,b).
$$
$T(i,j,b)$ 为[三角式](../approach/triangle.md)中的三条指定路的权，每对窗 $i,j,b$ 恰各一条。每处两枚腿有别，事先指定各腿接哪一枚，不再求接法。只有两根强空轴时也可按实配对读出，一条路仍乘一份强键乘积，圈的维数不改。三条路均不接其它场和二次势，余部仍用原作用的真空收缩。

## 有噪声的一阶预测

读 $R_i=Y_i+\sigma_i\xi_i$，$\sigma_i>0$，噪声独立标准实高斯。$w$ 是任意实列，$w_i=0$ 时允许略去该点报告。令
$$
            U=\sum_i w_i X_b X_i Y_i,\qquad
                            \widehat U=E[U\mid R].
$$
则
$$
    \boxed{\qquad
       \sum_{ij} w_i w_j T(i,j,b)
            \le E\widehat U^2+\sum_i \sigma_i^2 w_i^2 A_i .
          \qquad}                                                     \tag{1}
$$
$X_b$ 在读数中是一根实际轴的线性和，右侧没有三条指定路。允许给定整批记录作非线性预测。$b$ 的支撑可以包括整图。

在原图先加 $\epsilon X_b$。用[开路矩阵 (1)](slot.md)，令强轴 $T$ 为 $X$，取 $D_i=w_i(R_i+\sigma_i^2\partial_{R_i})$，系数只在求导后代入。对同一指标取两次时特别不可微分前一枚 $R_i$。作用在条件高斯密度上，一枚算子给 $w_i Y_i$，两枚给
$$
                   w_iw_j(Y_iY_j-\mathbf1_{\{i=j\}}\sigma_i^2).
$$
除以 $\epsilon^2$ 后令 $\epsilon\downarrow0$，允许 $b$ 有零项由连续性即可。右边一次导数的首项除去密度即 $\widehat U$。左边 $M_{ij}$ 在给定全部 $X$ 外坐标后计算，除以 $\epsilon^2$ 的极限为两枚 $X$ 腿各接一个 $b$ 的指定权。场腿的两种编号消掉展开的 $2!$。平均掉记录后，乘 $Y_iY_j$ 时两枚 $Y$ 腿必相连，正给 $T(i,j,b)$。同点额外项不再乘 $Y_i^2$，两条指定路的平均就是 $A_i$。可直接在全维实配对中把一条路由 $X$ 改成 $Y$，得到此识别。有限图上有界坐标的级数和高斯尾使各极限可积。得 (1)。

## 与最优线性预测的差

记 $v_j=\sum_i w_i H_i(j,b)$，$D=\operatorname{diag}(\sigma_i^2)$。这里先取全报告。由旋转及反号，$E U=0$，$E U R_j=v_j$。正交投影给
$$
       E\widehat U^2
          =v^{\mathsf T}(K+D)^{-1}v+
           E\left[\widehat U-v^{\mathsf T}(K+D)^{-1}R\right]^2 .       \tag{2}
$$
只读部分报告时相应限制 $v$ 及主子阵。

有一个带正系数的分部。用一对必须互连的额外标签 $Z_i,Z_b$，约定[同原虚轴](../anisotropy/virtual.md#条件图和一对标签)。对于任意光滑有界测试 $\phi(R)$，假定导数有界，
$$
 \begin{aligned}
       E[\widehat U\phi(R)]&=\sum_{ij}w_i E[\mathcal H_{ij}(R)\partial_j\phi(R)],\\
       \mathcal H_{ij}(R)&= E[Z_i Z_b X_i X_j\mid R]\ge0,\qquad
                         E\mathcal H_{ij}=H_i(j,b).                  \tag{3}
 \end{aligned}
$$
事实上在 $Y,X$ 平面作全图共同转动，取 $\dot Y=X,\ \dot X=-Y$，对 $Z_i Z_b X_i\phi(R)$ 分部。指定的 $Z$ 路不动，原来各配对间的转动相消。也可先按此路提升各点的球面维数，直接对余下真自旋转动。左边的 $Z_i Z_b$ 在给定 $X$ 外全部坐标后等于空轴的条件二点。右侧的两枚 $X$ 腿在记录下仍在零场，故指定两路的均值非负。平均掉报告后两色各用一根实际空轴即为末式。特别 $w\ge0$ 时，右侧绝对值至多 $\sum_j v_j\|\partial_j\phi\|_\infty$。
