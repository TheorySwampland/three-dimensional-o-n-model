# 确定性逆热流所需的尾率

**条件定理，待复核。** 采用[连续移动参数](../sampling/analytic.md)、[虚轴反演](../sampling/speed.md#一枚紧支测试)及[稠密格架上的真试验](../pulse/gaussian.md)。按后者全部输入假设 W。这里改用确定性逆热流。以下概率是在同一个标准高斯初值上沿常微分方程演化，和创新布朗路径的联合律不同。

## 时钟和结论

取[四份高斯报告](../pulse/simplex.md#一套固定窗)中的 $n=O(l^3)$ 维原信号，三形式 $\omega$，以及有正下界的三次平移配对。将信号按下节的方式在半径 $C l^{3/2}$ 外光滑截断，记为 $S$。对 $0\le t\le1$ 写
$$
    \mu_t=\mathcal L(tS+Z),\quad
    m_t(y)=E[S\mid tS+Z=y],\quad C_t(y)=\operatorname{Cov}(S\mid tS+Z=y),
$$
$Z$ 为独立标准高斯。用同分布的标准高斯作为初值，解
$$
          \dot Y_t=m_t(Y_t),\qquad Y_0\sim\gamma_n.
$$
令 $\Lambda_4(C)$ 表半正定矩阵最大的四个特征值之和，定义
$$
             V=2\int_0^1t\,\Lambda_4(C_t(Y_t))\,dt .               \tag{1}
$$
这采用与[布朗时钟](../sampling/speed.md#路径与必要条件)相同的剂量单位 $d(t^2)$。若磁场不共形，有常数 $c>0$，对任意固定 $\epsilon>0$ 及全部 $0\le u\le c l$ 满足
$$
 \boxed{\qquad
      \Pr(V\ge u)\ \ge\ l^{-C_\epsilon} e^{-(1+\epsilon)u/2}.
       \qquad}                                                     \tag{2}
$$
另有仅使用**实际四维伸长**的端点判据，见下文。特别若在这一固定设计的一列 $l$ 上，有 $u_l\le c l$，$u_l/\log l\to\infty$，以及某个固定 $\delta>0$ 满足
$\Pr(V\ge u_l)\le e^{-(1/2+\delta)u_l}$，则得共形。为不依赖未知的 $c$，可只取 $u_l=o(l)$。目前未取得所需上尾。

## 截断及平移链

记截断前的信号为 $S_0$。设计为固定规格、局部有界重叠的磁窗。由[体窗压强 (1)](../comparison/source.md)，$\rho=3/(3-\Delta)<2$，
$$
            \log E e^{a\cdot S_0}\le C\sum_j |a_j|^\rho .
$$
因此对任意固定 $b>0$ 有 $E e^{b|S_0|^2}\le e^{C_b n}$，取额外标准高斯 $g$，代入 $a=\sqrt{2b}\,g$ 积分即可。故在 $C l^{3/2}$ 内不动、在 $2C l^{3/2}$ 外置零的光滑径向截断只改动 $O(e^{-c l^3})$ 概率，$C$ 取充分大。截断也随物理平移微分。用[平移弱矩](../hodge/band.md#两端都用弱矩)、原信号速度的固定阶矩与 $\omega,d\omega$ 的统一多项式界，仍有
$$
     |b_*|\ge c_*,\quad b_*=\tau E_Z[( (S+Z)^*\omega)_0(e_1,e_2,e_3)],
                 \qquad \|d\omega\|_{2,\mu_1}\le e^{-c_* l}.
                                                                    \tag{3}
$$
$\tau$ 为[三次伸缩常数项](../separated/sensor-cycle.md#平移与三次交错)的一个固定实分量，星号对真信号共同平移取拉回，$Z$ 不动。

记 $U$ 为 $S$ 沿三个平移的速度外积。用 $a_t$ 表三向量密度，$c_t$ 表四向量密度，对光滑紧支测试分别取
$$
 \begin{aligned}
      \langle a_t,\eta\rangle_{\mu_t}
            &= t^3\tau E_Z[\eta(tS+Z)(U)],\\
      \langle c_t,\beta\rangle_{\mu_t}
            &= t^3\tau E_Z[
                 \beta(tS+Z)((S-m_t(tS+Z))\wedge U)].
 \end{aligned}
$$
特别 $a_0=c_0=0$，$a_t$ 消去准确形式。对每个固定 $p\in(1,\infty)$ 及非负整数 $j$，
$$
             \|\nabla^j a_t\|_{p,\mu_t}
                   +\|\nabla^j c_t\|_{p,\mu_t}
                          \le C_{p,j} l^{C_{p,j}} t^3.             \tag{4}
$$
事实上密度以 $h_t(y)=E e^{t y\cdot S-t^2 |S|^2/2}$ 作分母。$a_t$ 分子为 $t^3\tau[U e^{t y\cdot S-t^2 |S|^2/2}]$，$c_t$ 还多一枚楔入的 $S-m_t(y)$。固定 $l$ 后可微分到任意阶，因为信号截后有界且平移速度有全部固定阶矩。每次微分给乘法项 $t S$、后验均值或更高阶后验矩，均有确定多项式界。用 $\mu_t$ 下 $p/(p-1)$ 阶测试，先对额外高斯取均值，再对 $\tau$ 用严格在一与该指数之间的弱矩，留出速度所需的固定矩。逐分量求和至多多付固定幂，得到 (4)。

## 确定性演化和源项

令 $L=\partial_t+m_t\cdot\nabla$，$A_t^{[j]}$ 为 $D m_t=t C_t$ 分别作用于 $j$ 个向量槽后求和，$H_t$ 为 $\mu_t$ 下外微分的伴随，即负散度加内乘 $y-t m_t(y)$。对普通标量测试直接求导知 $\mu_t$ 解速度 $m_t$ 的连续性方程。该速度有界且全局 Lipschitz，故 $Y_t$ 的律是 $\mu_t$。对任意 $0\le s\le t\le1$，$Y_t$ 到 $Y_s$ 的逆流映射导数算子范数至多一，因为两条正向解的距离平方导数非负。

现有
$$
   (L-A_t^{[3]})a_t=H_t c_t,\qquad
         (L-A_t^{[3]})H_t=H_t(L-A_t^{[4]}).                       \tag{5}
$$
对首式，直接把三形式测试沿 $(t,v)\mapsto t S(v)+Z$ 拉回，$v$ 为三个物理平移参数。关于 $t$ 的导数给
$d\eta(tS+Z)(S\wedge t^3 U)$，以及三个公共平移导数，后者在 $\tau$ 下为零。按连续性方程的向量传输，速度 $m_t$ 的 Lie 导数则给
$d\eta(tS+Z)(m_t(tS+Z)\wedge t^3U)$，其余为准确项。作差即得第一式。第二式由 Lie 导数与 $d$ 交换，按真实密度取对偶得到。

对复数 $w$，解四向量和三向量的零初值方程
$$
 \begin{aligned}
     L B_t(w)&=w A_t^{[4]}B_t(w)+c_t,\\
     L D_t(w)&=w A_t^{[3]}D_t(w)+A_t^{[3]}a_t
                     +(H_t A_t^{[4]}-A_t^{[3]}H_t)B_t(w).
 \end{aligned}                                                     \tag{6}
$$
按 (5) 直接得
$$
                    (1-w)D_t(w)=a_t-H_t B_t(w).                    \tag{7}
$$
沿确定性流求解，对每个 $l$，所有矩阵系数有界，因而解及所用的一阶空间导数关于 $w$ 为整个函数。第二式中 $H_t A_t^{[4]}$ 作用于整个乘积。

## 虚轴和支撑

沿给定样本，由 $A^{[k]}$ 非负自伴，方程 $\dot U=w A_t^{[k]}U$ 在 $[s,t]$ 上的基解范数至多
$$
          \exp\left((\Re w)_+\int_s^t r\Lambda_4(C_r(Y_r))\,dr\right),
                          \qquad k=3,4 .
$$
对 $B_t(w)$ 的积分解以末位置 $Y_t$ 求一次导数时，较早位置的导数至多一。导数落在基解上会插入一次 $w\nabla A_r^{[4]}$，左右两段的时间区间不重叠。再对第二式求解，先用四次后用三次，各段时间仍不重叠。故逐样本置 $f(w)=D_1(w)(Y_1)\cdot\omega(Y_1)$，有
$$
         |f(w)|+|B_1(w)(Y_1)|
             \le P(1+|w|)\exp\left((\Re w)_+ V/2\right),\qquad
                          \|P\|_p\le C_p l^{C_p}                   \tag{8}
$$
对每个固定 $p>1$ 成立。这里 $P$ 可由固定多项式乘上
$$
        \left(1+\sup_{0\le t\le1}|Y_t|\right)
         \left(1+\int_0^1
             (|a_t(Y_t)|+|c_t(Y_t)|+|\nabla c_t(Y_t)|)\,dt\right)
$$
取得。因速度有界，(4) 和积分三角不等式保证上述矩。固定表上对偶积分的分部积分可先截到大球，用 (8)、$\nabla B$ 的同一估计及高斯尾去截断。

取非负非零光滑 $\psi$ 支在 $(0,1)$，以[虚轴反演](../sampling/speed.md#一枚紧支测试)的 $\mathscr I_{u/2}$ 作用在 (8) 中的 $f$ 上。若 $V<u$，移到 $\Re w\to+\infty$ 得零，故
$$
               |\mathscr I_{u/2}(f)|\le C_\psi P\mathbf1_{\{V\ge u\}}.
$$
由 (3)、(7)、(8)，在虚轴上
$|(1-w)E f(w)-b_*|\le C l^C(1+|w|)e^{-c_* l}$。因而
$$
 E\mathscr I_{u/2}(f)
        =b_* e^{-u/2}\int_0^1 e^{-r}\psi(r)\,dr
                                       +O(e^{-c_*l/2}).
$$
在 $u\le c l$ 取 $c$ 充分小，再对 $P$ 用 Hölder，指数 $p=(1+\epsilon)/\epsilon$，即得 (2)。

## 与终端同时出现的实际伸长

记 $J$ 为初值到末值的导数，$W_4=\|\bigwedge^4 J\|$。逐样本有
$$
                     1\le W_4\le e^{V/2}\le e^{C l^3}.
$$
后一步因 $\sum\lambda_i(C_t)\le E[|S|^2\mid Y_t]\le C l^3$。$w=1$ 时 (6) 中的基解正是实际雅可比的外幂。每一正向子段都不减任一向量的模，故其最大四维伸长不大于 $W_4$。于是
$$
      c_*\le
          |\langle B_1(1),d\omega\rangle_{\mu_1}|
           \le E\left[ W_4\,|d\omega(Y_1)|
                           \int_0^1|c_t(Y_t)|dt\right].            \tag{9}
$$
取 $c'>0$ 充分小，由 (3)、(4) 和 Cauchy，$\log W_4\le c'l$ 的部分至多 $C l^C e^{-(c_*-c')l}$。按 $\log W_4$ 的整数部分分层，只有 $O(l^3)$ 层。因此对每个固定 $\epsilon>0$，至少存在一层 $c'l-1\le j\le C l^3$，有
$$
 \Pr\{\log W_4\in[j,j+1),\,
                 |d\omega(Y_1)|\ge l^{-C_6}e^{-j}\}
                   \ge l^{-C_\epsilon} e^{-(1+\epsilon)j}.          \tag{10}
$$
确实保留层的 (9) 贡献至少固定负幂，再用 (4) 舍去小于所列门槛的终端值，最后用全局逐点上盖和 Hölder。门槛随 $j$ 变化，若 $j\gg l$，(10) 并未要求末点在 $|d\omega|$ 的固定负幂水平以上。(2) 在整个线性区间成立，用的是 (7) 的配对，不能将其中 $V/2$ 直接换为 $\log W_4$。
