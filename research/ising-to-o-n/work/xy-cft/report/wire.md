# 任意两组原角的首荷核有一项主积

**有限图定理，研究推导待复核。** 零场自由铁磁 XY，端区 $A,B$ 为任意两组不交非空顶点。不限制端区大小或内部角型。用两端分别锁为一个自由方向的第 $j$ 次相对角谐波 $\tau_j$。在全部真角的联合密度中，固定首荷的两只因子各自只须给另一端接线。误差由 $\tau_2/\tau_1$ 控制。这里使用[双角的 Gram 展开](../risk/transport.md#单个增压导数的正定核)，对第二份角留下零相位，可以不展开任意端读数的 Fourier 级数。

## 任意模板与两端接线

每组各取一个根，记 $a,b$ 为端内相对根的角表，根的偏移为零。给定模板，两端各自统一加 $\theta_A,\theta_B$，与其余角一起对归一 Haar 概率积分，记
$$
  C_j(a,b)=\int e^{\mathrm i j(\theta_A-\theta_B)}e^{H_{a,b}(\theta)}
                                      \,d\theta,\qquad
  H_{a,b}=\sum_e J_e\cos(l_e\cdot\theta+\eta_e(a,b)).
$$
这里 $l_e$ 为端内各点代入同一个根角后的整数关联行，$\eta_e$ 为端内偏移差。可保留全部端内边。各模板逐点用 Haar，令
$$
   L(a)=\int C_0(a,b)\,db,\quad
   R(b)=\int C_0(a,b)\,da,\quad
   Z=\int L(a)\,da=\int R(b)\,db .
$$
模板的真实边缘积为 $dQ=L(a)R(b)\,da\,db/Z^2$。置
$$
   k_j(a,b)=\frac{Z C_j(a,b)}{L(a)R(b)},\quad
      \rho=k_0,\quad K=\rho(0,0),\quad
      \tau_j=C_j(0,0)/C_0(0,0).
$$
两份完整真角边缘积还要在 $Q$ 上补两个独立公平根角。相对于它，真实联合律的密度 $p$ 对相对根角的第 $j$ 个系数即为 $k_j$，即用 $e^{\mathrm i j(\theta_A-\theta_B)}$ 积分。$\rho\,dQ$ 为真实模板联合律。

令 $u_j(a)=k_j(a,0)$、$v_j(b)=k_j(0,b)$，对 $j\ge1$、$\tau_j>0$ 令
$$
                  M_j(a,b)=\frac{u_j(a)v_j(b)}{K\tau_j}.
$$
若 $\tau_1=0$，两组无正强度路径相连，原律已独立。否则所有 $\tau_j>0$。有
$$
 \boxed{\quad
  \int\frac{|k_j-M_j|^2}{\rho}\,dQ
      \le 2\frac{\tau_{2j}}{\tau_j^2}\left(1-\frac1K\right).
 \quad}                                                             \tag{1}
$$
分母是原来的模板联合密度，可以很小。特别在 $0<\tau_1\le 1/4$ 时
$$
 \boxed{\begin{aligned}
      \|k_1-M_1\|_{L^1(Q)}&\le C\tau_2/\tau_1,\\
      \|k_1/\rho-M_1\|_{L^2((1+\rho)dQ)}
                    &\le C\left(\tau_2/\tau_1+\tau_1\sqrt{\tau_2}\right),\\
                \|u_1\|_\infty,\ \|v_1\|_\infty &\le K\tau_1 .
 \end{aligned}}                                                     \tag{2}
$$
$u_j,v_j$ 只用各侧的模板，在各根补以适当的单位相位后就是整角上的相反荷函数。$k_1/\rho$ 则是给定两个模板以后相对根角的首荷。与[中间真表的积分分解](../risk/relay.md)相比，这里只留一个乘积。

## 两种频率在同一实内积表中

取模板的实提升。对重数 $n=(n_e)$ 及整数 $m$ 定义复向量
$$
   W_m(a,b)_n=
      \left(\prod_e\frac{(2J_e)^{n_e}}{n_e!}\right)^{1/2}
          \int e^{\mathrm i m(\phi_A-\phi_B)}
                      \prod_e\cos^{n_e}(l_e\cdot\phi+\eta_e(a,b)/2)
                                           \,d\phi .
$$
向量平方可和。以下点乘按双线性计算，$\overline W_m=W_{-m}$。对 $m,h$ 同奇偶，
$$
 \begin{aligned}
  W_m(a,b)\cdot W_h(a',b')
      ={}&C_{(m+h)/2}\big((a+a')/2,(b+b')/2\big)\\
       &{}\times C_{(m-h)/2}\big((a-a')/2,(b-b')/2\big).
 \end{aligned}                                                       \tag{3}
$$
确实先求和，用两倍余弦乘积变成和、差两份作用，变量 $\phi+\psi,\phi-\psi$ 仍有积 Haar 律。两份荷均为整数，积分拆开。由绝对收敛可直接交换求和与积分。

令 $D=W_0(a,b)-W_0(a,-b)$，反转时对实提升取负。则
$$
 \begin{aligned}
  W_{2j}(a,b)\cdot D
        &= C_j(a,b) C_j(0,0)-C_j(a,0) C_j(0,b),\\
  \|W_{2j}(a,b)\|^2&=C_0(a,b) C_{2j}(0,0),\\
  \|D\|^2&=\big[C_0(a,b)+C_0(a,-b)\big]C_0(0,0)
                                    -2 C_0(a,0)C_0(0,b).
 \end{aligned}                                                       \tag{4}
$$
这里第一行是字面上的行列式。第三行在 $da\,db$ 下的积分等于 $2Z C_0(0,0)(1-1/K)$，特别 $K\ge1$。以第二、三行对第一行作 Cauchy，除以 $C_j(0,0)^2 C_0(a,b)Z$ 积分，恰为 (1)。

## 正交固定只计二荷

[任意相位的比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)给
$$
            |k_j|\le \rho\tau_j,\quad |u_j|\le u_0\tau_j,
                         \quad |v_j|\le v_0\tau_j .
$$
又 $0<u_0,v_0\le K$。例如 $u_0$ 是在 $B$ 内作自由接线前后 $A$ 端的密度比，最大值在 $A$ 全对齐时取得，见[增边时的对齐极值](../../ising-ii/annulus/twist.md#增边只需检查对齐的观测)。两项在各自边缘的均值都为一。因此 $|M_j|\le K\tau_j$。

由[正交钉扎](../../ising-ii/annulus/twist.md#正交钉扎的负比较)，在两端全对齐、根角相差 $\pi/2$ 时，$p$ 不超过一。由[二端角谐波的对数凹性](../../os/terminal.md#两个方向的比较)，$\tau_{j+1}\le \tau_1\tau_j$。故 $\tau_1\le1/4$ 时
$$
    1\ge K\left(1+2\sum_{l\ge1}(-1)^l\tau_{2l}\right)
       \ge K\left(1-\frac{2\tau_2}{1-\tau_1^2}\right),
         \qquad 1\le K\le1+C\tau_2.                                \tag{5}
$$
代入 (1)，用 $\int \rho\,dQ=1$ 得 (2) 第一行。这一处保留了 $\tau_2$ 本身。

为证明第二行，令 $q=u_0v_0/K$，$d=\rho(a,b)+\rho(a,-b)-2q$。由 (4) 或在 (1) 的点态证明中取 $j=0$，
$$
      |\rho-q|^2\le\rho d,\qquad
      \int d\,dQ=2(1-1/K).
$$
计算第二项用了 $R(-b)=R(b)$。于是 $\int(\sqrt\rho-\sqrt q)^2dQ\le C\tau_2$。又 $\int|q-1|dQ\le C(K-1)$，因为 $q\le K$、均值为 $1/K$。因此
$$
                         \int(\sqrt\rho-1)^2 dQ\le C\tau_2.          \tag{6}
$$
利用
$$
 \begin{aligned}
     \left|\frac{k_1}{\sqrt\rho}-M_1\sqrt\rho\right|
       &\le |k_1-M_1|/\sqrt\rho+
                     |M_1|\,|1-\rho|/\sqrt\rho\quad(\rho\ge1/2),
 \end{aligned}
$$
在 $\rho\ge1/2$ 上由 (1)、(6) 及 $|M_1|\le K\tau_1$ 即得带 $\rho$ 的平方积分界，无权项至多两倍。其余部分测度至多 $C\tau_2$，两项一致为 $O(\tau_1)$。这就得到 (2)。

## 整张表的有界测试

若只看荷一，(1) 直接控制任意两端有界函数的配对，甚至可先对联合真角测试取上确界。具体地，对模至多一、分别为相反一荷的 $F,G$，取
$$
          F=e^{\mathrm i\theta_A}F_0(a),\qquad
          G=e^{-\mathrm i\theta_B}G_0(b).
$$
以 $Q_A,Q_B$ 表模板边缘，有
$$
     \left|E FG-\frac{\int F_0 u_1dQ_A\int G_0 v_1dQ_B}{K\tau_1}\right|
                   \le C\,\tau_2/\tau_1 .                           \tag{7}
$$
以上仍取 $0<\tau_1\le1/4$。只要一端模至多一，另一端可以用真实边缘下二阶单位球。事实上由 (1) 及 $\int\rho(a,b)\,dQ_A(a)=1$ 有
$$
 \left\|E[F\mid s_B]
         -\frac{e^{\mathrm i\theta_B} v_1(b)}{K\tau_1}
                       \int F_0 u_1dQ_A\right\|_2
                  \le C\,\tau_2/\tau_1 .                            \tag{8}
$$
未同时把两端都换成二阶单位球。在有限支撑上由自由盒穷竭得到同一结论。若保留无限外部，可先取逐渐扩大的有限外表。在一只完整分隔层以外的角只用本侧私有核补齐时，内端预测已只读分隔层，直接对该层使用 (8) 即可。
