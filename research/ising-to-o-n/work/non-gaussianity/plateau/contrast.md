# 检测过面换色的线性振幅差

**研究推导，待复核。** [过面换色](interface.md)的渐近奇异可直接用线性测试实现，不需先恢复任一块的 Wick 平方。对固定比例盒，原律的错误概率可以随所用的二进尺度数指数下降。以下另给一个不取高斯极限的二阶界，只用平面反射及二点轴值。

## 平面薄层

用 $x=(x_1,x')\in\mathbb R^3$。固定非负光滑面窗 $v\not\equiv0$，紧支在 $\Pi=\{x_1=0\}$，及支在 $(1,2)$、积分为一的非负光滑函数 $a$。取二进 $l=2^{-j}$，令
$$
       w_l(x)=v(x')\frac{a(x_1/l)-a(-x_1/l)}l,\qquad
                 w^{(k)}=\frac1k\sum_{j=1}^k w_{2^{-j}} .
$$
采用[单面结论](interface.md#结论)的 W、纯牛顿平台、磁窗 $f,g$、振幅表 $r'$ 和原表 $r$。在格点上读
$$
         B_{R,k}(r)=\frac1{\alpha m_R}\sum_i
                           w^{(k)}(i/R)(r_i-\lambda),
       \qquad m_R=R^3 b_R,\quad\lambda=d/N .
$$
此处不要求两块维数相同。对新旧表各先取偶周期热力学极限及格距极限，然后送 $k\to\infty$。则按[面上局部时间](interface.md#参考占用在面上的极限)的单位，
$$
  \boxed{\qquad
       B_{R,k}(r)\Longrightarrow0,\qquad
                  B_{R,k}(r')\Longrightarrow L_\Pi(v).
      \qquad}                                                       \tag{1}
$$
更精确地，$t>0$ 任意固定，对原律有
$$
      \limsup_R\Pr\{|B_{R,k}(r)|\ge t\}
          \le 2\exp[-c_v k\min(t^2,t)] .
                                                                    \tag{2}
$$
这里和以下格距上极限中都包含在先的体积上极限，常数也可依赖 $N$ 和 $a$。

## 不用高斯反设的方差界

先取三维最近邻、固定有限 $N\ge3$、周期磁化率端点的零场全格极限，不要求 W。$R$ 取二进，$s=2^{-k}R\ge1$。则
$$
   \boxed{\quad
    \operatorname{Var} B_{R,k}(r)\lesssim
       \frac{s^{-1}\sum_{u=1}^s u^2 b_u^2+
                        \sum_{u=s}^{C_vR} u b_u^2}
                       {k^2(Rb_R)^2} .
       \quad}                                                       \tag{3}
$$
这里 $\alpha$ 可换成任一固定正常数。距离零的费用并入 $u=1$，因 $b_1$ 为固定正数。

具体地，置 $Q_n=\sum_{i'}v(i'/R)(r_{(n,i')}-\lambda)$。由正转移，其协方差 $C(d)=\mathbb E Q_d Q_0$ 是 $x^{|d|}$ 在 $0\le x\le1$ 上关于某有限正测度 $\gamma$ 的积分。由[振幅与二荷 (2)](../twoplane/amplitude.md#单个共同纪录)及[轴向上界](../../large-charge/tensorhardy.md#轴值和与盒内和)，对 $0\le d\le R$ 有
$$
             C(d)\lesssim R^2\sum_{u=1}^{C_v R}
                                  u\,b_{\max(u,d)}^2 .
$$

用 $L$ 遍历 $s,2s,\dots,R/2$，写
$$
       Y_L=\frac1L\sum_{p\ge1}a(p/L)(Q_p-Q_{-p}).
$$
对核 $x^{|d|}$ 单独计算方差，两份正侧位置 $p,q$ 的差给
$$
              2 x^{|p-q|}(1-x^{2\min(p,q)}) .
$$
若 $D=(1-x)^{-1}$，对角 $Y_L$ 的方差至多 $C\min(L/D,D/L)$，第一项由括号，第二项由逐行和。$x=1$ 时方差为零。用方差的平方根作三角不等式，二进求和得 $\sum_L Y_L$ 的方差至多 $C\min(1,D/s)$。而
$$
             \min(1,D/s)\lesssim s^{-1}\sum_{d=0}^{s-1}x^d .
$$
故对原协方差积分后，上界是 $C s^{-1}\sum_{d<s}C(d)$。在 $u<s$ 处交换求和，$d\le u$ 时付 $C u^2 b_u^2$，$d>u$ 时先对 $u<d$ 求和，付 $C d^2 b_d^2$。在 $u\ge s$ 处直接保留 $u b_u^2$。最后 $B_{R,k}=R\sum_LY_L/(\alpha k m_R)$，得到 (3)。

在[牛顿平台](selector.md)的可积纪录上，先固定 $k$，右侧上极限为 $O(1/k)$。事实上 $b_s/b_R\to R/s$，且 $b_u/b_R$ 在固定倍率范围内由轴单调性及共同极限一致控制。在首项 $u<s$ 可先按固定 $k$ 用 $b_u/b_R\lesssim(R/u)^\rho$ 和 $2\rho<3$ 去掉 $u/R$ 趋零的尾部，再代入牛顿比例。

## 极限上的指数界

对固定 $k$，原表的极限是 $D(w^{(k)})$，其中 $D=(1-\lambda)P_A-\lambda P_B$。由 (3) 其方差至多 $C/k$。对光滑紧支实函数 $u$ 另有
$$
          \left|\int w^{(k)} u^2\right|
                                \le C_v k^{-1}\|\nabla u\|_2^2 .
$$
确实在 $v$ 的支撑上，$0<t\le1$ 时，$u(t,\cdot)$ 与 $u(-t,\cdot)$ 的局部二范数都至多 $C_v\|\nabla u\|_2$，由一维迹界和三维 Sobolev 不等式将固定盒内的二次积分交给梯度。两者之差的二范数至多 $\sqrt{2t}\,\|\nabla u\|_2$。因此每个 $w_l$ 的配对至多 $C_v\sqrt l\,\|\nabla u\|_2^2$，求和即得。

这表明 $G^{1/2}w^{(k)}G^{1/2}$ 的算子范数为 $O(k^{-1})$，$G(x)=|x|^{-1}$，因为逆核的能量为 $\|\nabla u\|_2^2/(4\pi)$。上述方差则给特征值平方和 $O(k^{-1})$。将 $D(w^{(k)})$ 的中心化高斯二次型逐轴正交对角化，得对 $|z|\le c_v k$，
$$
                 \log\mathbb E e^{zD(w^{(k)})}\le C_v z^2/k .
$$
由指数尾界及固定 $k$ 的分布收敛即得 (2)。

对新律，固定 $k$ 后的格距极限在同一 $D(w^{(k)})$ 上多出
$$
   k^{-1}\sum_{j=1}^k L\!\left(
                    v(x')\frac{(1-\lambda)a(x_1/l)+\lambda a(-x_1/l)}{l}
                                  \right),\qquad l=2^{-j}.
$$
每项于 $l\downarrow0$ 在二阶均方趋于 $L_\Pi(v)$。用[面上局部时间的二点计算](interface.md#参考占用在面上的极限)即可，这里只在法向平滑，两个面中心的核仍有 $|x'-y'|^{-1}$ 上界。系数相加为一，故得 (1)。

## 变轴后的二次矩至少按间隙的负幂增长

取足够大的固定 $M$ 盖住两端及上面全部窗，采用[条件 Ising 的正质量](moving.md#趋零的正密度) $U_\varphi$，这里取 $\epsilon=2^{-k}$，每个 $k$ 固定时任一满足该页要求的光滑轮廓均可。则存在 $\delta>0$，使
$$
       \liminf_R\liminf_{\mathrm{体积}\to\infty}
                              \mathbb E U_\varphi^2
                                      \ \ge\ c\,2^{\delta k}
                                                                    \tag{4}
$$
对充分大的 $k$ 成立。确实 $L_\Pi(v)$ 非负且一次均值严格为正，由面上的占用一次公式。因此可固定一个小 $t>0$ 使新律下 $B_{R,k}>t$ 的概率下极限有固定正下界。应用[给出变轴后全部垂轴 (1)](moving.md#有限图)，在正侧读 $q_i$，负侧读 $y_i^2$。这些都是原第一实轴的平方，用上面 $d=1$ 的结果。窗只读 $|x_1|>\epsilon$，抹去逐步余弦乘积只付 $o(1)$。
于是该事件在 $U_\varphi$ 权下的质量有正下界，原律概率由 (2) 控制，用 Cauchy 即得 (4)。同理每个固定 $p>1$ 可得 $\mathbb E U_\varphi^p$ 下界 $c_p 2^{\delta(p-1)k}$。

还有一个不取幂次的版本。用相同的正、负侧读数，仍记为 $B_{R,k}$。则
$$
       \lim_{k\to\infty}\lim_R
            \mathbb E[U_\varphi B_{R,k}]
                   =\int_\Pi v(x)(G*f)(x)(G*g)(x)\,d^2 x>0 .
$$
事实上在余图读一根轴的平方，其均值就是实际平方半径除以 $N$。因此正侧均值比 $1/N$ 多 $(1-1/N)T_i$，负侧少 $T_i/N$。将它们乘以带号系数，逐步余弦损失用固定 $k$ 的时间二阶矩和 (2) 所用的[质量逼近](moving.md#趋零的正密度)即可去掉。剩下的桥时间一次矩给出的面上极限就是上式。故若只为排除 W，也可直接尝试对 $U_\varphi$ 与这一个线性振幅差的配对给出趋零估计。
