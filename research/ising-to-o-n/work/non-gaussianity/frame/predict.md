# 宽纪录上真面余张量的条件二阶矩

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限整数 $N\ge3$。先在偶周期磁化率端点取原温度周期热力学极限。假设 W 和[磁链](../tensor/apply.md#结论)的 $3/2<\rho<2$ 宽二荷纪录，取[混色的分离极限](../duplicate/mixed.md)。本页将[真面根闭迹 (2)、(4)](../positive/gain.md#结论)从可积纪录推到这些宽纪录。没有在实空间把未预测的余张量当成随机分布。

## 结论

对任意坐标真面取第一坐标为零，反射记作 $\theta$。$x,y$ 在严格正侧，格点取各自的近似。使用零面条件期望 $\Pi_0$，令
$$
 \begin{aligned}
      m_R(x)&=\Pi_0\left(\sqrt{2/g_R}\,s_{[Rx]}\right),\\
      D_R^0(x)&=b_R^{-1}\Pi_0(s_{[Rx]}s_{[Rx]}^\top-I/N),\\
      \Theta_R(x)&=D_R^0(x)-
                   \tfrac\alpha2\big(m_R(x)m_R(x)^\top\big)_0 ,
 \end{aligned}
$$
下标零表示去迹。$m$ 含所有所用点及正侧磁窗的预测极限，是协方差 $G(x-\theta y)$ 的向量高斯过程，各轴独立。任一共同聚点 $(\Theta,m)$ 上，任意实对称无迹矩阵 $T,U$ 均有
$$
 \boxed{\begin{aligned}
             \mathbb E[T:\Theta(x)\mid m]&=0 ,\\
    \mathbb E[(T:\Theta(x))(U:\Theta(y))\mid m]
         &=\frac{\operatorname{tr}(TU)}4
               \left[K(x-\theta y)-2\alpha^2 G(x-\theta y)^2\right].
 \end{aligned}}                                                      \tag{1}
$$
这里允许 $x=y$。各变量有全部固定阶的一致矩界。

取 $h=G(x-\theta x)$，$k=K(x-\theta x)-2\alpha^2 h^2$。设 $P_R$ 是 $[Rx]$ 处的普通根闭迹触及零面的概率，按[同一反射图](../positive/gain.md#正交补上的最大特征值)取。则
$$
      \boxed{\quad
         \limsup_R\limsup_{\rm vol} P_R/b_R
                           \le \tfrac N2\alpha h-c\,k^{3/2}.
             \quad}                                                \tag{2}
$$
$c>0$ 可依赖 $N,\rho$、纪录常数及 $x$ 到真面的距离。

## 先在第二面作预测

各点与零面之间再选一张真面 $s>0$。把 (1) 中的 $\Theta_R$ 定义改用 $\Pi_s$，记为 $\Theta_R^s$。在每一面上，二荷预测的各阶界由[宽纪录预测](layer.md)给出。点磁预测可用[整层磁矩 (1)](../../../../phase-diagram/work/targetclock/projection.md#格上估计)和[磁盒单位](../twoplane/regular.md)的 $R^{-3}X_R\lesssim g_R$。点磁预测的联合高斯性及在任一侧用内部光滑窗逼近，按[点预测](../positive/gain.md#一点的两种预测)用跨面二点即可。二阶逼近由高矩插值给出任意固定阶逼近。

对上述位置和矩阵取有限实线性组合
$$
               Y_R=\sum_j T_j:\Theta_R^s(x_j),\qquad
                    Y_R^0=\sum_j T_j:\Theta_R(x_j).
$$
有 $\Pi_0 Y_R-Y_R^0\to0$ 于任意固定阶。一次二荷预测用塔式。对二次型，先改为固定光滑磁窗，按[有序平面增量](../positive/mirror.md#有序平面之间的增量)，给定零面时到 $s$ 的增量在极限有确定的标量色协方差且均值为零。去迹后增量两次的项抵消，再换回点预测。

## 所需的反射内积

对 $f,g$ 严格支在 $(0,s)$ 内，用[两面之间的记号](strip.md#命题)，下式按每个固定系数成立，
$$
 \begin{aligned}
 &\mathbb E\{\Pi_0[(Y_R+a) E_{f,R}(z)]\
                         \Pi_0[(Y_R+a) E_{g,R}(w)]\}\\
 &\qquad\longrightarrow
      (a^2+\mathcal K)\exp\{zw B(f,g)\},\\
 &\mathcal K=\sum_{j,l}\frac{\operatorname{tr}(T_jT_l)}4
          [K(x_j-\theta x_l)-2\alpha^2G(x_j-\theta x_l)^2],
 \end{aligned}                                                       \tag{3}
$$
$a$ 为任意实常数。给定零面，两边条件独立，故左边就是将第二个括号放在镜射侧的原图矩。

具体地，以 $X_R(\eta)$ 记全色磁窗。给正侧 $m^s_R(x_j)$ 先取逼近窗 $\eta_{j,\delta}$，支在 $s$ 面以远的 $x_j$ 小邻域。按[真面条件高斯 (2)](../positive/mirror.md#给定截至一张平面的真自旋)，固定 $\delta$ 后
$$
    \left(\Pi_s X_R(\eta_{j,\delta})
                [\Pi_s X_R(\eta_{j,\delta})]^\top\right)_0
       = \Pi_s\big(X_R(\eta_{j,\delta})
                      X_R(\eta_{j,\delta})^\top\big)_0+o_{L^p}(1)
$$
对每个固定 $p$ 成立。因此 (3) 的每个固定系数可在先格距、后送 $\delta\downarrow0$ 的意义下给 $Y_R$ 代入
$$
    \Pi_s\sum_j
       \left[b_R^{-1}s_{[Rx_j]}^\top T_j s_{[Rx_j]}-
                \tfrac\alpha2 X_R(\eta_{j,\delta})^\top
                                      T_j X_R(\eta_{j,\delta})\right].
$$
由整层条件独立，撤掉 $\Pi_s$ 和另一侧相应的条件期望。每一项至多有两枚真二荷，且若都有必在反射两侧，距离有正底。其余全是磁窗。

取格距极限可用[分离磁链](../duplicate/mixed.md)和[普通磁窗去碰撞](../offdiagonal/window.md)。这里也可直接对每份磁窗表先删去两普通端靠近的项。对支撑在带内的普通端，删去时的费用由带两侧 $Y_R$ 的有界高矩、Cauchy 和被删部分在原磁矩中的小量给出。对新增的平滑平方窗，固定 $\delta$ 后在 $\Pi_s$ 以内只需普通磁矩去碰撞，同样适用于另一侧。也可将两个平方因子从开始就取在 $x_j$ 附近两座互离的小球，条件高斯及跨面二点给出同一个逼近。

在所得矩中送 $\delta\downarrow0$。每一项含磁腿的连通式恰为磁高斯与二次型的连通式。小窗对自己内部的磁缩并因无迹而消失，其它缩并间距有正底。于是相减只剩纯二荷二点减去磁平方二点。纯项给 $\operatorname{tr}(T_jT_l)K/4$，磁平方项给 $\alpha^2\operatorname{tr}(T_jT_l)G^2/2$。单个余项均值为零。磁窗之间的跨面缩并给指数。得 (3)。

现在对 $Y_R+a$ 用[带内磁创新 (4)](strip.md#回到平方)。由 $a$ 的一次系数和常数项，及 $T_j$ 表的极化，得给定全部带内预测以后的 (1)。这些预测在高斯空间内的闭线性张成已包含所有正侧预测，包括点预测。确实[两端逼近 (5)](strip.md#两端预测的联合逼近)已给单端稠密性。故 (1) 对所述 $m$ 成立。

实际还可保留真带内的全部磁窗。在任意联合极限中，给定零面预测之后，带内磁窗减预测的高斯向量与 $\Theta$ 独立，因为[真面条件律](../positive/mirror.md#给定截至一张平面的真自旋)允许有界零面测试。另有对 $Y_R$ 乘磁窗后再预测的[平方误差结论 (3)](strip.md#命题)。并未推论 $\Theta$ 的全部条件分布与 $m$ 无关。

## 触面概率

用[正交补压缩](../positive/gain.md#正交补上的最大特征值)，设 $e=m(x)/|m(x)|$，$Z$ 为 $\Theta(x)$ 在 $e^\perp$ 上压缩再去迹。该处的有限图实协方差比较和固定 $R$ 的热力学极限均无需可积纪录。(1) 给
$$
        \mathbb E\|Z\|_{\rm HS}^2
               =\frac{k}4\left(\frac{N(N-1)}2-1\right).
$$
四阶矩由 (1) 以前的预测估计有界。因此平均最大特征值在只取平均迹的估计上至少增加 $c k^{3/2}$，即得 (2)。

特别在整核饱和 $K=4\alpha^2 G^2$ 时，固定真面与根的距离有 $k=2\alpha^2 h^2>0$。[半空间三点](half.md#根闭迹触面)的第一行于是可减一项严格正数。这仍只改善根闭迹的上界，尚未给出三点的相反估计。
