# 平面化学势压强给磁径向大荷系数的下界

**条件定理，推导待复核。** 采用[多尺度球壳](adaptive.md)的三维临界自由 XY、标准柱曲率界与一条共形磁子列。无接触二点为 $|x-y|^{-2\Delta}$，$1/2<\Delta<1$。记 $D$ 为磁场径向生成元，$L_k=\inf\operatorname{spec}(D|_{\mathcal H_k})$ 为荷 $k$ 谱底，见[径向荷凸性](../../../ising-to-o-n/work/xy-cft/convex.md)。取任一沿这条子列再抽的实际净流响应，设 $G(u)=\mathcal G_X(u)$，定义
$$
        \underline c=\liminf_{\ell\to\infty}
                  \frac1\ell\int_{e^{-\ell}}^1\frac{G(u)}{u^3}\,\frac{du}u .
$$

## 结论

$$
      \boxed{\qquad
         \liminf_{k\to\infty} \frac{L_k}{k^{3/2}}
                         \ge \frac{2}{3\sqrt{3\underline c}}\,
                                    \frac{1}{\sqrt{4\pi}}>0 .
        \qquad}                                                    \tag{1}
$$
不假设有界径向能带有限维、荷底为原子、全格距磁收敛或实际流的磁投影取等。特别当该流尺度不变时，$G(u)=c_* |u|^3$，右端就是[单位面积平面的大荷系数](../insertion/canonical.md)除以球面积的平方根。只称下界。这里先对每个固定整数荷取连续极限和谱底，最后才增大整数。

## 两端只付荷数的一次项

取任意 $k$ 个支在去心单位开球内的非负光滑窗 $f_i$，可要求支撑两两分离。令 $V=[\prod_i Z(f_i)]$，径向球反演记 $\Theta$，置
$$
  g_i(y)=|y|^{2\Delta-6}f_i(y/|y|^2),\qquad
        g_{i,T}(y)=T^{\Delta-3}g_i(y/T).
$$
$g_i$ 光滑紧支于单位闭球外。由伸缩半群及各腿的反演权，
$$
 C_V(T)=(V,T^{-D}V)
       =\Big\langle\prod_i Z(f_i)
                           \prod_i\bar Z(g_{i,T})\Big\rangle .         \tag{2}
$$
取 $T=3^n$，$h_T=T^{\Delta-3}$。令 $H_T(x)=h_T H(x/T)$，其中 $0\le H\le1$ 光滑紧支，在足够大的固定球内恒一。选球使 $H_T=h_T$ 覆盖 (2) 的所有窗。用[磁场带实际净流的正系数](../insertion/fold.md#记号)展开 $\mathcal Z(H_T,-s\nabla\psi_T)$，$s>0$，$\psi_T$ 如[球壳估计](adaptive.md#球壳估计)。保留 $2k$ 阶的指定项即有
$$
       \mathcal Z(H_T,-s\nabla\psi_T)
           \ge c_V\,h_T^k\, e^{k s \psi_T(0)} C_V(T),
                  \qquad c_V>0.                                    \tag{3}
$$
确实取原格上的 $k$ 枚正腿在内，$k$ 枚负腿在外。每个内槽的权至少为 $c h_T f_i$，每个外槽的权至少为 $c g_{i,T}$。因 $k$ 固定，颜色、磁单位的固定常数及阶乘都并入 $c_V$。由净出量 $\partial I=q$ 及精确线积分，
$$
           -\sum_e I_e\int_e d\psi_T=\sum_x q_x\psi_T(x)=k\psi_T(0)
$$
对每一项成立。每个固定 $T,s$ 先传到连续极限，不需要 $2k$ 阶的一致收敛速度。

由磁场的共形性，$\mathcal Z(H_T,0)=\mathcal Z(H,0)<\infty$，也可用逐色 Wick 和二点的缩放上界。因此 (3) 和 $\psi_T(0)=\log T+O(1)$ 给
$$
 \inf\operatorname{supp}\nu_V
    =-\lim_{n\to\infty}\frac{\log C_V(T)}{\log T}
    \ge k(s-3+\Delta)
                   -\liminf_{n\to\infty}
                         \frac{P_{h_T}(s\nabla\psi_T)}{\log T}.      \tag{4}
$$
$\nu_V$ 是 $V$ 的伸缩谱，零向量取左端无穷。末项用下极限，因为左端本身有极限。代价 $k(3-\Delta)$ 来自内端用了和最外端同样弱的磁场。

## 从窗到整个荷扇区

(4) 的右侧与 $f_i$ 无关。以这样的窗逼近互异非零内点组成的同号点词，在径向反射范数收敛，因为与反演像的配对是分离构形上的连续核。故每个这样的点词都在同一闭谱子空间中。由[纯荷词检测 (2)–(3)](../../../ising-to-o-n/work/xy-cft/convex.md#只测纯荷词)，它们的谱底取下确界就是整个 $L_k$。

任给 $\epsilon>0$，由[多尺度球壳 (1)](adaptive.md#球壳估计)，对全部充分大 $s$ 同时有
$$
              L_k\ge k(s-3+\Delta)-(4\pi\underline c+\epsilon)s^3.
$$
取 $s=\sqrt{k/[3(4\pi\underline c+\epsilon)]}$，送 $k\to\infty$ 再送 $\epsilon\downarrow0$，得 (1)。负荷取共轭。若实际净流有不同的子列极限，可对所有对应的 $\underline c$ 取下确界来加强右侧。
