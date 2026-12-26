# 先加磁报告再撤噪声时的真实线性预测迹

**原格定理，研究推导待复核。** 取[真实单层](additive.md)的三维最近邻 $\beta_\chi$ 零场自由 XY。仍用 $D_R,V,A_R,B_R,a_R^2=X_R/R^3$。以下定量估计适用于所有正整数 $R$。在 $D_R$ 取报告
$$
      Y_i=\frac{\sqrt t}{R a_R}z_i+Z_i^1+\mathrm i Z_i^2 ,
$$
各噪声为独立标准实高斯。给定 $V$ 的条件期望限制于报告的复线性组合，记其平方奇异值为 $\mu_k(t,R)$，按重数递减排列。在 $t=\infty$ 时取全部真实的一荷单点和，$\mu_k(\infty,R)=\mu_{1,k}(R)$。换言之，有限 $t$ 和无噪情形的 Rayleigh 商分别为
$$
 \frac{f^* B_R f}{f^* A_R f+ 2t^{-1}R^2a_R^2\|f\|_{\ell^2}^2},
                   \qquad
 \frac{f^* B_R f}{f^* A_R f}.
$$
分子相同，因独立噪声在给定 $V$ 后的均值为零。

## 结论

对 $t\ge1$，
$$
  \boxed{\begin{aligned}
    0\le\mu_k(\infty,R)-\mu_k(t,R)&\le C t^{-1/3},\\
      \sum_k[\mu_k(\infty,R)-\mu_k(t,R)]
                  &\le C t^{-1/3}\log^2(2+t).
  \end{aligned}}                                                    \tag{1}
