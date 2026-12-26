# 零留数也适用的散度极小场唯一性

**研究定理，推导待复核。** 参数与费用同[共同校准](calibration.md)。给 $f$ 一份有限费用可行场，在全空间极小化
$$
                       \int A(v),\qquad \operatorname{div}v=f .
$$
没有额外非梯度倾斜。若任意两份极小场的中点配以共同校准梯度时具有[二次差分界 (7)](calibration.md#共同差分)，则极小场唯一。特别下列任一条件足够。

* $f\in W^{1,2}(\mathbb R^3)$ 紧支，任意实质量 $t$，允许 $w_{t+}=0$。
* $f\in L^2(\mathbb R^3)$ 且 $w_{t+}>0$。参见[恒源二次项](../guard/equality.md#结论)。
* $f\in L^2$ 紧支且为有界变差函数，另知有一份极小场在 $\operatorname{supp}f$ 邻域局部有界。

这里没有假设径向密度代价严格凸。证明在同一仿射段上比较相同散度的两份场。通过带权差分得到一个可取绝对值的无散方程。

## 径向余量

取两份极小场 $v_1,v_2$，记 $v=(v_1+v_2)/2$，$b=(v_1-v_2)/2$，故 $\operatorname{div}b=0$。三者中的 $v_1,v_2,v$ 都与同一 $H=\nabla p$ 满足[校准式 (2)](calibration.md#共同校准)。记 $H=h n$，$h=|H|$，$n$ 为单位方向，零点任取。按径向性和 $G$ 在零点可微，
$$
    v=\rho n,\qquad b=\lambda H,\qquad
    \rho\pm \lambda h\in\partial g(h),\qquad
      0\le|\lambda|h\le\rho,\quad
                   |\lambda|\le 2 c_e^2 .                          \tag{1}
$$
取 $\lambda=0$ 于 $h=0$，$\partial g(0)$ 取偶延拓的次梯度。最后一界来自 (3) 的 $|v|\le2c_e^2 |H|$。

对几乎处处的 $x,y$，有
$$
  \boxed{\quad
      |\lambda(x)\lambda(y)|\,|H(x)-H(y)|^2
          \le C_{e}\,(v(x)-v(y))\cdot(H(x)-H(y)).
      \quad}                                                       \tag{2}
$$
确实用撇号表示 $y$ 处的量，右侧内积等于
$$
      (\rho-\rho')(h-h')+
                  (\rho h'+\rho' h)(1-n\cdot n').
$$
若 $h>h'$，由两个次梯度区间有序得 $\rho-\rho'\ge|\lambda|h+|\lambda'|h'$。反向相同，$h=h'$ 时第一项为零。结合 (1)，第一项控制 $|\lambda\lambda'|(h-h')^2$，第二项控制 $2|\lambda\lambda'|hh'(1-n\cdot n')$，得 (2)。

## 在无散方程中取绝对值

取光滑非负、单位球内支撑、积分一的卷积核 $\omega$，记 $\omega_\epsilon(x)=\epsilon^{-3}\omega(x/\epsilon)$，$\lambda_\epsilon=\omega_\epsilon*\lambda$。有
$$
     H(x)\cdot\nabla\lambda_\epsilon(x)
        =\int\nabla\omega_\epsilon(x-y)\cdot
                   (H(x)-H(y))\lambda(y)\,dy,
$$
因为所减项是 $\operatorname{div}b$ 的卷积。取光滑奇函数 $\theta_\delta$，在 $|s|\ge\delta$ 取 $\operatorname{sgn}s$，有 $|\theta_\delta|\le1$，$|\theta'_\delta|\le C/\delta$。对光滑紧支 $\varphi$，用 $\varphi\theta_\delta(\lambda_\epsilon)$ 测试 $\operatorname{div}b=0$，有
$$
   \int \theta_\delta(\lambda_\epsilon)b\cdot\nabla\varphi
       =-\int\varphi\theta'_\delta(\lambda_\epsilon)
                                \lambda H\cdot\nabla\lambda_\epsilon .
$$
由上式及 Cauchy，右侧绝对值至多下述两因子之积乘 $C\|\varphi\|_\infty$。写 $K=\operatorname{supp}\varphi$，记 $\langle\cdot\rangle_\epsilon$ 为对 $|z|<\epsilon$ 的归一平均，$\lambda_z(x)=\lambda(x+z)$。两因子可取
$$
 \begin{aligned}
    C_1&=\epsilon^{-1}
            \left(\left\langle
                \int_K|\lambda\lambda_z|\,|\delta_z H|^2
                            \right\rangle_\epsilon\right)^{1/2},\\
    C_2&=\delta^{-1}
            \left(\left\langle
                \int_K\mathbf1_{\{|\lambda_\epsilon|\le\delta\}}
                           |\lambda\lambda_z|
                            \right\rangle_\epsilon\right)^{1/2}.
 \end{aligned}
$$
由 (2) 和二次差分界，$C_1$ 一致有界。固定 $\delta$，利用 $\lambda$ 的局部平方可积和有界性，$\epsilon\downarrow0$ 时
$$
         \limsup C_2^2
            \le\int_K\mathbf1_{\{0<|\lambda|\le\delta\}}
                         |\lambda|^2/\delta^2 .
$$
具体地，先把 $\lambda_z$ 换为 $\lambda$，误差由平移连续性趋零。再用卷积在几乎处处的收敛。最后送 $\delta\downarrow0$，右侧由有界收敛趋零。于是
$$
                  \operatorname{div}(|\lambda| H)=0 .              \tag{3}
$$
整个论证没有微分 $\lambda$ 或在 $H=0$ 附近除以一个小下界。所需差分界还可放宽为对每个固定紧集 $K$ 有 $\liminf_{\epsilon\downarrow0} C_1<\infty$。

由 $|\lambda||H|\le |v|$，(3) 中的场有有限费用。用[无穷远分部积分 (4)](calibration.md#无穷远的分部积分)得
$$
                0=\int |\lambda|\, |H|^2 .
$$
故 $b=0$，得到唯一性。

## 原点阵的读数

非零紧支中性 $W^{1,2}$ 散度自动有[面积增长](../current/transport.md#结论)。确实 $f\in L^6$，半径 $r\le1$ 的球内总变差至多 $C\|f\|_6 r^{5/2}$。于是可直接取该页的互离单位荷阵列，记 $v_f$ 为上述唯一极小场。归一带荷律中，$Y=L^{-3}J(\,\cdot\,(\cdot/L))$ 偏离 $v_f$ 任一强分布开邻域的概率都有严格正的体积对数代价，固定光滑窗的全部联合矩收敛到 $v_f$ 的相应读数乘积。前者用好速率及唯一性，后者用[未归一高斯上界](../current/array.md#闭集上界)及已知的有限总费用。另两个唯一性条件下，只需另满足所引用的点阵散度条件，结论相同。
