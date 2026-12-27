# 驻定标记的连续位置

**研究推导，待复核。** 用[任意进位](digit.md)及[平移商 (1)](../weakform/digit.md#平移在低能量商上的作用)，记 $P_j$ 为由格平移对数得到的三枚升层算子。令 $I=(-1/2,1/2)^3$。所有结论适用于[省正中央的固定通道](../relative/lift.md)及其驻定有限代数，无需在所有外部报告下有共同估计。

## 三种读法

在 $x=z/b^t$（$z\in\mathbb Z^3$）上，定义
$$
       T_\lambda(x)=\mathscr L^t \tau_z\mathscr j_\lambda
                                      L_\lambda^{-t}
           :E_\lambda\otimes\mathcal A\longrightarrow\mathcal X.
                                                                   \tag{1}
$$
取任意更深的分母不影响结果，因为 $\mathscr L\tau_{bz}=\tau_z\mathscr L$。设 $D\subset J_b$ 为根通道实际读取的位集，记
$$
        \Lambda=\mathbb Z^3+
            \left\{\sum_{k\ge1}b^{-k}d_k:\ d_k\in D\right\}.
$$
这是闭集，因 $D$ 不含正中央，单位体积中 Lebesgue 测度为零。于每一级取覆盖盒，体积比至多 $|D|/b^3<1$ 即可。它还与各单位格胞的边界保持正距，因为所有通道窗有固定的[内支余量](../relative/step.md#字母和实际更新)，$b$ 已取充分大。每个 $b$ 进有理格点都在 $\Lambda$ 外，因该点在更细一级起只能有全零尾，平衡奇进位的边界是半格。

有三种唯一连续延拓，局部正则性按 $\mathcal X$ 的每个半范数理解。

* 每个 $\lambda$ 的 $T_\lambda$ 在 $\mathbb R^3\setminus\Lambda$ 上为 $C^\infty$。
* 若根为 $v\in\mathbb Z^3$，每个 $\lambda$ 的 $\Gamma_v T_\lambda$ 在 $v+I$ 全部为 $C^\infty$，还可越过边界一段固定正距。
* 若 $\lambda<\beta$，则 $T_\lambda$ 在 $\mathbb R^3$ 全部为 $C^{k,\sigma}$，任取 $k\ge0$ 和 $0<\sigma<1$ 满足 $k+\sigma<\beta-\lambda$。

在相应开集内，写 $M$ 为所取的 $1$ 或 $\Gamma_v$，有
$$
 \boxed{\quad
    \partial_j M T_\lambda(x)=M T_{\lambda+1}(x)P_j,\qquad
    \mathscr J_\mu M T_\lambda(x)=
      \begin{cases}
       (x\cdot P)^n/n!, & \mu=\lambda+n,\quad n\in\mathbb Z_{\ge0},\\
       0,&\text{其余情形}.
      \end{cases}
   \quad}                                                          \tag{2}
$$
第一式在第三种情形只用于 $\lambda+1<\beta$。若 $\lambda+1$ 不是能级，导数为零。位移和倍率精确为
$$
 \begin{aligned}
   T_\lambda(x+a)&=\tau_a T_\lambda(x),&
   \mathscr L\tau_e T_\lambda(x)&=T_\lambda((x+e)/b)L_\lambda,\\
   \Gamma_0 B_e\Gamma_0 T_\lambda(x)
                       &=\Gamma_0T_\lambda((x+e)/b)L_\lambda
                  &&(x\in I,\ e\in J_b).
 \end{aligned}                                                       \tag{3}
$$
前两式在两边的全读数均有定义处使用，$a,e$ 为整数向量。若位 $e$ 未读，末式两边最外的 $\Gamma_0$ 都可去掉，右侧此时落在开孔。平移 $\Gamma_v$ 时也相应平移 $v$。

## 位置一致的余项

固定上述一种读法及相应开集内的紧集。对 $z/b^t$ 在该紧集上，任一 $F\in\mathcal X_{\ge d}$，
$$
         |M\mathscr L^t\tau_z F|_u
             \le C(1+t)^m b^{-dt}|F|_v .                           \tag{4}
$$
前两种可取任意 $d$，第三种全空间读法取 $d<\beta$。实际上先写 $z=b^ta+z'$，$z'\in J_{b^t}$，$a$ 只有有限种。第三种直接用[任意进位 (1)](digit.md#不读被碰到的一个字母)。第一种，存在固定 $k$，使开集内所给紧集同深度 $k$ 的所有仍被读到的闭覆盖盒不交。故 $t\ge k$ 时，高 $k$ 位中至少有一次未读。遇到该位前可加 $\Gamma_0$，此前的全段由同一估计在任意 $d$ 控制，余下至多 $k$ 步的算子连续。第二种在格胞内直接用该估计，越界部分在一个与 $\Lambda$ 保持正距的闭带中，由第一种全读后再作 $\Gamma_v$。这也处理了有多个坐标同时贴边的情形。

对 $a$ 在任一固定有限位置集内，从 (1) 得
$$
 T_\lambda((z+a)/b^t)-T_\lambda(z/b^t)
     =\mathscr L^t\tau_z(\tau_a-1)\mathscr j_\lambda L_\lambda^{-t}.
$$
括号内的输入从 $\lambda+1$ 开始，$\|L_\lambda^{-t}\|\le C(1+t)^m b^{\lambda t}$。由 (4)，作 $M$ 后差的每个半范数为
$O((1+t)^{2m}b^{-t(d-\lambda)})$，其中 $\lambda<d\le\lambda+1$ 并满足所选读法的限制。在每个格点用更细一级的相同表示，故此界同时控制相邻层最近格点之间的差。任意实点沿最近格点列收敛，紧集上一致，极限不依赖舍入。两点距离与 $b^{-t}$ 可比时，先在该层比较，再求和更细层的误差，得任意严格小于 $d-\lambda$ 的 Hölder 指数。

为求导数，用
$$
      (\tau_{e_j}-1)\mathscr j_\lambda-\mathscr j_{\lambda+1}P_j
                                     \in\mathcal X_{\ge\lambda+2}.
$$
此处 $e_j$ 为第 $j$ 个标准基向量。取 $d>\lambda+1$，由 (4) 及 $b^t P_j L_\lambda^{-t}=L_{\lambda+1}^{-t}P_j$，前向差商在各格点一致趋于 (2) 右端。沿格线上任意固定一段相加取极限，用右端连续性即为真偏导。逐次应用，得到上述全部阶数。另一条 (2) 在格点由[平移商](../weakform/digit.md#平移在低能量商上的作用)和 $\mathscr J_\mu\Gamma_v=\mathscr J_\mu$ 得到。(3) 也在格点用 (1) 和[单点消去 (2)](digit.md#不读被碰到的一个字母)直接成立，稠密延拓即可。

特别地对任意有限截止 $d$ 满足 (4)，还有一致的测试展开
$$
  M\mathscr L^t\tau_z F
      =\sum_{\lambda<d} M T_\lambda(z/b^t)L_\lambda^t\mathscr J_\lambda F
          +O_u\left((1+t)^m b^{-dt}|F|_v\right).                   \tag{5}
$$
只须在输入端逐层扣除 $\mathscr j_\lambda\mathscr J_\lambda$。

## 零阶的实际变量

令 $u\in E_\lambda$，$u_{s,x}$ 是半径 $s$、中心 $x$ 的球芽变量。若 $x$ 在开孔，取充分小 $s$ 使球不碰 $\Lambda$，则
$$
             T_\lambda^0(x)u=s^{-\lambda}\mathcal R(u_{s,x}).
                                                                    \tag{6}
$$
在 $v+I$ 内任意位置，对充分小 $s$，两边加 $\Gamma_v^0$ 也成立。这里 $\mathcal R$ 表给定终端字母的预测。确实，固定核在深度 $k$ 展开后，只读被选中的格胞，故每个远离 $\Lambda$ 的闭球都可避开所有这些输入。对 $v+I$ 内部去掉 $v$ 后只需避开别的整格胞的支撑。在格点由[正中央精确代表 (2)](../modulus/hole.md#固定小球中的精确代表)缩放、平移及[物理实现 (3)](../modulus/packet.md#真实字母和局部物理变量的两种传播)，右端先取任意小的格点球，球面分隔允许换到所列固定半径。对邻域中的一般点，用固定半径球芽在真磁场上的平移连续性即可。该连续性在任意有限阶矩中可由光滑磁窗有界读数逼近，后验的[空间尾 (5)](../modulus/label.md#后验的局部性)再给全部层权。

故只要远端不读被碰到的一枚输出，就能对任意能级使用连续标记。即使要保留该输出，磁层及一次位置导数也可在全空间使用，因为基场磁维数小于一，且 $b$ 充分大使 $\beta>2$。这里尚未把高能层在 $\Lambda$ 上的全读数定义为逐点函数。
