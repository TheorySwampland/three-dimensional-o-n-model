# 用一根受抑制的实轴读取相邻两次切口

**研究推导，待复核。** 任意有限零场铁磁球面图，$N\ge3$。记三根实际坐标为 $X,Y,Z$，半径平方 $0<q_i\le1$，$J_{ij}=J_{ji}\ge0$，无自环。$\mu_{fg}$ 为两端按非负向量 $f,g$ 混合的[普通桥](../traceaxis/active.md)，质量 $F_{fg}=2\langle X_f X_g\rangle_q$。以下界适用于任意形状的两个不交点集 $A,B$，只需保留图上的电势。与[占用修正](coordinate.md)相比，这里没有 W 或均匀临界耦合的要求。

## 两次相邻的 Poisson 报告

在访问 $A\cup B$ 的实际时间上以速率 $\lambda>0$ 放 Poisson 点，只数相邻两点中由 $A$ 到 $B$ 的一对，计其条件均值为 $N_\lambda$。设 $v=\lambda\mathbf1_{A\cup B}$。用 $I_t$ 表位置，$\zeta$ 为总时间，则
$$
       N_\lambda=\lambda^2\int_{0<t<u<\zeta}
            \mathbf1_A(I_t)\mathbf1_B(I_u)
                          e^{-\int_t^u v(I_s)ds}\,dt\,du .
$$
随速率增大可耦合成增加点。插入一枚二元标签不减少有向跃迁数，因此 $N_\lambda$ 不减，并趋于实际步列去掉其它点后的 $A\to B$ 次数 $N_+$，因为每一次停留有严格正的时长。

使用[单轴删圈 (2)](../twoplane/tilt.md#历史的正核)，取受抑制轴为 $Y$，即按 $P^q_{0;v}$ 抽取删量 $L$，再在平方半径 $q-L$、势 $-\sum_i v_iY_i^2$ 下抽取物理自旋。记联合期望为 $\mathcal E_v$，将 $XY(A)=\sum_{i\in A}X_i Y_i$ 等作简记。则
$$
       \boxed{\qquad
       \int N_\lambda\,d\mu_{fg}
              = 2\mathcal E_v\big[
            X_f(2\lambda XY(A))(2\lambda YZ(B)) Z_g\big] .
       \qquad}                                                       \tag{1}
$$
确实第一、三段分别为 $X,Z$，仅中段为 $Y$。每种实色都有且仅有两枚标签，故强制三段相连。每段裸路径的系数均为 $1/2$，正好由 $2\cdot2\cdot2$ 抵消。用[带势路径式 (1)](../twoplane/tilt.md#负二次势和两条路)的同一 Laplace 变换或实色展开，三段合用一份余图配分，在 $P^q_{0;v}$ 下消去配分给只在中段的指数。两切口只在原桥时间内部拆合停留，允许回到任何已访问点。这里相邻只指报告序列。

## 两次局部旋转

令 $\phi,\psi\in[0,1]$ 在 $A,B$ 上分别取一，支撑不交且支撑间无边。对任一根 $U=X$ 或 $Z$，置
$$
  J^{UY}_\phi
      =\sum_{\{i,j\}}J_{ij}(\phi_i-\phi_j)(U_iY_j-Y_i U_j),
 \qquad
 E_\phi=\sum_{\{i,j\}}J_{ij}(\phi_i-\phi_j)^2 .
$$
则
$$
 \boxed{\qquad
  \int N_\lambda\,d\mu_{fg}=
        2\mathcal E_v[(X_fJ_\phi^{XY}+Y_{\phi f})
                        (Z_gJ_\psi^{ZY}+Y_{\psi g})] .
        \qquad}                                                      \tag{2}
$$
固定删量，在每点作变分 $\delta X_i=\phi_i Y_i$，$\delta Y_i=-\phi_i X_i$。作用的一阶导恰为 $J_\phi^{XY}+2\lambda XY(A)$，因为在 $B$ 上 $\phi=0$。对 (1) 除去第一个切口的读数分部积分，变动 $X_f$ 给出 $Y_{\phi f}$。同理再对 $Z,Y$ 用 $\psi$。第二次变分不触及第一处的角流或 $Y_{\phi f}$，两个负号相消即得 (2)。

对固定删量，
$$
         \log\langle e^{u J_\phi^{UY}}\rangle_{q-L;v}
                       \le u^2 E_\phi/2 \qquad(u\in\mathbb R).       \tag{3}
$$
为证，给每条边作用中的一个自旋加实正交转角 $\pm u(\phi_i-\phi_j)$，选符号使一阶项为所需的 $u J_\phi^{UY}$。相位配分不超过原配分。具体把 $e^{-v_i Y_i^2}$ 换成常数 $e^{-v_i(q_i-L_i)}$ 乘 $e^{v_i |P s_i|^2}$，$P$ 为 $Y$ 正交补的投影。展开后所有径向配对权非负。每个闭圈上是若干正交矩阵和若干 $P$ 的乘积取迹。有投影时模至多 $N-1$，无投影时至多 $N$，都是零角度下的迹。逐项比较得到配分界。边上二阶 Taylor 余量至多 $u^2 J_{ij}(\phi_i-\phi_j)^2/2$，因半径至多一，故得 (3)。

## 任意图上的上界

由 (2)–(3) 得
$$
      \int N_+\,d\mu_{fg}
              \le C \sqrt{F_{ff}F_{gg}}\,
                          (1+\sqrt{E_\phi})(1+\sqrt{E_\psi}).        \tag{4}
$$
事实上未动分量 $X,Z$ 的全部矩保留原值，见[横向分量保留 (5)](../twoplane/tilt.md#横向分量逐点不动)，四阶矩由[同轴磁窗的零点乘积](../traceaxis/tilt.md)上界为二阶矩平方的三倍。$Y_{\phi f}$ 的二阶矩按单臂删圈只会减少，且 $0\le\phi f\le f$，故其二阶矩至多 $F_{ff}/2$，同理用于 $Y_{\psi g}$。角流的四阶范数由 (3) 控制。逐项用 Hölder 后送 $\lambda\to\infty$ 即得 (4)。若 $f$ 避开 $\phi$ 的支撑或 $g$ 避开 $\psi$ 的支撑，相应括号内可删去一。

例如两侧图距离至少为六时，取 $a\in[0,1]$ 分别在两集合的两格邻域为一、零，再取 $\phi=(3a-2)_+$、$\psi=(1-3a)_+$。若邻边上 $|a_i-a_j|\le1/3$，两支撑确实无相邻边。对一般 $a$ 也可直接取 $\phi$，再将 $\psi$ 在 $\operatorname{supp}\phi$ 的一步邻域内置零。每个因此发生改动的位置都接触一条 $a$ 差至少 $1/3$ 的边。于是对最近邻等强图，$E_\phi+E_\psi\lesssim E_a$，仍有 $\psi=1$ 于 $B$。以 $a$ 的能量下确界代入，得到 (4) 右侧可取 $C\sqrt{F_{ff}F_{gg}}$ 乘一加两份加厚集合间的有效电导。此处电导在原耦合图上计算，与[随机桥图上的电导](coordinate.md)不同。

三维等强格点对固定比例分离的两个有界宏观区域得 $O(R)$。以上未由 (2) 证明角流交叉项有严格幂节省。对[牛顿平台](coordinate.md)上两端为固定平滑窗的实际桥，另有 $o(m_R/R)$。
