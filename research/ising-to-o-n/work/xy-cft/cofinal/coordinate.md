# 角势在固定矩阵坐标中的一阶逼近

**研究推导，待复核。** 对三维最近邻自由 XY 的全部伸缩不动磁聚点，构造一份连续伪距离 $\mathfrak d$ 和一列连续的**实数坐标**。各坐标取一份固定有限矩阵态的一个边缘的整数次幂迹。矩阵态由[规范的逐级矩阵读数](slot.md)构造，预先选出的检测区域、阶数、层数及各步处理规则对所有场相同。

## 结论

对任意 $\eta>0$，存在一份有限个上述坐标的实线性组合 $p_\eta$，同时满足
$$
 \boxed{\quad
   |[m(Q)-m(P)]-[p_\eta(Q)-p_\eta(P)]|
                                      \le\eta\,\mathfrak d(P,Q)
                \qquad\text{对任意两个不动场 }P,Q .
        \quad}                                                      \tag{1}
$$
特别 $\mathfrak d(P,Q)=0$ 时 $m(P)=m(Q)$，且 $m$ 关于 $\mathfrak d$ 为 Lipschitz。若一列场对的势差除以 $\mathfrak d$ 不趋零，则有**同一个**固定矩阵的同一个边缘和同一个幂次，其迹差除以 $\mathfrak d$ 也不趋零。各场上的输出仪器都由该场的内在物理结构决定，已不需要在计算差商时为各场另选近最优试验。

同时可取一份实际的中点一阶和，余项 $O(\mathfrak d^2)$。下文不要求 $\mathfrak d$ 区分所有场，不预设有限坐标有磁场矩的统一微分率。

## 连续伪距离

