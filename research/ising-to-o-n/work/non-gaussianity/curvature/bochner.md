# 用一个标量函数的二阶导数检验正曲率

取任意有限维有界实信号 $X$，给出连续报告 $Y_s=sX+W_s$，其中 $W$ 是独立标准布朗运动。对 $s>0$，$p_s$ 是标准化坐标 $x=Y_s/\sqrt s$ 的密度。以下导数全部对 $x$ 取，写
$$
      L_s h=\Delta h+\nabla\log p_s\cdot\nabla h,\qquad
      I_s(h)=\int|\nabla h|^2p_s,\qquad
      \mathcal R_s(h)=
       \frac{\int\|D^2 h\|_{\rm HS}^2p_s-2\int|L_s h|^2p_s}
            {I_s(h)} .
$$
取 $I_s(h)>0$。记 $\mathcal R_s^*$ 为在所有实光滑紧支测试上的上确界。给定一个观测律，只涉及一阶得分 $\nabla\log p_s$ 和测试函数的导数。相较于在全部指定外场上取最大响应，这个检验也要扣掉生成元作用后的平方代价。

## 两个恒等式

令 $C_s(x)=\operatorname{Cov}(X\mid Y_s=\sqrt s\,x)$。分部积分给
$$
 \boxed{\quad
       \mathcal R_s(h)=
        \frac{\int \nabla h^\top(s C_s-I)\nabla h\,p_s
                      -\int|L_s h|^2p_s}{I_s(h)} .
       \quad}                                                       \tag{1}
$$
这是因为 $D^2\log p_s=s C_s-I$，且
$\nabla L_s h=L_s\nabla h+D^2\log p_s\,\nabla h$。在
$\int |L_s h|^2p_s=-\int \nabla h\cdot\nabla L_s h\,p_s$
中代入并再次分部积分即可。允许 $h$ 及前几阶导数有多项式增长，截断到大球再取极限即可。

令 $V$ 为只依赖底层信号和额外独立变量的有界实函数，或为终端时刻 $b$ 的报告 $Y_b$ 的有界实函数。对 $0<s<b$ 取
$$
 h_s(x)=\mathbb E[V\mid Y_s=\sqrt s\,x],\quad
 q(s)=\mathbb E\operatorname{Var}(V\mid Y_s),\qquad I(s)=I_s(h_s).
$$
则
$$
 \boxed{\qquad
     -\frac{dq(s)}{d\log s}=I(s),\qquad
      -\frac{d\log I(s)}{d\log s}=1+\mathcal R_s(h_s).
        \qquad}                                                     \tag{2}
$$
第二式在 $I(s)>0$ 时用。复值时各平方和对实虚分别求和，分式先相加分子及分母再相除。

为证 (2)，在未标准化的坐标写 $u(s,y)=h_s(y/\sqrt s)$，$m(s,y)=\mathbb E[X\mid Y_s=y]$。报告在自身历史下漂移为 $m$，创新布朗运动记为 $B$。由端点充分，$u(s,Y_s)$ 为鞅，因而
$$
   (\partial_s+\tfrac12\Delta_y+m\cdot\nabla_y)u=0,\qquad
       d u(s,Y_s)=\nabla_y u\cdot dB_s .
$$
可直接将 $u$ 的分子分母各写成第二节所用的热核卷积或有界信号的指数积分后验证。分母严格正，$s$ 在 $(0,b)$ 内的紧区间时所需导数有界，常数允许依赖固定维数和输入。又 $D_y m=C_s$，故
$$
      d\nabla_y u(s,Y_s)=D_y^2u\,dB_s-C_s\nabla_y u\,ds .
$$
由 $I(s)=s\mathbb E|\nabla_y u|^2$ 及 Itô 等距先得第一式，再对梯度取平方得
$$
      \frac{dI}{d\log s}
       = I +\int\|D^2 h_s\|_{\rm HS}^2p_s
              -2\int\nabla h_s^\top s C_s\nabla h_s\,p_s .
$$
用 (1) 即得第二式。

## 局部增长率的等价刻画

对任意固定 $0<s<b$，
$$
 \mathcal R_s^*=\sup_{V=\psi(Y_b),\, I(s)>0}
                      \left(-\frac{d\log I(s)}{d\log s}-1\right),
                                                                    \tag{3}
