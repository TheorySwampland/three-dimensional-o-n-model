# 微小整轨上的有限维速度方程

**条件推导，待复核。** 取[真迹递推](memory.md)的 $P,\Phi(t),a(t),Z(t),\mathcal E$。假定基点物理空间等于磁空间。轨道全轴靠近基点，不要求两端极限、总长度或轨道的预设解析参数。对 $z\in\mathcal E$ 置
$$
          \mathcal C(z)_{\alpha\beta}
              =\langle v_\beta(0)\,z(e_1)\,v_\alpha(\infty)\rangle_P
$$
为[完全对称的三点数](../isolation/resonance.md#维数三的对称子空间)，在实正交基中读取。

## 结论

有连续可微的实向量 $v(t)\in\mathcal E$ 和实矩阵 $D_*(t)$，满足
$$
 \boxed{\begin{aligned}
      v(t)&=Z(t)+o(a(t)),\qquad \|v(t)\|=(1+o(1))a(t),\\
      v'(t)&=-D_*(t)v(t)+O(a(t)^2),\\
      D_*(t)&=o(1),\qquad
      D_*'(t)=-4\pi\mathcal C(v(t))+o(a(t)).
 \end{aligned}}                                                     \tag{1}
$$
误差随轨号对全轴一致。$D_*$ 由当刻场的普通磁矩确定。只要某端趋于一份不动场，它的端值就是[真实谱坐标 (1)](renew.md#结论)的维三对称部分，在该端为真能量矩阵减三，采用投影模板的正交基。没有假定 $D_*$ 在非不动场也必对称。速度 $v$ 是一份由轨道磁矩和迹配对构造的平均速度，未把 $Z'(t)$ 与 $v'(t)$ 直接等同。

## 稳定和不稳定部分都只有二阶大小

沿用[当刻算子 (4)](memory.md#沿真实轨道变化的算子) $\mathcal A_t$ 及序列 $Y_t$。令 $\Pi_t$ 为绕一的一只固定小圆取到的谱投影。由[基点的离散谱](memory.md#基点的离散谱)，可将其余部分分成两个投影 $\Pi^-_t,\Pi^+_t$，有固定 $C<\infty$、$0<q<1$ 使
$$
       \|\mathcal A_t^k\Pi^-_t\|
          +\|\mathcal A_t^{-k}\Pi^+_t\|\le C q^k
                                     \qquad(k\ge0).
$$
负幂只在指定子空间上作。确实在基点把单位圆内、外的其余谱分别放在模严格小于 $q$、大于 $q^{-1}$ 的有限条围道内，围道与谱留余量。预解在小算子扰动下一致有界。故投影的 $t$ 导数均为 $O(a(t))$。

固定 $t$，把**全部**整数平移 $t+kb$ 处的递推改用 $\mathcal A_t$。由[全峰](../pairball/peak.md#迹自身成为包络)可取 $\nu>0$ 小到 $q e^{2\nu b}<1$，于是
$$
 \begin{aligned}
       \|Y_{t+kb}\|&\le C e^{\nu b |k|}a(t),\\
       \|Y_{t+(k+1)b}-\mathcal A_t Y_{t+kb}\|
                   &\le C(1+|k|)e^{2\nu b|k|} a(t)^2 .
 \end{aligned}
$$
第二式用 $\|\partial_s\mathcal A_s\|\le C a(s)$ 在两时刻之间积分。稳定部分从负整数向前迭代，不稳定部分从正整数向后迭代。初值项都因第一行而消失，误差因第二行可和，得到
$$
                     (1-\Pi_t)Y_t=O(a(t)^2).                       \tag{2}
$$
这一估计在每个时刻分别使用该点的算子，无须预先给整条变系数序列建立分裂。

## 中间空间的矩阵恰由低能围道给出

令 $H_1(t),H_{\lambda-3}(t)$ 为[围道 (7)](renew.md#把一次轨道响应传到圆周上)在三次对称基列上的两个矩阵，**先不取对称部分**。记作 $G_t,L_t$。取同一条绕一小圆 $\Sigma$，令
$$
         U_t=\Pi_t e_0 C(t)\iota,\qquad
         O_t=\frac{1}{2\pi i}\oint_\Sigma
             \iota^* M'(t,B^3/\lambda) C(t)^{-1}
                   p_0(\lambda-\mathcal A_t)^{-1}\,d\lambda .
$$
这里 $e_0,p_0$ 是插入和读出首项，$M'$ 为[反演外端的消元级数](renew.md#有限矩阵的生成函数)，撇号不代表时间导数。


由[预解 (5)](memory.md#基点的离散谱)，若 $\psi$ 在 $\Sigma$ 内及附近全纯，便有
$$
         O_t\,\psi(\mathcal A_t|_{\Pi_t})\,U_t
              =H_{\psi(\exp(-b(\lambda-3)))}(t) .                  \tag{3}
$$
确实围道内的预解可去掉其谱外部分，该部分乘解析系数的积分为零。在 $\Pi_t$ 内把右乘的 $\psi(\mathcal A_t)$ 换成 $\psi(\lambda)$，差被预解分母整除。再用首项预解公式，积分成为
$$
       \frac1{2\pi i}\oint_\Sigma
              \psi(\lambda)\,\iota^*
                 (K'(t,B^3/\lambda)-C'(t))\iota
                                           \frac{d\lambda}{\lambda}.
$$
代 $z=B^3/\lambda$ 即得 (3)。围道像可在基点谱隙内变形到指定小圆，全部近场同样可用，因为这份紧空隙上预解一致有界。

$\psi=1$ 给 $O_t U_t=G_t\to1$，故 $U_t$ 是 $\mathcal E$ 到 $\Pi_t\mathscr X$ 的同构，后者由[单位特征空间 (6)](memory.md#基点的离散谱)和投影的范数连续性保证等维。取一附近的解析平方根，置
$$
        V_t=U_tG_t^{-1/2},\qquad D_*(t)=G_t^{-1/2}L_tG_t^{-1/2}.
$$
$\psi(\lambda)=-b^{-1}\log\lambda$ 给
$$
                  \mathcal A_t V_t=V_t e^{-b D_*(t)} .             \tag{4}
$$
所有矩阵为实。$V_t$ 及其左逆 $G_t^{-1/2}O_t$ 都一致有界且时间导数为 $O(a(t))$。由[同层极点系数 (8)](renew.md#由真实磁矩的长半径隙确定二阶极点)，未对称化的 $L_t$ 也有全矩阵导数 $-4\pi\mathcal C(Z(t))+o(a(t))$。因为 $L_t=o(1)$，故 $D_*$ 导数相同。在不动场，$G_t$ 真为 Gram 矩阵，$D_*$ 即所称的真实谱坐标。


## 固定一步的差分与连续平均

写 $Y_t=V_t u_*(t)+O(a(t)^2)$，其中 $u_*(t)=G_t^{-1/2}O_t Y_t$，由 (2) 及 $O_t\Pi_t=O_t$ 得此式。$u_*$ 连续，见[迹的连续性](../pulse/trace.md#尺度和场律的依赖)及序列尾的共同指数界。基点有
$$
               V_P z=(\mathbf g_P z,\mathbf g_P z,\ldots).
$$
事实上首项由[式 (5)](memory.md#基点的离散谱)的留数和模板选择给出，其它项由单位特征值给出。由[真迹的检测 (1)](memory.md#真迹的递推)及 $V_t\to V_P$，
$$
                u_*(t)=Z(t)+o(a(t)).
$$
用 (4) 及[真实递推的二阶余项](memory.md#沿真实轨道变化的算子)，再用 $V_{t+b}-V_t=O(a(t))$，得到
$$
                  u_*(t+b)=e^{-bD_*(t)}u_*(t)+O(a(t)^2).           \tag{5}
$$
定义
$$
                v(t)=\frac1b\int_t^{t+b}
                          e^{(s-t)D_*(t)} u_*(s)\,ds .
$$
由于 $D_*=o(1)$，在固定时段 $Z(s)=Z(t)+o(a(t))$，故 $v(t)=Z(t)+o(a(t))$。求导时两个端点合起来由 (5) 只付 $O(a(t)^2)$。指数中 $(s-t)$ 的导数给 $-D_*v$；指数中 $D_*'(t)$ 的部分用一次矩阵指数微分，$s-t$ 有界、$u_*(s)=O(a(t))$，仍只付 $O(a(t)^2)$。得到 (1)。这里不用对未平均的速度作任何导数估计。
