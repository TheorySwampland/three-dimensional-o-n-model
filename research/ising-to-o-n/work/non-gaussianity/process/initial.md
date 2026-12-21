# 首次出界的幂次低尾

用[真实出界的分段变换](crossing.md)。$f$ 为内部非负非零光滑窗，$\operatorname{supp}f$ 到 $D^c$ 有正距，$g$ 为相距正数的外侧非负非零光滑窗。$S$ 是到格点步列首次离开 $RD$ 为止的定标时间，$T$ 是全程定标时间。对极限中的未归一测度，
$$
          \mathbb M_{fg}\{S\le t\}\lesssim t^{1/5}
                                         \qquad(0<t<1).            \tag{1}
$$
若另有 $G(r)\gtrsim r^{-(3-p)}$ 于 $0<r\le1$，$3/2\le p\le2$，则指数可取 $(3-p)/(3+p)$。无条件的 $p=2$ 来自非零 Yukawa 谱。这里的无条件仅针对短距下界而言，始终保留所引格点列的假设。

## 离开再回到近端

设 $h$ 是非负光滑紧支窗，可与 $f$ 重叠。令 $Q_\lambda=(\mathcal L+\lambda)^{-1}$，其中 $\mathcal L=(\alpha G)^{-1}$。不出界核 $k_\lambda$ 如[前文](crossing.md#真实首次出界把时间核分成哪两段)。置
$$
              v_\lambda=\alpha^{-1} Q_\lambda f-k_\lambda\ge0 .
$$
这是带 $e^{-\lambda T}$ 的已出界路径终点密度。对 $\lambda\ge1$，
$$
           \int h\,v_\lambda\lesssim_{f,h}
                r^3+\frac1{\lambda^2 r^p}
                            \qquad(0<r<r_0).                        \tag{2}
$$
若只在 $D$ 内积分，$h$ 还可换成任一有界权。

先保留起终点间距至多 $2r$。若 $r_0$ 足够小，所有这些格点对所在的小盒离 $D^c$ 仍有固定正距。去掉时间权，从每个起点作固定比例的六面试验。由[六面预测](../mirror/window.md#穿过窗口与绕开窗口)，每一对格点的未归一出界质量均至多 $C g_R$。按 $f,h$ 积分即得 $C r^3$。可先用连续截断完成这个分拆，避免取边界值。

对其余端点去掉出界限制，用[全程总时间变换 (3)](../branch/short.md#全空间的变换)。平移不变的 $Q_\lambda$ 有非负卷积测度核。确实对任意非负平滑紧支两窗，$\langle f,Q_\lambda h\rangle\ge0$，原桥的全程变换证明也允许支撑重合。让一窗收缩到原点即为正分布。傅里叶乘子
$$
                 q_\lambda(\xi)=\frac1{\lambda+\mathcal L(\xi)}
$$
连续有界，$\mathcal L(0)$ 用极限值。用趋一的宽高斯窗可知测度总质量为 $q_\lambda(0)$。有 $\mathcal L(\xi)\lesssim1+|\xi|^p$。具体地，Yukawa 谱给
$$
  \widehat G(\xi)=4\pi\int \frac{d\mu(m)}{|\xi|^2+m^2}
       \ \gtrsim\ |\xi|^{-3}G(1/|\xi|)\quad(|\xi|\ge1),
$$
因为 $(1+s^2)^{-1}\gtrsim e^{-s}$。这一步给出所需的高频上界。于是用一份标准三维高斯 $Z$，
$$
  \int(1-e^{-|z|^2/(2r^2)})\,Q_\lambda(dz)
    =q_\lambda(0)-\mathbb E q_\lambda(Z/r)
                \lesssim \lambda^{-2}r^{-p}.
$$
对 $|z|\ge r$ 它控制去掉出界限制后的长位移，证明 (2)。

## 只计首次出界以前

由[分段公式 (1)](crossing.md#任意两种强度)送后段强度到零，或者用该文的 (2) 先在大球上计算，有
$$
 \begin{aligned}
   \mathbb M_{fg}e^{-\lambda S}
       &=\langle f-\alpha\lambda k_\lambda,Gg\rangle\\
       &=\alpha^{-1}\langle f,Q_\lambda g\rangle
                              +\alpha\lambda\langle v_\lambda,Gg\rangle .
 \end{aligned}                                                       \tag{3}
$$
最后一项的权虽不紧支，但在固定有界区域有界，外部也有界且与 $f$ 相隔。故对它同样有 (2)，远区直接用长位移的测度尾。第二行亦可用正核恒等式 $G-\lambda Q_\lambda G=Q_\lambda/\alpha$，乘子等式在零频邻域可积，在紧支窗下配对合法。第一项为 $O(\lambda^{-2})$，因为两窗分离。取 $r=\lambda^{-2/(3+p)}$，则 (3) 为 $O(\lambda^{-(3-p)/(3+p)})$。取 $\lambda=1/t$ 即证。

作为对照，若 $G$ 非单质量，对非零两窗反向从 $g$ 出发，取一个闭包与 $\overline D$ 分离且包住 $g$ 的有界开集。反向出该集后所花时间至少为正向的 $S$。由[线性低尾 (3)](crossing.md#出界以后立即结束的系数)，$\mathbb M_{fg}\{S\le t\}\gtrsim t$ 于充分小 $t$。因此 (1) 还不能与多质量的必要低尾矛盾。两种估计都先取格距极限，不声称任意随格距趋零的 $t$ 有相同界。
