# 有磁窗的极值差与保速轨道

**研究定理，推导待复核。** 用[物理压强与散度费用](calibration.md)的 $A,G$。任意实质量 $t$，$f\in L^1_{\mathrm{loc}}$ 具有一份有限费用可行场，$F\in C_c^\infty(\mathbb R^3;\mathbb R^3)$ 为任意实磁窗。写
$$
      \mathcal V(F)=\operatorname*{argmax}_{\operatorname{div}v=f}
                             \left\{\int F\cdot v-\int A(v)\right\}.
$$
记 $D F=(\partial_j F_i)_{ij}$，$\mathcal B_F=D F-(D F)^\mathsf T$。在空间及梯度变量 $(x,h)$ 上考虑
$$
           \boxed{\qquad
                 \dot x=h,\qquad \dot h=\mathcal B_F(x) h .
                 \qquad}                                          \tag{1}
$$
因 $\mathcal B_F$ 反对称，$|h|$ 沿轨道恒定，解在正负全时间存在，记流为 $\Xi_s$。

## 结论

对所有极值场存在同一份校准
$$
            H=F+\nabla p,\qquad
                  v\in\partial G(H)\ \text{几乎处处},
                  \qquad p\in W^{1,2}_{\rm loc}.                   \tag{2}
$$
若 $v+b,v-b\in\mathcal V(F)$，则 $b=\lambda H$，取 $\lambda=0$ 于 $H=0$。对任意 $0<r<R<\infty$，
$$
 \boxed{\quad
          dM(x,h)=\mathbf1_{\{r\le|H(x)|\le R\}}\lambda(x)\,
                                            dx\,\delta_{H(x)}(dh)
          \quad\Longrightarrow\quad
          (\Xi_s)_\# M=M,\quad(\Xi_s)_\#|M|=|M|.
       \quad}                                                      \tag{3}
$$
这是两份有限的有符号和非负测度。尤其
$$
              \operatorname{div}(|\lambda|H)=0 .                   \tag{4}
$$
式 (3) 的环带还可换成其中任意可测的速率集合。若 $\mathcal B_F=0$，轨道都是直线，另见[无倾斜的直接证明](ray.md#结论)。

## 校准的增长界

[共同校准](calibration.md#共同校准)的球内支撑论证用于 $A(v)-F\cdot v$ 即得 (2)。球内的支撑向量先为 $\nabla p$，加回 $F$ 后正是 $H$。仍有 $|v|\le2c_e^2 |H|$，$G(H)\le2A(v)$，$H\cdot v\le3A(v)$。在无穷远分部积分时，梯度 $\nabla p$ 只在紧集上与 $H$ 不同，故 $\int G(\nabla p)<\infty$。因此对任一 $A$ 积分有限的无散场 $u$ 有
$$
                \int H\cdot u=\int F\cdot u .                      \tag{5}
$$
由此同一 $H$ 适用全部极值场，反向任何有限费用可行场满足 (2) 即最优。

由 $G$ 的径向性和原点可微性，在每点两份极值都沿 $H$ 的非负方向，故 $b=\lambda H$，且
$$
       |b|\le |v|,\qquad |\lambda|\le 2c_e^2,\qquad
                \int|\lambda||H|^2\le3\int A(v)<\infty.             \tag{6}
$$
这给 (3) 所用的有限性。

## 截断差商与旋度

记 $\delta_z$ 为平移 $z$ 后减原值，$M_z(x)=\delta_z v(x)\cdot\delta_z H(x)$。由[支撑余量 (3)](ray.md#在正则区保留对偶向量)，
$$
                     M_z\ge |b\cdot\delta_z H| .
$$
对坐标 $j$，令 $z=\epsilon e_j$，
$$
    Y_{\epsilon,j}=F_j+\delta_z p/\epsilon,\qquad
    \nabla Y_{\epsilon,j}
       =\epsilon^{-1}\delta_z H+R_{\epsilon,j},\qquad
    R_{\epsilon,j}=\nabla F_j-\epsilon^{-1}\delta_z F .
$$
$R_{\epsilon,j}$ 局部一致趋于 $\nabla F_j-\partial_j F$。用同一份有界光滑递增截断 $T_K$ 及非负光滑紧支 $\chi$，在 $\operatorname{div}\delta_z v=\delta_z f$ 中测试 $\chi T_K(Y_{\epsilon,j})$。于是
$$
 \begin{aligned}
 0&\le\int\chi\,T_K'(Y_{\epsilon,j})\,
                 |b\cdot\delta_z H|/\epsilon\\
  &\le-\int T_K(Y_{\epsilon,j})(\chi\,\delta_z f+\delta_z v\cdot\nabla\chi)
              -\int\chi\,T_K'(Y_{\epsilon,j})
                                   \delta_z v\cdot R_{\epsilon,j}
         \ \longrightarrow\ 0 .
 \end{aligned}                                                       \tag{7}
$$
这里的 $\delta_z f$ 只需局部 $L^1$ 平移连续，第二项用 $R_{\epsilon,j}$ 及截断导数有界。测试合法性与[无倾斜的截断测试 (4)](ray.md#在正则区保留对偶向量)相同。

取 $\Theta\in C_c^\infty(\mathbb R^3\times\mathbb R^3)$，在 $\operatorname{div}b=0$ 中测试 $\Theta(x,T_K(Y_\epsilon))$，截断逐分量作用。落到第二槽的导数中，所有带 $\delta_z H/\epsilon$ 的项都由 (7) 趋零。其余项可取 $\epsilon\downarrow0$，用 $Y_\epsilon\to H$ 局部平方平均。再送 $K\to\infty$，可取 $0\le T'_K\le1$，得
$$
      0=\int\lambda\left[
               H\cdot\nabla_x\Theta(x,H)
               +(\mathcal B_F H)\cdot\nabla_h\Theta(x,H)\right]dx .
                                                                    \tag{8}
$$
确实 $\lambda H\cdot(\nabla F_j-\partial_j F)=\lambda(\mathcal B_F H)_j$。这一步得到的是外场的反对称导数，局部加入梯度不改变它。

## 不变性和轨道限制

在 (8) 中给 $\Theta$ 另乘任意速率切口。轨道导数落到切口上的项为零，因 $\mathcal B_F$ 反对称，故可逼近 (3) 的环带及其中任意速率集合。将 $\Theta$ 换为 $\Theta\circ\Xi_s$，仍光滑紧支，沿 $s$ 求导即得 $\int\Theta\circ\Xi_s\,dM$ 恒定。流是双射，总变差因而也不变。对 $|M|$ 取仅依赖 $x$ 的测试及在所用速率范围内为一的切口，得
$$
          \operatorname{div}
                   (\mathbf1_{\{r\le|H|\le R\}}|\lambda|H)=0.
$$
送两端到零、无穷得 (4)。全过程未假设 $H$ 本身有一阶导数。

还可指定改动的支撑。若 $\operatorname{supp}\mathcal B_F$ 位于某个闭球 $K$，则 $b$ 必在 $K$ 外为零。事实上对 $|M|$ 几乎每条轨道，正负方向都不能逃向无穷远。以整数时间流为例，对任一有界集，从此集出发以后不再返回的点的向前像互不相交，有限不变测度下只能有零质量。取其全部整数平移和可数个球即可排除任一方向的逃逸。另一方面，初始点在球外且速率非零时，按初始速度与径向内积的符号，至少有一个时间方向始终在球外沿直线离开。于是球外没有质量。可让球变化，故 $b$ 仅支在旋度支撑的闭凸包中。
