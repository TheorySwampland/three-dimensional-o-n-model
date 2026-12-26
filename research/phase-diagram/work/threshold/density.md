# 一条贯通路在固定层的命中密度判别有序

研究推导，待复核。固定三维最近邻零场、有限 $N\ge2$，沿[柱上的一荷](cylinder.md#柱上的恒等式)先取时间两端送远的极限，再沿全部偶宽 $L\to\infty$。$D=L^2$。$p_L$ 是一条普通贯通开迹命中一枚给定内点的概率，或者说该层上访问过的不同点数均值除以 $D$。

在有序点取沿 $X$ 方向的定向态 $\nu_X$，$Y\perp X$。则
$$
   \boxed{\qquad
       \lim_L p_L=
       \begin{cases}
          \nu_X(X_0^2-Y_0^2),&m_*(\beta)>0,\\
          0,&m_*(\beta)=0 .
       \end{cases}
       \qquad}                                                      \tag{1}
$$
第一项至少为 $m_*(\beta)^4$，见[同址二荷](../../../ising-to-o-n/work/phase-diagram/loop.md)。在零磁化点可取
$$
             p_L\le C L^{-\kappa},\qquad
                    \kappa=2\alpha/(1+\alpha),                     \tag{2}
$$
其中 $\alpha$ 用[实场幂](../sampling/sparse.md)，例如 $3/61$。在 $N\ge4$ 时也可取任意 $\kappa<4\cdot31/642$ 的正值。本页不假设该温度处一荷能量 $E_L$ 趋零。条件在先取无限时间柱后使用，不能直接把该层换成立方环面上的固定绕数或无条件的贯通事件。

## 一个实首向量

用 $T$ 表示一层转移，两端各含一半层内作用，记 $\Omega,\lambda_0$ 为正单位真空及其首值。设 $\Psi_X$ 是均匀端面磁窗沿 $X$ 插入所选的一荷实单位首向量，即两种相反荷首向量的归一化实组合，本征值为 $\lambda_1$。确实端插入非零投影到各自的单重首态，见[转移首态](../../../ising-to-o-n/work/continuity/charge-face.md#转移和接触直线)。平方密度 $|\Psi_X|^2$ 的单点边缘相对于球面先验恰为
$$
                        1-p_L+N p_L X_i^2 .                        \tag{3}
$$
在有限时间柱只须把分子分母同时改用 $A_X B_X$ 插入。根自旋给定为 $s$ 后，该插入的条件均值是 $(G-C_i)/N+C_i(s\cdot e_X)^2$，由转动不变性和[过根式](cylinder.md#柱上的恒等式)。未给定时为 $G/N$。两端送远得到 (3)。这里直接读实组合，尤其在 $N=2$，单独复首向量的模平方会把 (3) 中的方向消掉。

因此在此实首向量下
$$
       \langle X_i^2\rangle_X-1/N
             =\frac{2(N-1)}{N(N+2)}p_L .
                                                                    \tag{4}
$$
若改读 $X_i^2+Y_i^2$，系数为 $2(N-2)/(N(N+2))$。

## 零磁化点

记 $F$ 为层上某种中心化单点平方读数的和，$P_L(s)$ 为每个格点加该读数乘 $s$ 的无限时间柱增压。由一荷首态试验，
$$
 \begin{aligned}
     D P_L(s)
          &=\log\|T^{1/2} e^{s F}T^{1/2}\|-\log\lambda_0\\
          &\ge -E_L+\log\langle e^{s F}\rangle_X
              \ge -E_L+s\langle F\rangle_X .
 \end{aligned}                                                       \tag{5}
$$
$E_L$ 一致有界，可用[一荷质量](../../../ising-to-o-n/work/continuity/charge-mass.md#定理)。对 $0<s\le1$，用相同柱平铺大周期盒，跨边作用有界，得到 $P_L(s)\le P_\infty(s)+C/L$。$F$ 用单个 $X_i^2-1/N$ 的和时，由[易轴压强 (4)](../anisotropy/pressure.md#两个接触方向)，$P_\infty(s)\le C s^{1/(1-\kappa)}$。$N\ge4$ 时用 $X_i^2+Y_i^2-2/N$ 及[易平面压强 (1)](../centerstep/join.md)。在 (5) 取 $s=L^{-(1-\kappa)}$，用 (4) 即得 (2)。

## 有序点

记 $\pi_L=\Omega^2\,d\sigma$，$M_L$ 为单层均值，$n_L=M_L/|M_L|$，退化处任取。由[全部偶宽方向投影 (1)](../doubling/even.md)，有
$$
            \|\Psi_X/\Omega-\sqrt N\,n_L^X\|_{L^2(\pi_L)}\to0
$$
允许整体换号。确实在固定正的面积时间上，转移幂在迹范数下趋于作用于 $n_L$ 的球面热半群。在 $X,Y$ 平面角频率一、关于 $Y$ 反号为偶的实空间，上述极限算子的首值单重，首向量正是 $\sqrt N\,n_L^X$，其余值有固定间隔。谱投影收敛给出断言。

记 $m=m_*(\beta)>0$。真空下单层均值长度趋于 $m$，且与同一层的 $r$ 方窗均值在 $L\to\infty$ 后 $r\to\infty$ 的二阶差趋零，见[低能向量的层长](../doubling/filter.md)。因此计算乘 $N(n_L^X)^2$ 的固定点矩时可先用 $N(M_r^X/m)^2$。真空的局部极限是[平移与内部不变的均匀混合](../../input/README.md#哪些温度必须分清)，每个定向分支中方窗均值趋于 $mn$。所以令 $a=\nu_X(X_0^2-Y_0^2)$，有
$$
       \lim_L \langle X_i^2\rangle_X
             =\int N n_X^2\left(\frac{1-a}{N}+a n_X^2\right)d\omega(n)
             =\frac1N+\frac{2(N-1)}{N(N+2)}a .
$$
$\omega$ 是单位球面概率。与 (4) 比较即得 (1)。这给[过根与绕根的变温分解](cylinder.md#发散点附近)一个区分有序和零磁化的量，但还缺两者随温度的联动估计。
