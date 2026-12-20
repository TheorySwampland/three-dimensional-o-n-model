# 相邻放大比迫使非线性镜面预测

取三维最近邻铁磁 XY 在 $\beta_\chi$ 的零场无限体积自由态。用[固定正源判据 (1)–(3)](positiveobstacle.md) 的 $G,X_R,w,v_1,\ldots,v_l,\epsilon,R_0,r_R$。以下只要求
$$
 R\ge R_0,\qquad r_R\le\sqrt8+\epsilon,\qquad r_{2R}\ge\sqrt8-\epsilon .
                                                                    \tag{1}
$$
若全尺度平方泡图比较失败，就有该文 (3) 的无穷列满足 (1)。写 $z_x=e^{\mathrm i\theta_x}$，以第一坐标为时间，$\Pi=\sigma(s_x:x_1=0)$，$\mathcal F_-=\sigma(s_x:x_1\le0)$。设 $P$ 为给定 $\mathcal F_-$ 的条件期望，$L$ 为到 $\{z_x,\bar z_x:x_1\le0\}$ 的复闭线性张成空间的正交投影。记
$$
 Z_R(f)=\frac{1}{\sqrt{R^3X_R}}\sum_x f(x/R)z_x,\qquad U_R=Z_R(w).
$$

**结论。** 方差单位下，即使用整个过去的自旋作最佳线性预测，仍比用镜面作条件预测多出一致的均方误差，
$$
                    \boxed{\ \|(P-L)U_R\|_2^2\ge\epsilon .\ }         \tag{2}
$$
还有只读镜面的复变量 $Y_R$，$|Y_R|\le1$，以及格点自旋的荷一线性组合 $F_R$（允许均方极限），满足
$$
 LF_R=0,\qquad \|F_R\|_2\le C,\qquad
             \operatorname{Re}\mathbb E[\bar F_R Y_R]\ge c>0.         \tag{3}
$$
特别地 $\Pr\{|\mathbb E[F_R\mid\Pi]|\ge c/2\}\ge c^2/(4C^2)$。对每个 $\delta>0$，存在**有限个固定的实紧支光滑三维测试** $\mathcal T_\delta$，使每个满足 (1) 的充分大半径都有
$$
             \min_{f\in\mathcal T_\delta}\|F_R-Z_R(f)\|_2\le\delta .   \tag{4}
$$
故可用这种平滑读数使线性预测范数至多 $\delta$，同时保留至少 $c-\delta$ 的镜面相关。测试允许跨越镜面和变号，常数 $c,C$ 与 $\delta,R$ 无关。

## 由逆能量构造

由[无限整层 Markov 性](../ising-ii/plane.md#整层-markov-性)，$PU_R=\mathbb E[U_R\mid\Pi]$，且两半给定整层后条件独立。用反射对称，
$$
 \|U_R-PU_R\|_2^2
       =\frac{\langle w_R,G^- w_R\rangle}{R^3 X_R}.
$$
依[固定正源判据 (2)](positiveobstacle.md) 取 $v=v_i$ 使该文 $L_R(v)\ge\epsilon$。令
$$
 \widehat a_R=\widehat{v_R}/\widehat G,\qquad
                    F_R=\sqrt{X_R/R^3}\sum_x a_R(x)z_x .
$$
和式按 $L^2(\widehat G(p)\,dp/(2\pi)^3)$ 中逼近 $\widehat a_R$ 的三角多项式定义。由该文 (5) 有限能量保证此定义有效，三角多项式对有限正测度稠密。由 Fourier 配对与整体旋转，
$$
 \mathbb E[F_R\bar z_x]=\sqrt{X_R/R^3}\,v_R(x),\quad
 \mathbb E[F_R z_x]=0,\quad
 \|F_R\|_2^2=(X_R/R^3)E(v_R)\le C^2 .
$$
最后的统一界由该文 (5)–(6) 及 $v$ 的有限选择给出。$v_R$ 支在正侧，故 $LF_R=0$。于是
$$
 \begin{aligned}
 \epsilon
 &\le 2\operatorname{Re}\mathbb E[\bar F_R U_R]
                       -\|F_R\|_2^2-\|U_R-PU_R\|_2^2\\
 &=\|(P-L)U_R\|_2^2-\|U_R-LU_R-F_R\|_2^2\\
 &\le 2\operatorname{Re}\mathbb E[\bar F_R PU_R] .
 \end{aligned}                                                       \tag{5}
$$
最后一行用第一行右边减去 $2\operatorname{Re}\mathbb E[\bar F_R PU_R]$ 恰为 $-\|F_R-(U_R-PU_R)\|_2^2$ 得到。

取 $Y_R=PU_R/\max(M,|PU_R|)$，其中 $M$ 充分大且固定。由非负窗的[复 Wick 界](../sector/matching.md)（该文 (3)）及[固定正源判据 (6)](positiveobstacle.md) 的二点收敛估计，$\|PU_R\|_4\le\|U_R\|_4\le C'$。故 $\|PU_R-MY_R\|_2\le(C')^2/M$，代入 (5) 得 (3)，可取 $c=\epsilon/(4M)$。再由 $\mathbb E|\mathbb E[F_R\mid\Pi]|\ge c$ 及 Cauchy–Schwarz 得所述概率界。