用[短臂表和精度](slope.md#表和容许试验)的相同 $c_\ell,a_\ell,\varepsilon_{\ell,n}$。对每个 $\ell$ 按[统一选取的级数 (3)](slot.md#固定读到哪一级)取三组输出矩阵槽，记其共同态为 $\rho_{\ell n}(P)$，总阶数记为 $d_{\ell n}$。取整数 $n\ge1$，将新增的矩阵槽固定地置于以前各自的槽之后。这些数据有如下性质。

* 分别在每张单独的输出槽上允许矩阵酉变化，所得轨道只由 $P$ 决定且连续。
* 同一场中，较早的联合矩阵态由遗忘新增的槽得到。用 $T_{\ell n}$ 表[新旧两个条件信息之差](slope.md#中点一阶式和二次余项)，在上述轨道上不变。
* $2m(P)=\sum_{\ell,n} c_\ell T_{\ell n}(\rho_{\ell n}(P))$。每个 $T_{\ell n}$ 有[四项小条件信息分解](tower.md#四个小量)，各项非负并且至多 $4\varepsilon_{\ell,n-1}$。

定义 $u_{\ell n}(P,Q)$ 为对应轨道间的最小 Bures 距离。这里对不同 $\ell,n$ 可以各选酉，因为对同一块内的新旧项，遗忘后仍只相差各自的表内酉。酉群紧且按等距作用，故 $u_{\ell n}$ 为连续伪距离。记
$$
        t=\varepsilon_{\ell,n-1},\qquad K=1+\log d_{\ell n}+\log_+(1/t),
        \qquad
     \mathfrak d(P,Q)=
          \sup_{\ell,n} t^{-1/3}\min\{\sqrt t,\sqrt K\,u_{\ell n}(P,Q)\}.
                                                                    \tag{2}
$$
每一项是伪距离，且至多 $t^{1/6}$，因此上确界也是伪距离并且是连续函数的一致极限。

按各块的最小 Bures 选取一对矩阵态，在 $\sqrt K u_{\ell n}<\sqrt t$ 时记中点一阶项为 $L_{\ell n}$，余下的块置它为零。[真实两场的中点估计 (2)](slope.md#中点一阶式和二次余项)中只须取 $H=1$，因为已无需靠 $H$ 约束阶数和位置。逐项得到
$$
 \begin{aligned}
       |L_{\ell n}|&\le C t^{5/6}\mathfrak d,\\
       |T_{\ell n}(\rho_{\ell n}(Q))
           -T_{\ell n}(\rho_{\ell n}(P))-L_{\ell n}|
                    &\le C t^{2/3}\mathfrak d^2 ,\\
      \boxed{\quad
         |T_{\ell n}(\rho_{\ell n}(Q))-T_{\ell n}(\rho_{\ell n}(P))|
                    \le C t^{5/6}\mathfrak d .
              \quad}                                               \tag{3}
 \end{aligned}
$$
最后一式对活动块用相同证明中的 $C u_{\ell n}\sqrt{t K}$，对其余块直接用 $C t$ 与 $\mathfrak d\ge t^{1/6}$。由于 $\sum|c_\ell|t^\theta<\infty$ 对每个 $\theta>1/2$ 成立，前两行给出
$$
      \left|2[m(Q)-m(P)]-\sum_{\ell,n}c_\ell L_{\ell n}\right|
                                      \le C\mathfrak d(P,Q)^2 .
$$
第三行给出 Lipschitz 估计，并允许对两场之差先舍去任意精度下的共同尾。

## 固定整数次幂迹

取各块内 $T_{\ell n}$ 所需的有限个边缘 $S$，定义
$$
               q_{\ell n S k}(P)=
                         \operatorname{Tr}[\rho_{\ell n}(P)_S^k],
                          \qquad k=1,2,\ldots .
$$
每一份是逐槽酉的不变量。也可在 $k$ 份独立副本上测量这些槽的循环置换的实部。下面的标量多项式给出显式逼近，
$$
        p_m(x)=\sum_{k=1}^m \frac{x(1-x)^k}{k},\qquad
        f(x)=-x\log x,\qquad 0\le x\le1 .
$$
有
$$
       \sup_{0\le y\le1}\left|
           \frac{d}{dy}[f(y^2)-p_m(y^2)]\right|\le C m^{-1/2}.
                                                                    \tag{4}
$$
确实第 $k$ 项导数是 $2y(1-y^2)^k/k-2y^3(1-y^2)^{k-1}$，上确界均为 $O(k^{-3/2})$，原级数在 $0<y\le1$ 求和到 $f(y^2)$，零点按连续取值。

在任一固定块令 $\rho,\sigma$ 为本节所用的对齐矩阵态。将两份 $S$ 边缘的本征值平方根按降序排列，得到向量 $x,y$。则
$$
        \|x-y\|_2\le d_{\rm B}(\rho_S,\sigma_S)\le u_{\ell n} .
$$
首式是矩阵奇异值迹不等式，$\operatorname{Tr}|\sqrt{\rho_S}\sqrt{\sigma_S}|\le x\cdot y$，也可在同一最优纯化上比较两份纯化矩阵的奇异值。

由 (4)，
$$
      \left|\operatorname{Tr}(f-p_m)(\rho_S)
                        -\operatorname{Tr}(f-p_m)(\sigma_S)\right|
             \le C\sqrt{d_{\ell n}/m}\ u_{\ell n}.
$$
对每一固定块，由 (2)
$$
          u_{\ell n}\le \max\{t^{1/3}/\sqrt K,\sqrt2\,t^{-1/6}\}
                                                   \mathfrak d .
$$
因此各坐标均为 $\mathfrak d$ 的 Lipschitz 函数，且固定块的每份矩阵熵都可以由有限次幂迹在此 Lipschitz 半范数下逼近。先按 (3) 第三行将尾的半范数截至 $\eta/2$，再在保留的有限张表中逐项使用 (4)，得到 (1)。

例如对 $P_i,Q_i\to P$，若所有固定的 $q_{\ell n S k}$ 差都为 $o(\mathfrak d(P_i,Q_i))$，则势差也为同一小量。更一般若 $d_i\downarrow0$ 满足 $\mathfrak d(P_i,Q_i)\le C d_i$，而各固定坐标的差商以 $d_i$ 作分母均收敛，则势的差商也收敛，等于先读各个 $p_\eta$ 的极限差商再送 $\eta$ 到零。这个量词还可用于一列平均差，要求 $\mathfrak d$ 的同一加权平均为 $O(d_i)$ 即可。尚须在实际的磁坐标上控制 (2) 或其平均，固定角势的纤维选择也未由本页处理。
