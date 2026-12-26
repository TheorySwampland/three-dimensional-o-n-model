# 从平面角涨落预测完整移位得分

**研究推导，待复核。** 接[Poisson 切面轨道](plane-score.md#方向导数)。固定格距 GG 或先连续再长波的 GG，选数和全部次序同该页。写 $P_r(b)$ 为完整切面得分的一半，$\alpha$ 为[两侧比较](compare.md#同一带源公式)中的 $c_e^2 w\lambda$。实测试 $b$ 在平面上，取法向偶的光滑紧支延拓。下文 $\mathcal B$ 指真实的 Poisson 角切面数据及其 Bessel 级数标号，和[原磁通切面](screen.md)的变量不同。

## 靠近切面

对实光滑紧支平面窗 $l$，取
$$
    T_r^+(l)=\frac{\sqrt{\sigma r}}{a_1 r^2}
            \sum_{y\in\mathbb Z^2}
                 l(y/r)\operatorname{Im}\!\left(
                         Q_1(n_*,y)\bar U_1\right) ,
                     \qquad T_r(l)=\mathsf P T_r^+(l).
$$
符号 $Q_1,a_1$ 同[三种次序](compare.md#三种次序)。取 $n_*=1$ 于固定层，连续 GG 取 $n_*=\lceil 3\delta/\epsilon\rceil+2$，保证修正球严格在开侧且 $n_*/r\to0$。$U_1$ 在给定格距、长度时用时间零面内的远盒角平均除以 $\sqrt{m_1}$ 逼近，热力学极限后再送远盒。这个逼近只读 $\mathcal B$，又可令其盒与角移位支撑互离。收敛由[平面上不变角的逼近](decay.md#反射核的远距导数)给出。

在所选次序下，
$$
       \|T_r^+(l)-T_r(l)\|_2\longrightarrow0,\qquad
        T_r(l)\Longrightarrow T(l),
                                                                    \tag{1}
$$
$T$ 为平面上的中心高斯，其协方差为
$$
       E T(l) T(k)=\alpha\int_{\mathbb R^2}
              \overline{\widehat l(p)}\widehat k(p)
                    \frac{d^2p}{(2\pi)^2\,2|p|}.
                                                                    \tag{2}
$$
有完整二阶矩，且允许同时取有限多个窗。$T$ 就是[角涨落](compare.md#两个角概率中的计算)的平面迹。

确实，$T_r^+(l)$ 与其几何反射的普通二点都趋于 (2)，自身二矩亦然。在距原点正距的切向缩放位移上用[角留数](longitudinal.md#结论)或[固定层留数](product.md#固定格距的秩一结论)，切向近对角的 $1/|y|$ 在二维可积。连续次序中还要处理不可用分离二点的固定物理半径。由[近对角估计](simultaneous.md#共同尺度)，各对的上界为 $C(\epsilon+d)^{-2\Delta_1}$，物理距 $d$ 可以小于修正球径。因 $2\Delta_1<2$，在二维按物理体积元一致可和，这一段总贡献为 $O(1/L)$。固定格距时同一段只用固定层常数。故由[精确切面投影 (1)](plane-score.md#完整切面)知 (1) 的范数差趋零。

同样的二点估计在一枚平面窗与一枚三维光滑窗间成立。因而可用趋近时间零的薄层平滑窗在普通二范数中逼近 $T_r^+(l)$，先固定重标层宽送极限再缩小。对极限 Green 核作切向 Fourier 变换即得 (2)。由[固定层高斯](variance.md)或[连续高斯](pass.md#结论)及薄层二范数逼近，得联合高斯及二阶矩传递。

## 移位给出的联合律

有
$$
   (P_r(b),T_r(l))\Longrightarrow (P(b),T(l)),\quad
   EP(b)P(d)=(b,d)_\partial,\quad
         EP(b) T(l)=\tfrac12\int_{\mathbb R^2} b l .                \tag{3}
$$
各组为联合高斯，并有二阶矩传递。给出仅使用平面密度比的证明。对 $s\in\mathbb R$，将 $T_r(l)$ 和切面半密度配对，按[移位等式 (2)](plane-score.md#方向导数)，
$$
         E[q_r(s;b)^2 e^{i T_r(l)}]
                    =E\exp\{i\, T_r(l)\circ\tau_{-s b}\}.
$$
左侧误差由 (1) 和 $q_r$ 的一致四阶矩控制。为读右侧，切面移位可以由整格的同一延拓实现，先在原环面上用 $\theta\mapsto\theta-s\xi$ 平移。该换元的密度比是整格梯度的正指数，具有一致二范数，因而 (1) 同样允许把变换后的 $T_r$ 换成变换后的 $T_r^+$。

角移位使 $T_r^+(l)$ 增加 $-s\int bl+o_{L^2}(1)$。确实单点相位改变量为
$$
          -s(\sigma r)^{-1/2}
            \left[b(n_*/r,y/r)+O_b(\delta^2/L^2)\right],
$$
固定层不用修正误差。连续次序的误差用[局部梯度的分部](simultaneous.md#调和尺度上的联合概率律)。一阶项读取切面归一实部平均，其均值给 $\int bl$，波动由同一近对角估计及分离上界趋零。高阶余项用确定小系数和各近对角的二点绝对上界。远盒平均不受该移位影响。

沿任一聚点使用[高斯轨道 (3)](plane-score.md#利用正密度的刚性)，得到
$$
       E\exp\{-2sP(b)-2s^2(b,b)_\partial+i T(l)\}
                         = e^{-is\int bl}\,E e^{iT(l)} .
$$
沿每个方向的实指数都有矩，故按 $s$ 全纯延拓到虚轴。变换式及线性性给 (3)。由于各边缘的二阶矩均传递，交叉二阶矩也传递。

## 缺少的方向

令 $\Lambda=\sqrt{-\Delta_{\perp}}$，则
$$
        P(b)=\alpha^{-1} T(\Lambda b)+Z(b),\qquad
        E Z(b)Z(d)=(1-\alpha^{-1})(b,d)_\partial .                 \tag{4}
$$
$Z$ 是独立于全部 $T$ 的中心高斯。$T(\Lambda b)$ 按 (2) 以光滑紧支窗逼近即可。因此对任一固定 $b\ne0$，
$$
       \inf_Q\ \lim E\,|P_r(b)-Q(T_r)|^2
                         =(1-\alpha^{-1})(b,b)_\partial .           \tag{5}
$$
下确界取有限个固定平面窗的有界连续函数 $Q$。确实每个配对由 (3) 及一致可积性传递，随后高斯条件期望是 (4) 的第一项。用 (2) 逼近并作有界截断可达到所需下确界。若把 $T_r$ 换成 $T_r^+$，(5) 仍成立。

这给出[真实磁通的剩余方差](screen.md#未消去方差)的另一种读取方法。对单位荷，原磁通侧差额是 $(\alpha-1)/(8\pi c_e^2 w)$，角侧是 $(1-\alpha^{-1})(b,b)_\partial$，两者同时为零。在有序 XY 上采用[刚度等号](../../../ising-to-o-n/work/continuity/stiffness.md#定理)时 $\alpha=1$。GG 的完整切面比重标后的角迹可以记录更多信息，(5) 还没有证明这些信息在预测 $P_r(b)$ 时都可忽略。