## 统一的有限逼近

任取趋向无穷的半径列，可再抽取使 $v$ 固定，且[尺度极限 (5)](positiveobstacle.md) 的 $g_R\to g$ 几乎处处成立。对每个实 $f\in C_c^\infty(\mathbb R^3)$，由二次型及混合项的 Riemann 求和，
$$
 \lim_R\|F_R-Z_R(f)\|_2^2
     =\int_{\mathbb R^3}g(p)
         \left|\frac{\widehat v(p)}{g(p)}-\widehat f(p)\right|^2
                                  \frac{dp}{(2\pi)^3}.               \tag{6}
$$
右边的目标函数在 $L^2(g\,dp)$ 中。先用光滑紧支频率函数逼近并作共轭对称化，再把逆变换的实 Schwartz 函数作空间光滑截断。因 $g(p)\lesssim1+|p|_2^{-2}$，后一步的误差由实空间 $L^1$ 和 $L^2$ 误差之和控制。因此可预先列出按 $\|\cdot\|_1+\|\cdot\|_2$ 稠密的可数个实紧支光滑测试，使 (6) 右边的下确界为零。若 (4) 不成立，逐次选更大半径，使前 $n$ 个测试均有大于 $\delta$ 的误差。再作上述抽取，与 (6) 矛盾。

## 若磁场有高斯极限

在满足 (1) 的序列上，若 $Z_R$ 的极限 $Z$ 为高斯场，再取上述子列及 $Y_R$ 的联合极限 $Y$。以 $\mathcal P$ 表示由 $Z(f)$ 的全部负时间紧支光滑测试生成的 $\sigma$ 代数。则
$$
                  \|Y-\mathbb E[Y\mid\mathcal P]\|_2\ge c/C.         \tag{7}
$$
事实上 (6) 给出极限高斯场的均方线性读数 $F$，由 $\widehat v/g$ 在上述加权空间中定义，且 $(Z_R,Y_R,F_R)$ 联合收敛到 $(Z,Y,F)$，这是先用固定光滑测试逼近再令误差趋零。$|Y_R|\le1$ 和 $\|F_R\|_2\le C$ 保留 (3) 的混合期望。$F$ 与全部过去测试及其共轭正交，由 (6) 的逼近和格点正交性传递。联合高斯性使 $F$ 独立于 $\mathcal P$，故由 (3) 得 (7)。

(7) 对应于微观整层条件化与标度极限不能直接交换的情形。它没有排除这样的极限。若能证明在[固定正源判据 (3)](positiveobstacle.md) 的序列上 (2) 左边趋于零，就能得到全尺度平方泡图比较。
