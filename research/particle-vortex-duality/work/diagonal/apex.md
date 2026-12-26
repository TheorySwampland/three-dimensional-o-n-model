# 移动质量尺度和所有整数荷的裸平台

**研究推导，待复核。** 在[全距离行列式](cuttail.md#结论)的同一窗口内取 $g\to0$。先在每个格距取热力学极限。允许一份固定长度的非零整数荷表 $\boldsymbol d$，格点位置可任意移动。记 $H_q=e^{E(q)/(2c)}z(q)$，$p=3/(3+\sigma)$，$C_d,\Delta_d=2C_d,b[d]$ 采用[布朗回路的有限部分与逐点常数](../lattice/fusion.md#逐点常数和全表公式)。$m_d$ 是该层两枚反荷在无穷远的裸配分平台，$G_*=G(0)$。以下对每个固定 $d$ 成立，不要求 $\Delta_d<3/2$。

## 先送无限远距

定义单个电荷的有效价
$$
        D_d(\sigma)=\sum_{l\ge1}\frac{p^l}{l} A_l[d],\qquad
                   c_d=e^{\Delta_d(\gamma_{\rm E}-\log 2)/2}.
$$
$A_l[d]$ 仅按无限格闭路读，不要求在环面上单独放净荷。则
$$
 \boxed{\quad
       -\log\left(e^{d^2G_*/(2c)}\sqrt{m_d}\right)
                           = D_d(\sigma)+o((1+\sigma)^{-4}).
 \quad}                                                            \tag{1}
$$
在每一层固定 $\sigma>0$，让 $q=d(\delta_0-\delta_x)$ 的 $|x|\to\infty$。每个固定 $l$，根点和趋于 $2 A_l[d]$，因为两份 $1-e^{i\Phi_d}$ 对平移根点平方可和，互移无穷远时交叉项消失。由[根点一致界](../lattice/fusion.md#逐点常数和全表公式)及 $p<1$ 可逐长度传递。[角平台](alloy.md#结论)在格距内存在，(1) 遂由[全距离误差](cuttail.md#结论)得到。

当 $\mu=\sqrt{2\sigma}\to0$ 时，
$$
        D_d(\sigma)=b[d]+\Delta_d\log(1/\mu)-\log c_d+o(1).
                                                                    \tag{2}
$$
确实 $A_l[d]=2C_d+O(l^{-\delta})$ 对偶数 $l$ 及某个 $\delta>0$ 成立。余项除 $l$ 后按可和界传递，常数项的级数为 $-C_d\log(1-p^2)$。用 $1-p^2\sim\mu^2/3$ 和所引[常数 (4)](../lattice/fusion.md#逐点常数和全表公式)即得 (2)。特别在冻结 GG 中
$$
      \liminf_N t_N\epsilon/e^2>0,\qquad t_N\epsilon^2\to0
$$
时有
$$
 \boxed{\qquad
       e^{b[d]}\epsilon^{-\Delta_d}
            e^{d^2G_*/(2c)}\sqrt{m_d}
                       \sim c_d\, t_N^{\Delta_d/2} .
 \qquad}                                                           \tag{3}
$$
这里可以令 $\mu=\epsilon\sqrt{t_N}$。常数与[先取连续律的低荷公式 (2)](../lattice/plateau.md#结论)一致。本页的次序和参数窗不同，未由此推出先连续后远距的高荷结论。

## 任意多个分离尺度

取中性 $q=\sum_i d_i\delta_{x_i}$，$r=\min_{i\ne j}|x_i-x_j|\to\infty$，$\mu\to0$。不要求 $\mu r$ 有正下界，也不要求 $\max |x_i-x_j|/r$ 有上界。对互异实点表 $a$ 置
$$
       I_{\boldsymbol d}(a)=\int_0^\infty e^{-u/2}
          \left[J_{\boldsymbol d}(a/\sqrt u)-\sum_i C_{d_i}\right]
                                                            \frac{du}{u},
$$
$J_{\boldsymbol d}$ 为[单位时间桥](../lattice/fusion.md#布朗回路的有限部分)。则
$$
     \boxed{\quad
         H_q=(1+o(1))\exp[-I_{\boldsymbol d}(\mu x)]
                  \prod_i \{c_{d_i} e^{-b[d_i]}\mu^{\Delta_{d_i}}\}.
       \quad}                                                       \tag{4}
$$
这里的 $o(1)$ 是乘法误差，即使 $I_{\boldsymbol d}(\mu x)$ 沿所选序列无界亦然。真实 $z(q)$ 恢复全部交叉 Coulomb 项。特别当 $\mu r\to\infty$，
$$
         z(q)=(1+o(1))
            \exp\left(-\frac1c\sum_{i<j}d_i d_j G(x_i-x_j)\right)
                                              \prod_i\sqrt{m_{d_i}} .
                                                                    \tag{5}
$$
因为[根点的远端估计 (2)](../lattice/fusion.md#布朗回路的有限部分)给 $|I_{\boldsymbol d}(\mu x)|\le C(\mu r)^{-1/2}$。第 (5) 式没有把交叉项的格点 Green 核任意换成连续核。

**证明。** 从[格点公式](cuttail.md#结论)的 $\mathcal D_\sigma(q)$ 减去各 $D_{d_i}(\sigma)$。奇数长度全为零，用[多荷桥比较](../lattice/fusion.md#逐点常数和全表公式)替换余项，在 $l=2k$ 得
$$
        \sum_{k\ge1}\frac{p^{2k}}k
             \left[J_{\boldsymbol d}
                   \left(x/\sqrt{2k/3}\right)-\sum_i C_{d_i}\right]+o(1).
$$
因固定长度的格点交叉项与连续交叉项都趋零，逐长度误差再除 $k$ 后有可和界，所以任意位置共同成立。将 $p^{2k}$ 换成 $e^{-\mu^2 k/3}$，代价至多 $C\mu^4\sum_k e^{-c\mu^2 k}=O(\mu^2)$。将求和改为从一到无穷的积分时，按[对数尺度连续界 (6)](../lattice/fusion.md#逐点常数和全表公式)，每个 $[k,k+1]$ 误差至多 $C k^{-5/4}$。指数项的变化另用 $\mu^2 e^{-c\mu^2 k}\le C/k$。固定 $k$ 时误差都趋零，仍可逐项传递。最后补 $[0,1]$ 由根点远端界只付 $C r^{-1/2}$。换元 $u=2\mu^2 k/3$ 得 $I_{\boldsymbol d}(\mu x)$，合 (1)–(2) 证明 (4)–(5)。

以冻结 GG、互距至少固定 $\delta>0$ 的物理位置 $y_i=\epsilon x_i$ 为例，按逐点减自能记
$$
   S_{N,t_N}(q)=
        e^{G_*\sum_i d_i^2/(2c)}
                        z(q)\prod_i e^{b[d_i]}\epsilon^{-\Delta_{d_i}} .
$$
在 (3) 的同一范围，(5) 给
$$
    t_N^{-\sum_i\Delta_{d_i}/2}S_{N,t_N}(q)
       =(1+o(1))\,\prod_i c_{d_i}\,
           \exp\left[-\frac{\pi}{e^2}
                      \sum_{i<j}\frac{d_i d_j}{|y_i-y_j|}\right].
$$
因为 $G(x)=1/(4\pi|x|)+O(|x|^{-3})$，当前几何下除以 $c$ 的余项一致趋零。允许点距任意大。这里只用互异点，不在对角线上构造高荷场的正概率分布。
