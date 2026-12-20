# 交错二值报告的格点 Ward 恒等式

在[交错二态规格](bit-dual.md)中，取任意三维零场最近邻 XY Gibbs 态 $\eta$，全对齐磁化为零，$\beta>0$。写 $s_i=(\cos\alpha_i,\sin\alpha_i)$，令 $a_i$ 在偶点为零、奇点为 $\pi/2$。给定自旋后独立读出
$$
  \ell_i(r\mid\alpha)
      =(1-\epsilon_i)\mathbf1_{\{r\cos(\alpha-a_i)>0\}}+\epsilon_i/2,
      \qquad r=\pm1,\qquad 0\le\epsilon_i\le10^{-10} .
$$
端点任取概率版本。记报告律为 $\lambda$，给定整份报告 $y$ 后的自旋核为 $P_y$，翻转第 $i$ 点报告写作 $y^i$。

以下得到二态上的局部角流、两个互为伴随的单点翻转算子以及角流的能量估计。这里只涉及内部旋转群，未涉及空间应力张量的缩放极限。

## 角流与翻转率

定义
$$
 \omega_i(\alpha)=\exp\Big(\beta\sum_{j\sim i}\cos(\alpha-\alpha_j)\Big),
 \qquad Z_i(r)=\int\ell_i(r\mid\alpha)\omega_i(\alpha)\frac{d\alpha}{2\pi}.
$$
报告 $y_i$ 对应半圆的两个出口为
$\alpha_i^\pm=a_i+(1-y_i)\pi/2\pm\pi/2$。设
$$
 c_i^\pm(y)=\frac{1-\epsilon_i}{2\pi}
        P_y\left[\frac{\omega_i(\alpha_i^\pm)}{Z_i(y_i)}\right],
 \qquad j_{ij}=\beta\sin(\alpha_j-\alpha_i),\qquad J_{ij}(y)=P_y j_{ij}.
$$
两率均有一致正下界和有限上界。它们和 $J_{ij}$ 对距离 $R$ 外报告的变动均只有 $O(0.996^R)$ 的变差，由[后验混合](bit.md#从单边估计到任意边界)。逐报告有
$$
 \boxed{\qquad D_i(y):=\sum_{j\sim i} J_{ij}(y)=c_i^+(y)-c_i^-(y).
                      \qquad}                                       \tag{1}
$$
确实 $\partial_\alpha\log\omega_i$ 是该点的角流散度。在单点条件期望里对 $\partial_\alpha\omega_i$ 积分，均匀误报部分给零，报告半圆给两端差。

对任意有界可测 $F$，
$$
            \lambda(c_i^+ F(y^i))=\lambda(c_i^- F(y)).
$$
给定其余自旋和其余报告，$y_i$ 的权为 $Z_i(y_i)$，恰消去分母。一次翻转互换正负两出口即得。于是对有限支撑实函数 $\phi$，
$$
 \boxed{\quad
 \lambda\left[\sum_i\phi_i c_i^+(y)(F(y^i)-F(y))\right]
       =-\lambda\left[F\sum_{\{i,j\}}(\phi_i-\phi_j)J_{ij}\right].
 \quad}                                                             \tag{2}
$$
边取任一方向且只计一次。换负出口时右侧变号。特别地，若 $F$ 不读报告 $i$，则 $\lambda(FD_i)=0$。

在柱函数上令 $L_\pm F=\sum_i c_i^\pm(y)(F(y^i)-F(y))$。有
$$
                \lambda L_\pm F=0,\qquad
                \lambda(G L_+ F)=\lambda(F L_- G).                  \tag{3}
$$
事实上保持原先决定是否误报的随机量和公平替代值不变，把全部角度同时增加 $t>0$。对原报告给定为 $y$ 的自旋，在 $i$ 读出新报告的翻转概率为 $t c_i^+(y)+O(t^2)$，这是原精确读数部分在正出口前长 $t$ 的弧上的质量。任意固定两点同时翻转的概率为 $O(t^2)$，用两点的条件密度上界即可。所以 $\lambda L_+F$ 等于旋转后 $F$ 的期望的右导数。[任意原 Gibbs 态的旋转不变性](../../lee/phase/exterior.md#对-gibbs-态的推论)给出第一式，负方向同理。第二式由逐点互换出口和第一式用于 $FG$ 即得，求和只需取支撑并集。这里只取了无穷小旋转，有限角旋转后重新读数的转移核未被当作半群。

## 二阶响应

给有限支撑的实反对称边表 $b_{ij}$，写 $T_b=\sum_{\{i,j\}} b_{ij}j_{ij}$，$\widehat T_b=P_y T_b$，$\|b\|_2^2=\sum_{\{i,j\}}b_{ij}^2$。把每条边的指数改为 $\beta\cos(\alpha_i-\alpha_j+t b_{ij})$，改变量之和记作 $V_t$。定义 $A_y(t)=\log P_y[e^{V_t}]$，则
$$
        A_y'(0)=\widehat T_b,\qquad
        A_y''(0)=-\beta\sum_{\{i,j\}}b_{ij}^2 P_y(s_i\cdot s_j)
                           +\operatorname{Var}_{P_y}T_b .              \tag{4}
$$
都是有限个有界读数，直接微分即可。第二项的边矩阵有一致指数衰减，由[条件协方差估计 (6)](bit.md#从单边估计到任意边界)。因而其算子范数一致有界。

此项还有逐报告的强制下界。记
$$
       d=e^{-12\beta}(1-10^{-10})(1/2-4/\pi^2)>0 .
$$
给定其余角，单点条件自旋的协方差矩阵至少为 $d I$。这是因为密度支配报告半圆均匀律乘 $e^{-12\beta}(1-\epsilon_i/2)$，而半圆的协方差最小特征值是 $1/2-4/\pi^2$。先给定奇点，偶点条件独立，各点在 $T_b$ 中是只差旋转的线性读数，系数长度为 $\beta|\sum_{j\sim i} b_{ij}s_j|$。再把每个系数的平方按给定偶点的条件律积分，此时奇点条件独立，使用其协方差的迹。故
$$
        \boxed{\qquad
        \operatorname{Var}_{P_y}T_b
          \ge d\beta^2\sum_{i\ {\rm 偶}}P_y\left|\sum_{j\sim i} b_{ij}s_j\right|^2
          \ge 2d^2\beta^2\|b\|_2^2 .
        \qquad}                                                      \tag{5}
$$

取 $b=\nabla\phi$ 即 $b_{ij}=\phi_i-\phi_j$，$\phi$ 有限支撑。由在原 Gibbs 条件更新中作角变量平移，$\lambda(e^{A_y(t)})=\eta(e^{V_t})=1$。因此
$$
 \begin{aligned}
 &\lambda\widehat T_b=0,\qquad
   \operatorname{Var}_\lambda\widehat T_b
       =\beta\sum_{\{i,j\}} b_{ij}^2\,\eta(s_i\cdot s_j)
                    -\lambda(\operatorname{Var}_{P_y}T_b) ,\\
 &\log\lambda(e^{t\widehat T_b})\le\log\eta(e^{t T_b})
                        \le\tfrac12\beta t^2\|b\|_2^2 .               \tag{6}
 \end{aligned}
$$
第一行用两阶导数。第二行用 Jensen 和 $V_t\ge t T_b-\beta t^2\|b\|_2^2/2$。所以只读二值报告至少丢失 (5) 的角流方差，且丢失的部分来自一个指数衰减的边矩阵。