$$
右侧只用有界实终端报告测试。因此 $\mathcal R_s^*\le K$ 等价于全部这些试验的梯度平方在该时刻的对数衰减率不超过 $1+K$。证明上界时对 (2) 的测试作空间截断。下界写
$$
             F_s(y)=\mathbb E\exp(X\cdot y-s|X|^2/2).
$$
给定 $Y_s=y$，$Y_b$ 相对 $y$ 加方差 $(b-s)I$ 的高斯有密度 $F_b/F_s(y)$，故终端测试 $\psi$ 产生
$$
              u(s,y)=\frac{P_{b-s}(\psi F_b)(y)}{F_s(y)},
$$
其中 $P$ 为热核平均。若 $X$ 已中心化，则 $1/F_b$ 有界，直接取 $\psi(y)=e^{\mathrm i k\cdot y}/F_b(y)$，得到
$u(s,y)=e^{-(b-s)|k|^2/2}e^{\mathrm i k\cdot y}/F_s(y)$。非中心输入先将整个报告减去确定漂移 $s\mathbb E X$，不改变测试空间或各比值。

要逼近任一紧支光滑的 $h$，将 $h(y/\sqrt s)F_s(y)$ 作 Fourier 反演。以有限实三角多项式在高斯权下连同前两阶导数逼近它，再除以 $F_s$。具体地先截断 Fourier 积分，再取 Riemann 和，导数至二阶的上界可用 Fourier 系数乘 $(1+|k|)^2$ 的积分控制。$1/F_s$ 及前两阶导数有界，得分至多线性增长，故各积分均收敛。取实、虚部分别线性组合，便得 (3)。$\mathcal R_s^*$ 可由可数稠密测试取上确界，且由 (1) 在任意有限闭精度区间上有一致上界。

## 临界 XY 的必要积分

现在取 $X=(s_i/\sqrt{X_R})_{i\in D}$。若观察固定过去薄盒，用[磁窗附近的两端估计](../speed/curvature.md)，要求同一列有高斯极限与非线性预测差。若观察收缩的壳，用[逆厚度低端](threshold.md)，只须该文前提。分别取
$$
  \begin{array}{c|c|c}
       D & a & e\\ \hline
       \text{固定薄盒} & T_R\to\infty &
                         (\Gamma_R/H)^{4/3} \\
       \text{收缩壳} & c_1/(v\log^{1/3}(3/v)) &
                          v^{-1}(\Gamma_R/H)^{4/3}.
  \end{array}
$$
两种情况均有 $V$ 使 $q(a)\ge c_0$、$q(H)\le C e$，$e\to0$。可在厚度构造中**省去截断**。事实上各壳条件预测 $T_i$ 仍有一致二阶矩，逼近和方差估计只用与 $M_i$ 的平方差及噪声条件独立性。于是 $V$ 可以取为各 $T_i$ 平均后消去独立噪声所得的真自旋函数，它对固定未来磁窗是线性的，每个有限 $R$ 上有界。$h_s$ 由这一个函数决定。

有
$$
   \boxed{\qquad
       \int_a^{2H}(\mathcal R_s^*)_+\,\frac{ds}{s}
            \ge \log(1/e)-\log(H/a)-C .
         \qquad}                                                     \tag{4}
$$
甚至可用上述 $h_s$ 的正部比值替代。由第一式 (2) 可取 $H\le b\le2H$ 使 $I(b)\le C'e$。$I(s)$ 在 $[a,b]$ 上严格正，因若在某一时刻消失，则 $u(s,y)$ 为常数，底层 $V$ 与 $X$ 的联合律给出一份恒为零的中心化 Laplace 变换，故所有时刻预测均为常数，与方差降幅矛盾。于是第二式 (2) 给
$$
       I(s)\le \frac b s I(b)
                    \exp\!\left(\int_a^b(\mathcal R_t(h_t))_+
                                             \frac{dt}{t}\right).
$$
对 $a\le s\le H$ 用 $ds/s$ 积分，左侧 $q(a)-q(H)\ge c_0/2$，右侧积分出至多 $b/a$ 的因子，证明 (4)。

当 $\log\Gamma_R=o(\log H)$，固定薄盒的平均正部至少 $1/3-o(1)$，收缩壳则取 $v=H^{-2/3+o(1)}$ 后至少 $1-o(1)$。特别是把真实报告上任意场方向的最大正曲率换成 (1) 中的梯度方向，并扣除生成元代价，仍有这个下界。尚未证明其反向上界。
