# 截锥和平移的共同谱坐标

**研究推导，待复核。** 保持[抛物线截锥](parabola.md)的三维最近邻自由 XY 磁场极限、纯幂二点和记号，$1/2<\Delta<1$。不要求高阶尺度律。这里用半侧模包含的正生成元本身，同时处理全词和一次截锥，给[固定图参数的谱比较](hardy.md)准备共同坐标。

## 半侧模平移

坐标 $u=t+x,\ v=t-x,\ y=x_2$，取
$$
     W=\{u>0,\ v<0\},\qquad F_d=\{0<u<d,\ v<-y^2/(d-u)\}.
$$
令 $E_W,E_d$ 为各区全体自伴局部磁词真空向量的实闭包，推进群 $V_t$ 使 $(u,v)$ 变为 $(e^tu,e^{-t}v)$，记 $V_t^d$ 为 $E_d$ 的模群，参数均按 $\delta^{-it/(2\pi)}$。由[楔形的推进作用](../action/pair.md)，$V_t$ 为 $E_W$ 的模群。$V_t E_d=E_{e^t d}$，向内用 $t\le0$。

存在正自伴 $Q$，使
$$
 \begin{aligned}
   E_d&=e^{-iQ/d} E_W,\qquad V_t Q V_{-t}=e^{-t} Q,\\
   V_t^d&=e^{-i(1-e^{-t})Q/d}V_t .                                    \tag{1}
 \end{aligned}
$$
这是标准实子空间的 Wiesbrock–Araki–Zsidó 定理，参见[半侧模包含定理 1 及第 8 节](https://arxiv.org/pdf/2612.15727)。两个空间由内部和类空补均非空而标准。对 $E_{d=1}\subset E_W$ 在共轭 Hilbert 空间应用该定理，转回时模参数和正生成元的酉参数都反号，得到 $d=1$；再用推进得到任意 $d$。在楔形和截锥模生成元都有有限绝对一阶矩的向量上，$Q$ 也有有限一阶矩且
$$
                      Q[\eta]=d(k_W-k_d)[\eta].
$$
确实，(1) 的最后一式使 $Q$ 的小时间平方增量除以时间平方后局部可积，分开两份模群用三角不等式即可。谱定理再给一阶矩，微分矩阵元时交叉项为时间的小量，见 [Huang (23.3)](https://hexagonmath.org/pdf/2612.02399v2)。同样结果适用于第一分量一次实空间，其正生成元记作 $Q_1$。

## 稳定截锥的变换

记 $P_v$ 为 $T_v(a)=e^{iaP_v}$ 的生成元，平移方向为增加 $v$。向负 $v$ 平移把两个区域送进自身，由正能量 Borchers 公式的反向版本，
$$
        V_t^d T_v(a) V_{-t}^d=V_t T_v(a)V_{-t}=T_v(e^{-t}a).
$$
因此 $Q$ 与 $P_v$ 强对易，因 (1) 中 $(1-e^{-t})/d$ 跑过零点邻域。取
$$
   N_s:(u,v,y)\mapsto (u,v+2sy+s^2u,y+su),\qquad
                         U(N_s)=e^{isB}.
$$
$U(N_s)$ 与 $T_v(a)$ 对易。写 $\rho=1/d$，则酉
$$
          L_\rho(h)=T_y(-h)T_v(-\rho h^2)U(N_{\rho h})
$$
保持 $u=0$ 和锥尖 $(d,0,0)$，故保持 $E_d$。由 $V_t^d$ 与 $L_\rho(h)$ 对易、$V_tL_\rho(h)V_{-t}=L_{\rho e^{-t}}(h)$ 以及 (1)，
$$
        e^{i\lambda Q} L_\rho(h)e^{-i\lambda Q}
                          =L_{\rho-\lambda}(h)\qquad (\lambda<\rho).
                                                                         \tag{2}
$$
对同一 $h$ 取两个 $\rho,\rho'>\max(0,\lambda)$，将 (2) 用于 $L_\rho(h)^*L_{\rho'}(h)$，其值只依赖 $\rho'-\rho$。消去 $v$ 平移即知 $Q$ 与 $B$ 强对易。取 $\lambda<0$，令 $\rho\downarrow0$，再换 $h$ 的符号，得到
$$
              T_y(-h) Q T_y(h)=Q+hB+h^2 P_v .                          \tag{3}
$$
等式先在酉群上成立，对正参数取伴随，右边由三个强对易算子共同定义。另由 $N_s$ 搬动横向平移可知 $T_y(-h) B T_y(h)=B+2hP_v$。

## 只留下质量方向的压缩测度

去掉 $P_v=0$ 子空间，以下全在其正谱部分工作。$Q$ 与 $B$、相应平移及 $V_t$ 都约化这两部分，模图预解式亦然，由 (1) 和 $V_t$ 对 $P_v$ 的伸缩即知。一次空间全在正谱部分，由[一次谱表示](parabola.md#结论)。令
$$
      Y=\frac{B}{2P_v},\qquad Z=P_v^{-1}Q-Y^2,\qquad
                         Q=P_v(Y^2+Z).                                \tag{4}
$$
对所有有理 $h$ 用 (3) 右端非负，逐谱点取二次函数的最小值，得 $Z\ge0$。$Z$ 与 $T_v,T_y,U(N_s),V_t$ 对易。前两条由 (3) 及 $B$ 的平移公式，第三条由强对易，最后一条用三个算子 $Q,B,P_v$ 在推进共轭下都乘 $e^{-t}$。

用相同推导定义一次的 $Z_1$。在一次坐标
$$
  \mathcal H_1=
    L^2(\mathbb R_+,dp/p)\otimes L^2(\mathbb R,dk)
             \otimes\mathcal K,\qquad
  \mathcal K=L^2(\mathbb R_+,m^{\alpha-1}dm),\quad\alpha=2\Delta-1,
$$
$P_v$ 为 $p$，$T_y(h)$ 乘 $e^{ikh}$，$U(N_s)$ 是代入 $k+2ps$，$Y=-i\partial_k$，$V_t$ 代入 $e^{-t}p$。这些算子的酉群都约化一次空间。以 $\iota$ 记嵌入，则存在只在 $\mathcal K$ 上的归一正算子值测度 $M$ 和投影值测度 $M_1$，满足对每个 Borel 集 $I\subset[0,\infty)$，
$$
 \begin{aligned}
       \iota^*\mathbf1_I(Z)\iota&=1\otimes1\otimes M(I),\\
               \mathbf1_I(Z_1)&=1\otimes1\otimes M_1(I).               \tag{5}
 \end{aligned}
$$
确实，与两类平移对易先使压缩在 $p,k$ 上为逐点算子，再与 $U(N_s)$ 对易去掉 $k$ 依赖，与推进对易去掉 $p$ 依赖。可先取可数稠密的群参数和 $\mathcal K$ 中的测试对，对有界可测系数用平移的局部积分连续性。压缩等式保证弱可数可加性。这里没有假定 $Z$ 保持一次空间，也没有对整个磁空间强行作一次谱分解。