$$
特别，把[逐点函数之和](additive.md#结论)的真单层预测迹减去报告的两个实分量线性预测迹，差非负且至多
$$
                     C t^{-1/3}\log^2(2+t)+C R^{-\eta}.
$$
第二项也允许对角权乘任一固定指数权，常数改变。没有把报告后所有非线性函数的预测迹放在被减项中。

## 系数表的平滑

记 $D=[0,1]^2$，$0<r<1/8$。构造一个线性映射 $f\mapsto f'$，输入输出都支在同一个 $D_R$。若 $f^*A_R f\le1$，则
$$
 \boxed{\begin{aligned}
        (f')^*A_R f'&\le1+C r,\\
        R^2 a_R^2\|f'\|_{\ell^2}^2&\le C r^{-2},\\
        |(f')^* B_R f'-f^*B_R f|&\le C r .
 \end{aligned}}                                                    \tag{2}
$$
当 $R\le r^{-2}$，直接取 $f'=f$。因[棋盘条件方差](additive.md#同时估计其余谐波)给 $A_R\succeq cI$，且 $R^2a_R^2=X_R/R\le C R$。

以下 $R>r^{-2}$。令 $\sigma=a_R\sum_i f_i\delta_{i/R}$，$\widehat\sigma(p)=\sigma(e^{-\mathrm i p\cdot x})$。以 $a(k)$ 为[平面谱密度](additive.md#平面上的分母)，记
$$
   E_R=[-\pi R,\pi R]^2,\qquad
   d\nu_R(p)=\frac{a(p/R)}{R^2 a_R^2}\frac{dp}{(2\pi)^2}
                                         \quad(p\in E_R).
$$
有
$$
       \int_{E_R}|\widehat\sigma|^2d\nu_R\le1,\qquad
         \frac{d\nu_R}{dp}\ge\frac c{1+|p|^2},\qquad
         \nu_R(E_R)=a_R^{-2}\le R^3 .
$$
第二项是该文 (3)。另由该文 (4)，$|\sigma(h)|\le C\|h\|_{C^1(D)}$，故 $|\widehat\sigma(p)|\le C(1+|p|)$。这些上界都允许任意有号或复系数。

向中心 $o=(1/2,1/2)$ 作比例 $\kappa=1-4r$ 的缩小，推前 $\sigma$，再与支在半径 $r$ 内的非负光滑概率核 $\rho_r(x)=r^{-2}\rho(x/r)$ 卷积，所得密度为 $w$，紧支于 $D$ 内部。定义
$$
                    f_i'=a_R^{-1} R^{-2} w(i/R).
$$
记 $\sigma'=a_R\sum_i f_i'\delta_{i/R}$。这里向内缩小是为了卷积后仍只用原方窗。由于 $a(k)$ 随各绝对频率分别递减，
$$
   \int_{E_R}|\widehat w(p)|^2 d\nu_R(p)
     =\int_{E_R}|\widehat\rho(r p)|^2
                         |\widehat\sigma(\kappa p)|^2 d\nu_R(p)
                   \le\kappa^{-2}.
$$
相同换元去掉 $\widehat\rho$ 后仍成立，再用密度下界和
$\sup_p(1+|p|^2)|\widehat\rho(rp)|^2\le C r^{-2}$，
得到 $\int_{E_R}|\widehat w|^2dp\le C r^{-2}$。

由 Poisson 求和，在 $E_R$ 内有
$$
   |\widehat\sigma'(p)-\widehat w(p)|
     \le \sum_{k\in\mathbb Z^2\setminus\{0\}}
                             |\widehat w(p+2\pi R k)|
     \le C R(rR)^{-8}.
$$
末步用 $\widehat\sigma$ 的一次上界及光滑核的快速下降。因 $R>r^{-2}$，在 $d\nu_R$ 和 $dp$ 下的二阶范数都至多 $C r$。第一项给出 (2) 首行，第二项用
$\int_{E_R}|\widehat\sigma'|^2dp/(2\pi)^2=R^2a_R^2\|f'\|_{\ell^2}^2$
给出次行。

## 保留真实的预测

对任意 $h\in C^5(D)$，
$$
                |(\sigma'-\sigma)(h)|\le C r\|h\|_{C^5(D)} .          \tag{3}
$$
确实缩小和卷积在测试侧造成 $O(r)\|h\|_{C^2}$ 的一阶范数误差。再由 $\sigma$ 的一阶对偶界，$\|\partial^j w\|_\infty\le C_j r^{-3-j}$。在 $hw$ 上用五次导数及 Poisson 求和，取样误差至多
$C r^{-3}(rR)^{-5}\|h\|_{C^5}$，也可吸收。

按[真实核的分离逼近](additive.md#真实读数的有限秩逼近)，$B_R/a_R^2$ 是各侧至多五次的混合导数一致有界的光滑核在格上的限制，余项逐点为 $O(e^{-cR})$。这里取该处的整张分离插值图，未截去 Taylor 尾。对光滑核用两次配对，差的一侧用 (3)，另一侧用 (4) 的一阶对偶界，误差至多 $C r$。余项乘以两表的总变差之积至多 $C R^2 e^{-cR}$，因 $\|\sigma\|_{\rm TV},\|\sigma'\|_{\rm TV}\le C R$。这证明 (2) 末行。

令 $r=t^{-1/3}$，有界 $t$ 时直接放大常数。若 $\mu_k(\infty,R)>C r$，(2) 使映射在前 $k$ 个无噪特征向量的张成空间单射。其像中报告商至少
$(\mu_k(\infty,R)-C r)/(1+C' r)$。由极小极大及无噪商至多一，即得 (1) 第一行。若未过门槛则直接成立。前 $C_1\log^2(2+t)$ 项用这一行，尾项用[无噪谱尾 (1)](additive.md#结论)，取 $C_1$ 足够大即证 (1)。

## 在磁场聚点上辨认真线性迹

另取[正下密度半径](prefix.md)，沿其任一磁场收敛子列；或在非零磁场全格距假设下取全列并保持本页的盒单位。此时单位方窗内的同层二点积分算子 $\mathcal A$ 和反射二点积分算子 $\mathcal B$ 均由该磁极限的平面迹确定。令 $\mu_k(\infty)$ 为其无噪商在 $\mathcal A$ 范数完备化上的第 $k$ 个极小极大值。则
$$
        \mu_k(\infty,R)\longrightarrow\mu_k(\infty),\qquad
        \sum_k\mu_k(\infty,R)^a\longrightarrow
                            \sum_k\mu_k(\infty)^a\quad(a>0).        \tag{4}
$$
极限指平面磁场到其镜像的线性商，不要求极限场本身有平面 Markov 性。

在固定 $t$ 上，分别将 $A_R,B_R$ 除以 $R^2 a_R^2$，用格胞正交坐标嵌入 $L^2(D)$。两算子在算子范数收敛。反射二点由分离核收敛，同层核由[位置幂界](prefix.md#每枚可选半径的统一折扣)先将小距离部分按行和截去，余下仍为分离点。加噪的分母有固定正下界 $2/t$，故 $\mu_k(t,R)\to\mu_k(t)$，右端为加上同一噪声项的极限商。$t\to\infty$ 时 $\mu_k(t)\uparrow\mu_k(\infty)$，因任意有限维试探空间先由普通平方可积系数逼近，再取足够大的 $t$ 即可。用 (1) 交换极限得到逐项结论，(1) 所引一致谱尾给正幂和的收敛。
