# 高荷镜像向量的横向放大

**条件定理，研究推导待复核。** 沿用[两套正谱实验](spectrum.md#两套谱实验)。本页保留真实分离两点构造的向量。规范侧固定每个荷先去格距，需[点单极全旋转](../radial/rotation.md#结论)及小源三次律。XY 取 $\beta_\chi$ 的[真谐波条件](../current/harmonic.md)，两侧系数 $c_*$ 相同。没有假设孤立粒子或最低态谱原子。

## 向量及共同极限

令 $n/k\to b\ne0$，$k=L^2,\ s=L^3$。GG 的距离单位 $D=TL$，固定 $T$ 后先 $L\to\infty$，最后 $T\to\infty$。XY 的 $D=1$，$L\to\infty$。取固定 $d>0$，定义
$$
         \alpha=\frac{2a_* |b|^{3/2}}{\sqrt{4\pi}},\qquad
                  m_*=\frac{\alpha}{d},\qquad
                        \sigma^2=\frac{\alpha}{d^2}.
$$
$S_n(r)$ 是相应的荷 $n,-n$ 分离二点。记 $x\in\mathbb R^2$。在反射面 $t=0$ 以前后两份相同的正时间 Hilbert 空间中，取
$$
       \psi_s(x)=S_n(Dd)^{-1/2}
              [\,O_n(Dd/2,Dx/\sqrt s)\,].
$$
这里 $O_n$ 取本模型逐点定标，方括号是正侧词向量，内积对第二槽线性。记 $H,p$ 为时间能量和两维横动量，采用横向平移为 $e^{i y\cdot p}$ 的约定。令
$$
        \Pi_s=\frac D{\sqrt s}p,\qquad
        M_s=\frac D s\sqrt{H^2-|p|^2},\qquad
                 K_s=D(H-\sqrt{H^2-|p|^2}).
$$
只需在由这枚点产生的平移循环空间中按联合谱使用。定义极限空间 $L^2(\mathbb R^2,d^2p')$，取
$$
          g(p')=(2\pi\sigma^2)^{-1/2}e^{-|p'|^2/(4\sigma^2)},
           \qquad |x\rangle(p')=e^{i x\cdot p'}g(p').
$$
则两边均有
$$
   \boxed{\qquad
      \langle\psi_s(x),\psi_s(y)\rangle
                       \longrightarrow \langle x|y\rangle
                       =e^{-\sigma^2|x-y|^2/2}.
          \qquad}                                                  \tag{1}
$$
任意有限线性组合同时保内积。更一般地，在两槽间插入
$$
           P(\Pi_s,M_s,K_s)e^{i z\cdot\Pi_s-i t K_s}
$$
时，极限就是将三个算子分别换为
$$
                       p',\qquad m_*,\qquad |p'|^2/(2m_*)          \tag{2}
$$
的乘法算子。$P$ 是任意固定多项式，$z\in\mathbb R^2,\ t\in\mathbb R$。允许对有限个 $x,y,z,t$ 任意固定阶微分，收敛在紧集上一致。因而在两个模型的这些向量中，可读到同一份二维自由 Schrödinger 演化。$K_s$ 减掉的是**每个谱点自己的不变质量**。没有把它换成一份固定实数的静质量。

## 证明

$\psi_s(x)=e^{ix\cdot\Pi_s}\psi_s(0)$。由[横动量中心极限](spectrum.md#比大偏差更细的横动量)，在 $\psi_s(0)$ 的正谱概率中 $\Pi_s$ 趋于 $|g|^2d^2p'$，$M_s$ 概率趋于 $m_*$，全部固定矩受控。在去掉零能投影后，按[正壳分解](../dilution/motion.md#横向动量的中心极限)，$dK_s$ 是均值一的指数变量。也可由
$$
                     K_s=\frac{|\Pi_s|^2}{D H/s+M_s}
$$
在分母正时直接读出联合弱极限。在原点取零。原点的谱概率趋零，指数变量公式给 $K_s$ 的全部固定矩界。故多项式乘相位的积分收敛，即 (1)–(2)，各阶导数也由相同矩界及取高一阶的等度连续性传递。若只用 (1)，直接对 $S_n(D\sqrt{d^2+|x-y|^2/s})/S_n(Dd)$ 使用距离割线亦可。有限个互异 $x$ 的极限 Gram 矩阵严格正，因相应指数多项式不能在正密度高斯测度上消失。所有 $|x\rangle$ 的线性包稠密，由普通 Fourier 唯一性。

## 有限波包和群作用

这个极限在紧支光滑动量波包上还容许能量壳的标准 Lorentz 作用。取
$$
       W_s f=\frac{f(\Pi_s)}{g(\Pi_s)}\,\psi_s(0),
                          \qquad f\in C_c^\infty(\mathbb R^2).
$$
因 $f/g$ 有界，(1) 给 $\langle W_s f,W_s h\rangle\to(f,h)_{L^2}$。每个 $W_s f$ 也可写成 $\psi_s(x)$ 对一份固定快降系数的积分。由 (2) 的证明，
$$
    \left\| e^{i z\cdot\Pi_s-i t K_s}W_s f
                 -W_s(e^{i z\cdot p'-i t |p'|^2/(2m_*)}f)\right\|
                                                   \longrightarrow0 .
                                                                    \tag{3}
$$
这由同一正谱上两因子的平方差趋零得到。

在[标量正谱](spectrum.md#正谱和实横向指数) $d\nu_n(E,p)$ 的 $L^2$ 表示上，取快度向量 $\beta/\sqrt s$ 的标准 Lorentz 推动 $B_s(\beta)$，即函数复合逆推动。它保持非原点壳的 $d^2p/E$，固定原点谱，故酉。这里指单点平移循环空间中由标量二点给出的作用，不要求另有给定的整套相互作用场的推动表示。因正时间点向量在此表示中为 $S_n(Dd)^{-1/2} e^{-DdE/2}$，其平移闭包是所述谱空间，后者由平移谱的循环表示或加一正时间后 Fourier 唯一性得到。

有
$$
     \boxed{\quad
       \|B_s(\beta) W_s f-W_s(f(\cdot-m_*\beta))\|
                                                      \longrightarrow0 .
       \quad}                                                      \tag{4}
$$
写 $(E',p'')$ 为逆推动作用于 $(E,p)$。在 $\psi_s(0)$ 的谱概率下，
$$
  \begin{aligned}
      Dp''/\sqrt s&=\Pi_s-m_*\beta+o_{\mathbb P}(1),\\
        D(E'-E)&=-\beta\cdot\Pi_s+\tfrac12m_*|\beta|^2
                                                   +o_{\mathbb P}(1).
  \end{aligned}
$$
故两态混合内积中的波函数比
$$
           e^{-dD(E'-E)/2}
                \frac{f(Dp''/\sqrt s)}{g(Dp''/\sqrt s)}
$$
与 $f(\Pi_s-m_*\beta)/g(\Pi_s)$ 的差依概率趋零，因 $\sigma^2=m_*/d$ 正好给出高斯比。与后一有界波包的配对可取极限，第一项的二次界由酉性给出。两态范数都趋于 $\|f\|_2$，故有 (4)。这避免为逆推动的全部尾部另设指数一致性。

由 (3)–(4) 及旋转的直接协变，任意有限步的时空平移、平面转动和这些小推动的组合，都按同一方式趋于质量参数 $m_*$ 的 Galilei 作用。具体地，在极限中先动量平移 $m_*\beta$ 再与空间平移 $e^{i z\cdot p'}$ 作群交换，产生相位 $e^{-i m_*\beta\cdot z}$。这份非零参数由原高荷和镜面间隔确定，未由此识别固定整数荷扇区的物理质量。
