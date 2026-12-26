# 距一张完整旧表有缝的长消矩表

**研究推导，待复核。** 三维零场自由 XY 取 $\beta_\chi$ 下的 W。以下是[弱报告的局部二次扣除](polymer.md)带一侧任意旧资料的版本。没有按外部的角型取最坏值，也不要求标准柱曲率、单盒恢复或先前报告的精度上界。

## 结论

取[消矩表](polymer.md#表和结论) $X_i$，参数 $L\ge2$，$n$ 个位置。平行差的阶数改取任意固定 $K\ge8$，其它几何和有界性条件相同。关于某个坐标平面 $\vartheta$，所有支撑在前侧，距面至少 $R\ge1$。给出后侧的旧资料 $V$，只要求对前侧有界局部磁读数 $F$，
$$
                         E|E[F\mid V]|^2
                                   \le E[F\,\vartheta F] .          \tag{1}
$$
只对所用有限乘积及其平移需要此式。实读数即可。整半空间磁场和任意私有加工均可，见[一侧投影](../separated/plane.md#连续预测与反射向量)。令
$$
           Y=\sqrt\lambda X+N,\qquad
           C=E XX^{\mathsf T},\qquad
           \Gamma_\lambda=\mathcal N(0,I+\lambda C),
                          \qquad 0<\lambda\le1 ,
$$
$N$ 为独立的新标准高斯。则有 $c>0$ 及 $B<\infty$ 使得
$$
      \boxed{\qquad
          D_{\rm KL}(\mathcal L(V,Y)\Vert
                              \mathcal L(V)\otimes\Gamma_\lambda)
                   \le C_* L^B n
                            (\lambda^{2+c}+\lambda R^{-2K}) .
            \qquad}                                                 \tag{2}
$$
两项分别控制非高斯余量和靠近旧面时保留的先验预测。$C_*,B,c$ 只依赖固定阶数和固定模型。$B$ 在中间估计中可增大。

## 两份旧后验的指数式

记 $\Lambda$ 为保留 $V$ 并从给定 $V$ 的旧后验独立抽两份的律，$Q$ 为保留 $V$ 并从给定 $V,Y$ 的新后验独立抽两份再忘掉 $Y$ 的律。令 $\mathcal I=D_{\rm KL}(Q\Vert\Lambda)$，$M$ 为给定 $V,Y$ 的条件平均。

先记录一个可重复使用的估计。若 $F_i$ 是 $m$ 个相同形式的 $K$ 阶差，允许差内的读数是至多两张等时面上的有界乘子的乘积，位置、系数及乘子上界都改为 $A\ge2$，距旧面至少 $R/2$，则
$$
          \sum_{i=1}^m E|M F_i|^2
                \le C_* A^B
                    \big(\sqrt{m\mathcal I}+m R^{-2K}\big).         \tag{3}
$$
事实上对非负且充分小的 $z\le c_* A^{-B}$，
$$
    \log E_\Lambda e^{z\sum_i F_i F_i'}
               \le C_* A^B m(z^2+z R^{-2K}) .
$$
按[旧报告下的三维位置表 (4)](swell.md#同一侧的三维位置表)展开，先对同序的两份乘积用 (1)，右边为同一原场上的乘积和镜像。以消矩的方向作欧氏时间；因 $\vartheta$ 是坐标反射，镜像的等时面和位移轴仍相同，允许法向反转。每个标签和镜像的最近距离至少为原表邻距与 $R$ 的最小值，故按[整个乘积的同步移动](polymer.md#先验和真实后验中的两种估计)得每标签
$$
        C_* A^B\left(R^{-2K}+\sum_{j\ne i}
                           (1+|x_i-x_j|)^{-2K}\right),
$$
求和在当前带重复的标号串内。$R\lesssim_K A$ 时可直接放大常数，不用复圆。其余按同一有向图求和，局部重数只进 $A$ 的固定幂。由熵变分式取 $z$ 为 $\sqrt{\mathcal I/m}$ 与门槛的较小值，得 (3)。达到门槛时也可直接用 $F_i$ 的上确界。

现在[两份后验](posterior.md#两类观测)给 $\mathcal I\le\lambda\sum_i E|M X_i|^2$，因为先给 $V$ 仍可在未中心化信号上用同一上界。于是
$$
   \sum_i E|M X_i|^2\le C_* L^B n(\lambda+R^{-2K}),\qquad
              \mathcal I\le C_* L^B n(\lambda^2+\lambda R^{-2K}).
                                                                    \tag{4}
$$

## 近对的实际预测

以 $r\ge C_K L$ 为近对半径，写 $i\sim j$ 当 $|x_i-x_j|\le r$，包括自身。某个固定 $\delta>0$ 满足
$$
 \sum_{i\sim j} E|M(X_i X_j)-C_{ij}|^2
                 \le C_* r^B n(\lambda^\delta+R^{-\delta}).          \tag{5}
$$
沿用[近对的长移估计 (4)](polymer.md#先验和真实后验中的两种估计)。对 $X_i X_j-C_{ij}$ 用平行于消矩方向 $e$ 的 $[0,T]$ 平均 $P_T$，若 $e$ 正交于旧面就选向远离旧面的一侧平移。$1-(1-P_T)^K$ 的部分用无场先验二阶矩，上盖为 $C_*r^B/T$ 每对。$(1-P_T)^K$ 的部分按 (3) 取 $A=C_*(rT)^B$，共有至多 $C_*r^B n$ 个近对。用 (4) 后，总上盖除以 $n$ 至多
$$
            C_*r^B\big[T^{-1}+T^B(\sqrt\lambda+R^{-2K})\big].
$$
取 $T=2+(\sqrt\lambda+R^{-2K})^{-a}$，$a>0$ 充分小即得 (5)。只要求后侧资料对于各个有限位置表满足 (1)，不需要 $V$ 在切向上平移不变。

## 带旧面的二次扣除

按[同协方差换权 (5)–(7)](polymer.md#在同协方差高斯上换权)，将密度 $f$ 换成给定 $V$ 后的报告密度，参考仍为同一个**无条件**的 $\Gamma_\lambda$。在保留 $V$ 的联合律上用一次 Jensen。右端的实际期望改用 $Q$，独立先验期望改用 $\Lambda$。此时 $X,X'$ 在 $Q$ 下单份边缘仍是原先验，交叉项仍非负。用 (5) 估近对，所取函数 $B_0$ 仍为该文的原式，得到
$$
              E_Q B_0\le
                    C_* r^B n\lambda^2(\lambda^\delta+R^{-\delta})
$$
其中缩小了 $\delta$。记 $U_i=X_i X_i'$。在另一项只须证
$$
 \log E_\Lambda
       \exp\left(\lambda\sum_i U_i
                  -\tfrac{\lambda^2}2\sum_{i\sim j}U_i U_j\right)
 \le C_* n\left[
    L^B \lambda R^{-2K}+ L^B r^{3-K}\lambda^2+r^B\lambda^3\right]
                                                                    \tag{6}
$$
当 $\lambda r^B\le c_*$。为此展开[一次点和块](polymer.md#只留下孤立一次项和至少三次的项)。这些相消在代数系数上进行，未用独立性。每项都是两份相同单项式的乘积，系数可有正负号。收集近对相消以后再取绝对系数，按 (1) 对每个单项式使用同场镜像。对各枚一次点和它的镜像同时作 $K$ 阶差，不移动块中的读数。除去 $C_*L^B\lambda$，每个一次点只付
$$
                   R^{-2K}+\sum_j W_{ij},\qquad
             W_{ij}=\mathbf1_{\{|x_i-x_j|>r\}}|x_i-x_j|^{-K},
$$
$j$ 跑过支撑里其余各点。因为在原表中这枚点的邻距大于 $r$，另一半表距它至少 $R$，可先取得两面相同的邻距幂 $2K$，在 $W$ 上放宽成 $K$。当 $R$ 不大于 $C_K L$ 时一次点直接用上确界，放入 $L^B R^{-2K}$。若单项式包含相同位置的幂，只把这些块读数作为固定等时乘子，按其重数支付，无需分别取得它们的位移差。

对有箭头的点按[树和圈](polymer.md#一次点的树和圈)求和，额外允许一个分量终止在付 $R^{-2K}$ 而不画箭头的点。每个这样的分量恰有一个终点，其余均组成汇入它的树，树的总因子同样至多为二。故新增对数费用至多 $C_* n L^B\lambda R^{-2K}$，得到 (6)。

最后取 $r=C_K L\lambda^{-\eta}$。先固定所有上述次数，再使 $\eta>0$ 足够小。若 $R\ge\lambda^{-1/(4K)}$，则 $r^B R^{-\delta}\le C_* L^B\lambda^{\delta/(4K)-B\eta}$，可留正幂。若 $R<\lambda^{-1/(4K)}$，则 $\lambda R^{-2K}\ge\lambda^{3/2}$，可吸收 $r^B\lambda^2R^{-\delta}$ 的 $\lambda$ 费用。其余按[近对半径选择](polymer.md#选半径)，超出 $\lambda r^B$ 门槛时直接按给定信号的相对熵上盖。于是有 (2)。

## 终端强度的预测

在同一份实际报告上，有
$$
  \boxed{\quad
     E\|M X-\sqrt\lambda C(I+\lambda C)^{-1}Y\|^2
                \le C_* L^B n(\lambda^{1+c}+R^{-2K}).
           \quad}                                                   \tag{7}
$$
第二项为完全忽略 $V$ 的最佳线性预测。用布朗运动 $W_t$，在 $0<t\le2\lambda$ 给 $Z_t=tX+W_t$。令 $M_t$ 给出截至 $t$ 的报告及 $V$，$D_t=M_t X-C(I+tC)^{-1}Z_t$。按[真实预测和高斯预测之差 (3)](../ports/matched.md#真实预测和高斯预测的差)，
$$
            \tfrac12\int_0^{2\lambda}E\|D_t\|^2\,dt
          = D_{\rm KL}(\mathcal L(V,Z_{2\lambda}/\sqrt{2\lambda})
                       \Vert\mathcal L(V)\otimes\Gamma_{2\lambda}).
$$
这里只用有限维高斯的创新公式。对 $\lambda\le t\le2\lambda$，
$$
        M_\lambda D_t=(I+\lambda C)(I+t C)^{-1} D_\lambda .
$$
确实 $M_\lambda Z_t=Z_\lambda+(t-\lambda)M_\lambda X$。右端矩阵最小特征值至少 $1/2$，故该段积分至少为 $\lambda E\|D_\lambda\|^2/4$。用 (2) 得 (7)，当 $2\lambda>1$ 直接以固定矩上盖。该推导没有用真实后验协方差逐样本小于同协方差高斯的协方差。
