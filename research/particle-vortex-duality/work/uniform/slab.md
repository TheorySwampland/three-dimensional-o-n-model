# 一段旋度改动的增益与传播总长无关

**研究推导，待复核。** 结合[带内一次流的稳定性](strip.md)和[逐面净流差分](spread.md)。在一段时间带上把整数高斯方差从 $c I$ 改为 $cI+s T_JT_J^\mathsf T$；$J$ 为带内全部基本方圈的指标。证明真实磁二点配分比有一阶下界。这段增益随后可以按时间重复。

## 定理

记 $m=\min\{1,M(c)\}$，$c\ge c_0>0$，$c<c_\chi$。设
$$
     h\ge A_0 m^{-7/4},\qquad
       hs\le a_0 m^3,\qquad
     n\ge\max\{4h,A_0 m^{-2}\},\quad W\ge20n .
$$
所有格距参数为正整数，$s>0$；$A_0$ 充分大，$a_0$ 充分小。令
$$
      \mathcal D=Q_{4W}^\perp\times[-h,h],\qquad
      E=\text{两端在 }\mathcal D\text{ 内的边},\qquad
      B=T_JT_J^\mathsf T ,
$$
其中 $T_J$ 的列恰为支在 $E$ 内的有向基本方圈，$B$ 在 $E$ 以外为零。用冻结全格自由律在 $E$ 内作此有限改动。以 $\Xi_{n,W}$ 表[前页的端点表](spread.md#向量和命题)，$x,y$ 位于 $\mp n$ 的 $Q_W^\perp$ 中，$V_W=|Q_W^\perp|$。记 $z_C$ 为矩阵 $C$ 的荷比，$z_c$ 用标量冻结矩阵。则
$$
 \boxed{\quad
    \frac1{V_W}\sum_{\Xi_{n,W}} z_{cI+s B}(x-y)
      \ge
   \exp(a_1 m^{5/2} hs)
         \frac1{V_W}\sum_{\Xi_{n,W}}z_c(x-y).
         \quad}                                                   \tag{1}
$$
常数只依赖 $c_0$。右侧平均在 $W\gg n$ 时与 $H_{2n}$ 接近。特别，估计对象是隔着一条带的任意长传播，允许 $ns$ 趋于无穷。

## 两个局部参数

取
$$
       C(a,\sigma)=cI+(a-c)I_E+\sigma B,\qquad
       F(a,\sigma)=V_W^{-1}\sum_{\Xi_{n,W}}z_{C(a,\sigma)}(x-y).
$$
这里 $I_E$ 表边坐标投影。取 $|a-c|\le s$、$0\le\sigma\le s$。所有矩阵均与 $B$ 交换，$E$ 内所有特征值有共同正上下界。由于 $\|B\|\le12$，可用[带内比较](strip.md#层和的积分不等式)得
$$
        F(a,\sigma)\le (1+C hs/m) H_{2n},\quad
        F(c,0)\ge b H_{2n},\quad
     |F(a,0)-F(c,0)|\le C(h|a-c|/m)H_{2n}.                        \tag{2}
$$
第二式只在 $Q_{W/2}^\perp$ 上取 $x$ 并保留距其横向距离 $\le W/2$ 的 $y$，用指数层尾及 $H_{2n}\ge e^{-2Mn}$。

对该矩阵每张表 $q$ 令 $D_q$ 为[带荷正二次差](bridge.md#结论)，记 $\mathcal A=V_W^{-1}\sum_{\Xi_{n,W}}D_{x-y}$。局部矩阵微分给
$$
  2\partial_\sigma F=\operatorname{tr}(B C^{-1}\mathcal A C^{-1}),\qquad
  2\partial_a F=\operatorname{tr}(I_E C^{-1}\mathcal A C^{-1}) .    \tag{3}
$$
这两项非负，且各自与 $\operatorname{tr}(B\mathcal A)$、$\operatorname{tr}(I_E\mathcal A)$ 可比。改动仅涉及有限个坐标，可直接对全格冻结积分局部改权微分。严格说，先在有限自由图中作改权，再送体积；任意固定局部参数紧段内，角表示的有限边矩阵周期高斯及其一、二阶导数级数均绝对一致收敛，真空分母严格正。由此有局部极限与 (3)。

## 截断和斜线积分

在 $[-h/2,h/2]$ 的中间层对[横向差分 (1)](spread.md#向量和命题)求和，利用 $H_{n+t}H_{n-t}\ge H_{2n}$，得
$$
                      \sum_t E_t\ge b_1m^{5/2}h H_{2n}.
$$
按[离散散度与旋度](bridge.md#全长求和与中间截断)，对每一份 Gram 边向量场乘截断。截断在所有上述 $E_t$ 所读的边取一，在距 $E$ 补集三步之内取零，逐步差至多 $C/h$；横向有 $W$ 步余地可用。未截断场的散度只在 $x,y$ 可能不为零，均在带外。离散 Hodge 恒等式与乘积差给
$$
         \sum_t E_t\le
             C\big(\operatorname{tr}(B\mathcal A)
                    +h^{-2}\operatorname{tr}(I_E\mathcal A)\big).
$$
常数已计入 $J_u$ 是两根相邻时间键之和。合用 (2)–(3) 得
$$
        \partial_\sigma F+\nu\partial_a F
                           \ge b_2 m^{5/2} h F,\qquad
                          \nu=C_1/h^2\le1.                        \tag{4}
$$
与[全盒比较](transport.md#将横向误差并入第二个参数)的差别在第二个参数也只支在时间带内。因此沿 $(a,\sigma)=(c-\nu(s-\sigma),\sigma)$ 将 (4) 从零积至 $s$，只付
$$
  \begin{aligned}
      F(c,s)&\ge e^{b_2m^{5/2}hs} F(c-\nu s,0)\\
             &\ge e^{b_2m^{5/2}hs-C_2\nu sh/m} F(c,0).
  \end{aligned}
$$
$h\ge A_0m^{-7/4}$ 使 $C_2\nu/m\le b_2m^{5/2}/2$，得 (1)。

## 冻结的一阶系数

在 (1) 先令 $s\downarrow0$ 求右导数，由 (3)，
$$
   \frac1{V_W}\sum_{\Xi_{n,W}}\sum_{l\in J} D_{x-y}(T_l)
              \ge a_2 m^{5/2} h H_{2n}.
$$
平移每个 $x$ 到同一原点，把 $y$ 横向取满，逐项均非负。时差 $2n$ 中可用 $\lfloor a n/h\rfloor$ 条互不接触时间带。将中央带移到 $[-n/3,n/3]$ 内任意位置时，前两页的证明不变，$H_{n+t}H_{n-t}\ge H_{2n}$ 也不变。更精确地，对这些 $t$ 可用层和乘积本身替代 $H_{2n}$ 作[横向差分](spread.md)下界。于是对充分大的 $n$ 有
$$
              B_{2n}\ge a_3 m^{5/2} n H_{2n}.
$$
$B$ 的下标版本表示[原整层响应](bridge.md#结论)。若保留整段中 $H_{n+t}H_{n-t}$ 得到的强下界，需要另外支付 (4) 的斜线误差。对固定 $c$ 可直接对单条厚度与 $n$ 同阶的带先取冻结导数，截断误差由[原迹上界](bridge.md#全长求和与中间截断)至多 $C n^{-2}\sum_t H_t H_{2n-t}$。整层原子给
$$
       \liminf_{r\to\infty} B_r/(r H_r)\ge a_4 m^{5/2} A(c).
$$
最后一式对奇数 $r$ 仅须把上端移一格，下界用 $H_{n+t}H_{n+1-t}$，过点流和横移估计均逐项相同。
