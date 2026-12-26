# 整个真半空间与面、体磁报告的无柱曲率界

**原格定理，研究推导待复核。** 三维最近邻自由 XY 取 $\beta_\chi$。使用[正下密度纪录](prefix.md)的 $\mathcal R,a_R,\theta,\delta$，$R\in\mathcal R$。另一个版本是在[非零磁场全格距极限](../normalization.md)下取全部充分大 $R$，改用[增长精度界](fisher.md)的 $a_R,\theta,\delta$。两种版本均不需要标准柱曲率假设。只在全格自由态使用真半空间反射。

## 结论

取 $V$ 为一张格点坐标面及其过去侧的全部真自旋。记镜像为 $\vartheta$。在未来侧取非负位置表 $f$，总质量至多一，支撑直径 $O(R)$，距镜面至少 $cR$。沿用[原格报告 (6)](prefix.md#增长精度与磁张量)的两种表。$d=3$ 时 $f_i\lesssim R^{-3}$，$d=2$ 时 $f_i\lesssim R^{-2}$ 且支在固定多张坐标平面。写
$$
       S_i=\sqrt{f_i}s_i/a_R,\qquad
       \mathcal Y_t=\sqrt{t} S+Z,\qquad
       L(t)=t+t^{1/\delta}\qquad (t\ge0).
$$
每点有独立的标准二维高斯噪声。$J$ 同时旋转所有观测，保持 $V$ 不变。则
$$
      \boxed{\qquad
          I(\mathcal Y_t:V)+I_J(\mathcal Y_t,V)
                         \le C L(t).
           \qquad}                                                 \tag{1}
$$
$C$ 可依赖间距比例、表的上界常数和层数，但与 $R,t$ 无关。与[一般远端](fisher.md#同一精度费用用于面和体)相比，整张面上仍允许平方泡图发散，角信息右端已没有一臂和固定端曲率。

在 $d=3$ 时以 $\gamma$ 为纯噪声，记
$$
  F_t(V,y)=\frac{dP(\mathcal Y_t\in dy\mid V)}{d\gamma(dy)},\qquad
  p_t=E_V F_t,\qquad D_t=F_t/p_t .
$$
对任意固定 $q\ge2,s>0$ 有
$$
 \boxed{\begin{aligned}
     E_V\|F_t(V,\cdot)\|_{L^q(\gamma)}^2
         &\le e^{C_q L(t)},\\
     E_{\rm prod}D_t^2&\le e^{C L(t)},\qquad
     E_{\rm prod}D_t^{-s}\le e^{C_s L(t)} .
 \end{aligned}}                                                    \tag{2}
$$
这里 $\rm prod$ 用 $V,\mathcal Y_t$ 的两个**真实边缘**。这是[真半空间的正负密度矩](../pressure/halfspace.md#结论)在上述半径上的加强。式 (1) 和 (2) 的密度矩都可以先对 $V$ 作独立后处理。

## 条件抽样只加一组镜像边

记 $\lambda_i=t f_i/a_R^2$，$\Lambda$ 为相应对角阵。给定 $V$ 后独立抽取 $S,S'$。由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)及对称性，
$$
       B(x):=\log E_V E[e^{xt S\cdot S'}\mid V]
          =\log E\exp\!\left(x\sum_i \lambda_i s_i\cdot s_{\vartheta i}\right).
                                                                    \tag{3}
$$
右端是原图从零开始加新普通边的增压。先在关于镜面对称的有限自由盒内处理右端。令 $H$ 在表及其镜像上为 $L_0 a_R U\lambda_i$，其余点为零，其中
$$
                  U=1+t^{\theta/\delta}.
$$
按[面、体正场 (1)](prefix.md#结论)及正场次可加，
$$
            m_i(H)\le C a_R(1+L_0^{\theta/(1-\theta)})U .
$$
确实每一侧只须用固定多个边长 $R$ 的整窗覆盖，且 $(tU)^{\theta/(1-\theta)}\le U$。全格距版本直接用[稀疏表上界](../arm/spread.md#结论)。

以 $\widetilde\Lambda=\operatorname{diag}(\Lambda,\Lambda)$ 读两侧，置
$$
       C_0=\sqrt{\widetilde\Lambda}K_H\sqrt{\widetilde\Lambda}
            =\begin{pmatrix}A&Q\\ Q&A\end{pmatrix},
       \qquad N=\sum_i\lambda_i m_i(H)^2
$$
其中 $N$ 只求一侧。由 Ward 行和选 $L_0$ 为充分大的定数，就有
$$
   \|C_0\|\le1/6,\qquad N+\operatorname{Tr} A^4\le C L(t),\qquad
         Q\succeq0,\quad\operatorname{Tr}Q\le C t .                 \tag{4}
$$
四步迹用[最长边求和](fisher.md#四步迹只在最长边上支付距离)和[原格幂界 (4)](prefix.md#每枚可选半径的统一折扣)。$Q$ 的正性由反射正性，因为补场在两侧对称。迹上每一对点距离至少 $2cR$，撤场再增边至全格，给 $K_H(i,\vartheta i)\le C a_R^2$。

## 一次交叉读数

令 $P$ 交换两个块。给定 $0\le x\le3$，将镜像边加到 $x\lambda_i$。这两侧在加边前已经相连，仍可对原图与新增的边单独使用[普通边导数 (2)](../../large-charge/derivative.md)。先把 (3) 导数中的点积按 Ginibre 增场至 $H$。按[竖边的微分比较](rung.md#竖边的三个估计)，上界中两侧磁化的加权乘积和至多 $4N$，两侧横向核的加权矩阵逐项至多为
$$
                  \mathcal R_x(C_0)=(I-x C_0 P)^{-1}C_0 .
$$
同样有纵向连通项不超过横向项。取 $D_0=\operatorname{diag}(A,A)$，由 (4) 和预解式，
$$
 \begin{aligned}
    \mathcal R_x(C_0)-\mathcal R_x(D_0)
              &=(I-x C_0 P)^{-1}(C_0-D_0)(I-x P D_0)^{-1},\\
    \|\mathcal R_x(C_0)-\mathcal R_x(D_0)\|_1
              &\le 8\operatorname{Tr}Q\le C t .
 \end{aligned}
$$
这里 $\|\cdot\|_1$ 表迹范数。故取右上交叉块的迹，
$$
 B'(x)\le4N+ C t
       +2x\operatorname{Tr}A^2+C x^3\operatorname{Tr}A^4 .
$$
先积分再送自由穷竭，$H$ 的支撑有限，$A$ 取到同一全格读数。于是
$$
       B(x)\le x^2\operatorname{Tr}A^2+C x L(t)
                           \qquad (0\le x\le3).                    \tag{5}
$$

用 $\mathcal A=A\otimes I_2$ 作高斯匹配。撤去 $H$ 的单色核 $G$ 就是未给条件的核，且 $0\le G-K_H\le m(H)m(H)^{\mathsf T}/2$ 逐项成立。于是[给定远端的两项迹](rung.md#给定远端真角的报告)仍适用。对条件重叠的对数先按 $V$ 平均，由 Jensen 至多为 (3)，所以用 (5) 后二次迹正好抵消。照该文的后验双抽样与匹配旋转估计得到 (1)。

## 体积的条件密度

$d=3$ 时 $\operatorname{Tr} A^2\lesssim t^2$，只需在[位置幂界](prefix.md#每枚可选半径的统一折扣)取 $2p<3$。因 $2\delta<1$，有 $t^2\lesssim L(t)$。高斯积分给
$$
             E_V\int F_t(V,y)^2d\gamma(y)= e^{B(1)}
                                           \le e^{C L(t)} .
$$
对每个固定 $V$，从 $F_{u}$ 到 $F_t$ 是相关系数 $\sqrt{t/u}$ 的高斯半群。取 $u=(q-1)t$，超收缩给 (2) 第一行。对 $s>0$ 取 $r=(1+s)/(2+s)$ 和 $u=(1+s)(2+s)t$，由[反超收缩和插值](../pressure/halfspace.md#一条件于原始过去的幂矩)，
$$
        \int F_t^{-s}d\gamma
                \le\left(\int F_{u}^2d\gamma\right)^{s(1-r)/r}.
$$
指数小于一，平均后得到 $e^{C_s L(t)}$。由 Jensen，$p_t$ 在 $\gamma$ 下的全部固定正负矩亦有同形式上界。在每个 $V$ 上用
$$
     \int F_t^2/p_t\,d\gamma
                \le\|F_t\|_{L^4(\gamma)}^2
                                   \left(\int p_t^{-2}d\gamma\right)^{1/2},
$$
再平均即得真实乘积下的二阶界。对 $F_t^{-s}p_t^{1+s}$ 在 $V$ 与 $\gamma$ 下用 Cauchy 给负矩。$t=0$ 时各密度恒为一。
