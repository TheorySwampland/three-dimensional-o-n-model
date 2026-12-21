# 不依赖接触质量的角流谱下界

**研究稿，待复核。** 三维最近邻临界自由 XY，不假设磁高斯。用[角流谱](../../ward/step.md#谱量与结论)
$$
 b(R)=\widehat K_{00}(0,1/R,0)+2-2\cos(1/R),\qquad Y_R=R b(R).
$$
$K$ 是无源 Fourier 整数流的协方差。磁二点 $g_R=G(Re_0)$ 按点积定标。记
$$
       Z_R=1+\sum_{l\le R} l g_l,\qquad
       A_R=2+\sup_{r\le R} X_r/r^{3/2}.
$$

## 结论

有固定 $c,C>0$ 使充分大整数 $R$ 满足
$$
 \boxed{\begin{aligned}
       Y_R&\gtrsim (g_{4R}/g_{\lfloor R/8\rfloor})^C,\\
       Y_R&\gtrsim\exp\{-C\sqrt{\log(2+R g_R Z_R)}\}
                 \gtrsim \exp\{-C'\sqrt{\log A_R}\}.
 \end{aligned}}                                                       \tag{1}
$$
特别 $\widehat K_{00}(0,1/R,0)\ge c R^{-1}e^{-C\sqrt{\log R}}$ 于全部大半径。若只沿一列有轴值的固定倍率比较，则在该列有 $\widehat K_{00}(0,1/R,0)\gtrsim1/R$，即使 $R^3g_R/X_R\to0$。这适用于[单点过去判据](linear.md)选择的纯接触列及[磁差分下界](../ratio/defect.md)的高振幅列。

用的是[六片中最后一片的实相位延拓](../../dimer-color/pressure.md#将五片的结论延及第六片)及[同步移动](../../ward/lower.md#同步移动与带相位转移)。这里始终固定实相位，无须转为一阶矩，也无需两源所在磁窗本身有足够强的相关系数。将普通二阶范数换成有空带的反射范数，能使用两个单点源。结论针对横向谱，未直接给法向单键 $K_{00}(R e_0)$ 相同的改进。

## 一个固定角度

取光滑偶函数 $\chi$，在 $[-1,1]$ 恒一，$[-2,2]$ 外为零。将 $\prod_{i=0}^2 \chi(x_i/R)$ 的格点前差分按方向和该坐标中点的正负分成六片 $u_{i,\pm}$。各片为实边表，仅含一种方向的边。写 $u=u_{0,+}$，令
$$
        \delta_R=1-\mathbb E_0\cos\big(\pi I(u)\big),\qquad
        B_R=g_{\lfloor R/8\rfloor}/g_{4R}.
$$
$I$ 是 Fourier 整数流，$\mathbb E_0$ 为真空。六片的 $\delta_R$ 相同。由[角流谱上界 (11)](../../ward/step.md#从平面绝对和到各向点态上界)及 Parseval，
$$
           \delta_R\le(\pi^2/2)\mathbb E_0 I(u)^2\lesssim Y_R .
$$
确实格点一阶系数 $O(1/R)$，其差分 $O(1/R^2)$，支撑体积 $O(R^3)$。下面证明更强的
$$
                         \delta_R\gtrsim B_R^{-C}.                   \tag{2}
$$

取 $x_k=k e_1,\ y_k=4Re_0+k e_1$，$k$ 整数。以 $\mathbb E_{x_k-y_k}$ 表示带这对普通源的流按有源配分归一后的期望。对于 $k=0$ 和除 $u$ 外的五片，或 $3R\le k\le4R$ 和 $u$，均有
$$
       \left|\mathbb E_{x_k-y_k} e^{{\rm i}\pi I(u_{i,\pm})}-1\right|
                                 \le C B_R\sqrt{\delta_R}.           \tag{3}
$$
因为片与两源之间可放一张坐标面，两边距离都至少 $R/4$。以 $U$ 表示改变该片角差的 Gibbs 权与原权之比。由[实相位与磁探针的分离](../../infrared/square.md#相位的三种读数)，$U-1$ 的反射平方范数至多 $2\delta_R$，只要用 $U\vartheta U$ 对应一个实相位，期望不超过一。磁探针 $z_{x_k}\bar z_{y_k}$ 的反射平方范数是四个互相分离磁点的矩，至多 $2g_{\lfloor R/8\rfloor}^2$，由复 Wick 上界。作反射 Cauchy 再除以两源配分 $g_{4R}$ 即证 (3)。

在 $k=0$ 时六个相位因子的乘积恒等于 $-1$，由净流散度恒等式。对五片用 $|1-\prod z_i|^2\le5\sum|1-z_i|^2$ 于单位复数，定义
$$
                    f_R(k/R)=\mathbb E_{x_k-y_k}e^{{\rm i}\pi I(u)}-1 .
$$
则
$$
      |f_R(0)+2|^2\le C B_R\sqrt{\delta_R},\qquad
        |f_R(k/R)|\le C B_R\sqrt{\delta_R}\quad(3R\le k\le4R).      \tag{4}
$$

## 用磁反射范数延拓

$f_R$ 在 $|\Im z|<c_0$ 上有全纯插值，界为 $C B_R$。具体地，沿 $e_0$ 读转移。$u$ 只改变 $R$ 至 $2R$ 一带的过层键，实扭角把普通转移核中的穿层卷积变成两半卷积夹酉角平移，故该整个带是关于原模型反射空间的收缩，见[带相位转移](../../ward/lower.md#同步移动与带相位转移)。两枚磁端各先用至少 $R/8$ 的正转移，所得反射范数平方至多 $g_{\lfloor R/8\rfloor}$。两侧仍各留固定倍数 $R$ 的空带，在其中插入 $e^{{\rm i}RzP_1}$ 及共轭槽相应的位移，由[联合谱锥](../../ward/flux/cone.md)得固定条带内的收缩。等式在全格反射空间中使用，有限截面只用于证明相位带的范数界。除以 $g_{4R}$ 得上述结论。

因此对每个固定正整数 $m$，在 $[13/4,15/4]$ 用相邻 $m$ 个实网格点插值，得
$$
       \sup_{[13/4,15/4]}|f_R|\le C_m B_R(\sqrt{\delta_R}+R^{-m}).
$$
各固定阶导数由 Cauchy 公式控制，等距格的局部 Lagrange 系数只依赖 $m$。固定包含 $0$ 和该区间的有界矩形，闭包在条带内，删去该区间作裂口。由两常数定理
$$
                   |f_R(0)|\le C_m' B_R
                                  (\sqrt{\delta_R}+R^{-m})^\alpha
$$
其中 $\alpha>0$ 是从零看到裂口的调和测度，独立于 $m,R$。由[临界二点上下界](../../infrared/scale.md)有 $B_R\lesssim R$。先取 $m>2/\alpha$，再取 $R$ 大，(4) 即给 (2)。

## 累计小谱所消耗的磁下降

令 $L=\log_+(1/Y_R)$。只考虑 $L$ 足够大。因 $b$ 不增，对 $0\le j\le L/(2\log 2)$ 有 $Y_{2^jR}\le e^{-L/2}$。将第一行 (1) 用于其中 $j\ge3$ 的尺度，取对数并求和。每段轴向下降至多重复固定次数，故对某个 $T\le C R e^{L/2}$，
$$
                            c L^2\le \log(g_R/g_T).                  \tag{5}
$$
由[反射下界 (2)](../../os/reflection.md#核心尺度关系)，$Tg_T Z_T\gtrsim1$。且由轴值不增，$Z_T\lesssim(T/R)^2 Z_R$。于是 (5) 右边至多为 $C+\log(R g_R Z_R)+3L/2$。吸收线性项得 (1) 第二行第一式。用 $Z_R\lesssim \sqrt R A_R$ 及 $R^{3/2}g_R\lesssim A_R$ 得其余结论。由于 $A_R\lesssim\sqrt R$，$b(R)$ 中加的 $O(R^{-2})$ 可在全部大半径上扣除。
