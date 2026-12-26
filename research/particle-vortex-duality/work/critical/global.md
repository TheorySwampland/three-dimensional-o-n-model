# 用同一条真流恢复整个内部旋转

**研究推导，待复核。** 取[完整实时间重构](reconstruct.md#结论)，另用[受控长度内部](horizon.md#两个长度)给出的全部 $F(u)\le C u$。记 $U(\theta)=e^{i\theta Q}$ 为按磁点数作用的真空酉群。以下还适用于任何有相同谱界、能量界与[局域荷交换子](operator.md#结论)的联合 Wightman 律。

## 对数尺度的平均

取实 $g\in C_c^\infty(-1,1)$，$\int g=1$，实空间窗 $\chi$ 光滑紧支，半径四的圆盘内等于一。置
$$
    Q_R=j^0(R^{-1}g(t/R)\chi(x/R)),\qquad
         \bar Q_N=\frac1N\sum_{j=N}^{2N-1} Q_{2^j}.
$$
各次读数用[本质自伴闭包](operator.md#结论)，和式先按同一光滑测试取闭包。则
$$
 \boxed{\qquad
      \bar Q_N\ \xrightarrow{\ \mathrm{强预解}\ }\ Q,\qquad
       e^{i\theta\bar Q_N}\longrightarrow U(\theta)
              \quad\text{强收敛，对 }\theta\text{ 紧集一致}.
     \qquad}                                                        \tag{1}
$$
对任一局部 Wightman 多项式真空向量 $v$ 以及整数 $q\ge0$，还有
$$
            \|(1+H)^q(\bar Q_N-Q)v\|\le C_{q,v}N^{-1/2}
$$
对充分大的 $N$ 成立。这里用的是多个尺度的平均，不主张单个 $Q_R$ 在临界归一有强极限。

## 单腿的谱估计

[零质量留数为零的谱式](weyl.md#把局部电荷移到外区)给法向单腿正谱
$$
        d\sigma(m)\,\frac{|p|^2\,d^2 p}
                          {(2\pi)^2\,2\sqrt{|p|^2+m^2}},
        \qquad \sigma([0,a])\le 2 F(a)\le C a .
$$
右边用于任意 $a>0$。令 $\omega=\sqrt{|p|^2+m^2}$。在该谱上 $Q_R\Omega$ 的测试因子为
$R^2\widehat g(R\omega)\widehat\chi(Rp)$，允许改变 Fourier 符号。因此对 $1\le R\le S$，
$$
 \left|((1+H)^q Q_R\Omega,(1+H)^q Q_S\Omega)\right|
                                 \le C_q (R/S)^2 .                 \tag{2}
$$
确实将 $R$ 因子的两枚 Fourier 窗用上确界，$S$ 因子的快降支付 $(1+\omega)^{2q}$，还可留下任意固定次的 $(1+S|p|)^{-1}$ 和 $(1+Sm)^{-1}$。动量积分至多 $C S^{-3}$，质量积分至多 $C/S$，再乘 $R^2 S^2$ 得 (2)。同理
$$
              \|(1+R H)^q Q_R\Omega\|\le C_q                      \tag{3}
$$
对所有 $R>0$ 一致。

由 (2) 对二进尺度求和即有真空的 $N^{-1/2}$ 界。若 $v=A\Omega$，$A$ 为固定紧支确定荷的多项式，充分大 $N$ 时每个 $Q_{2^j}$ 都在 $A$ 上按 $Q$ 精确作用，故
$$
                      (\bar Q_N-Q)A\Omega=A\bar Q_N\Omega .
$$
用[能量图估计](operator.md#结论)即得任意固定图范数的断言。确定荷的局部多项式词张成 $Q$ 的核心，因为它们在各本征空间中分别稠密。对这样的 $v$ 可直接用谱定理
$\|(e^{i\theta\bar Q_N}-U(\theta))v\|\le|\theta|\|(\bar Q_N-Q)v\|$
再按稠密性传到全空间。酉群 Laplace 积分给强预解收敛。

## 动态测量的平均磁能

在同一份[多尺度质量选择](horizon.md#两个长度)上，有对所有 $R>0$ 及单位向量 $v$ 的型界
$$
          \min\{ |(v,Q_R v)|^2, |(v,Q_R v)|^{3/2}\}
                             \le C R\|H^{1/2}v\|^2 .               \tag{4}
$$
先对 $\mathcal D_\infty$ 读矩阵元，再延到有限能量型域。用 $R L$ 的物理单位重复[法向流一次导数](operator.md#法向流只需一次导数)，实剂量 $z$ 改为复剂量，静态板宽记为 $u$。只须在物理预极限选与 $RL$ 可比的 $a\in d\mathbb N$，因 $T/L\to\infty$，最终有 $D_a\le A$，尺度常数共同。于是板 $K_z(u)$ 在 $|z|\le s$ 的范数至多 $e^{C u\Phi(s)}$，零点为 $e^{-uRH}$，一次导数按正时间积分读到 $-j^0(0,\chi(\cdot/R))$ 的型。归一一致是因为 $Z_R(e_\tau\mathbf1_{(0,u)}\chi)$ 的物理时间积分前恰有 $1/R$。

如[磁通剖面](array.md#有限能量的磁通剖面)，对
$e^{C u\Phi(s)}-(v,K_z(u)v)$ 用非负实部的导数界。只在实参数零的一次导数上送极限即可，不需要整个 $K_z$ 收敛。具体先对正侧稠密词的矩阵元传不等式，右端为 $2(e^{Cu\Phi(s)}-(v,e^{-uRH}v))/s$，一次插入已由板界传递。固定 $u$ 后延到全空间，再对有限能带向量送 $u\downarrow0$，得
$$
        |s(v,j^0(0,\chi(\cdot/R))v)|
                          \le 2R\|H^{1/2}v\|^2+C'\Phi(s).
$$
能量型连续延拓及压缩一致性由此界给出。对 $v$ 作任意实时间平移，能量不变。按 $R^{-1}|g(t/R)|$ 积分后仍有同型界，优化 $s$ 即 (4)。
