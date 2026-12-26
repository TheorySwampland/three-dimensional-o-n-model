# 两份热轨道只须在一枚真实热腿上交接

**研究推导，待复核。** 在[参照质量上重建一次嵌入](../modulus/rebuild.md)和[只在一部分输入上积分能量](../modulus/integrable.md)的情形，有时新形式只在原 Hilbert 空间的一个闭子空间上稠定。以下推导允许这种情形。取 $H=\mathsf M^2/4$，$E=\operatorname{Dom}\sqrt H$，$S_t$ 为物理伸缩，$\gamma\in E^*$ 为第一分量磁点，$d=\Delta-1/2$。于是
$$
    S_t^*H S_t=e^{-2t}H,\qquad S_t\gamma=e^{dt}\gamma,\qquad
             g_s=e^{-sH}\gamma,\quad S_t g_s=e^{dt}g_{e^{2t}s}.
$$

## 一枚热腿

令 $A$ 为闭子空间 $\mathcal L$ 上的非负自伴算子，$E_A=\operatorname{Dom}\sqrt A\subset E$ 连续嵌入，$F=\overline{E_A}^{\,E}$。以 $\gamma$ 在 $E_A$ 上的限制定义 $w_s=e^{-sA}\gamma$。若

* $g_1\in F$，且 $S_t F=F$ 对一切 $t$ 成立；
* 对每个 $s>0$，有
$$
                   H(v,w_s)=\langle v,A w_s\rangle
                                     \qquad(v\in E_A),              \tag{1}
$$

则
$$
                          \boxed{w_s=g_s\qquad(s>0).}               \tag{2}
$$
这里 $F$ 可以严格小于 $E$，也不要求 $\mathcal L$ 约化 $H$。若另已知参照磁高斯取满[一次半径的上界](../modulus/rebuild.md#参照高斯必须取等)，则得到真实磁高斯的同一取等，由[一次高斯及低谱判据](oscillator.md)的零误差情形即有全阶磁共形。

## 混合内积

第一条给所有 $g_r\in F$，以后将 (1) 的第一槽按 $E$ 连续放到 $F$。对 $r,s>0$，
$$
             B(r,s)=\langle g_r,w_s\rangle,\qquad
  \partial_r B=-H(g_r,w_s)=-\langle g_r,A w_s\rangle=\partial_s B .
$$
正时间中两份热轨道均在各自 Hilbert 空间中可微。固定 $r+s=t>0$，$B$ 因此为常数。要比较两端，需留意 $g_t$ 不必属于 $E_A$，所以仅有 $w_s$ 在 $E_A^*$ 中收敛并不足以直接令 $s\downarrow0$。

先令 $r\downarrow0$，由 $g_r\to\gamma$ 在 $E^*$ 及 $w_{t-r}\to w_t$ 在 $E$，得到
$$
                 B(r,t-r)=\langle\gamma,w_t\rangle .
$$
取 $r=s$，有 $\langle g_s,w_s\rangle=\|w_s\|^2$。为得到另一个端点，用 $F$ 上由 $H$ 限制得到的闭形式 $H_F$，在 $\overline{F}=\mathcal L$ 上稠定。由 (1) 知 $w_s$ 在 $\operatorname{Dom}H_F$ 中且 $H_Fw_s=A w_s$。故
$$
           e^{-r H_F} w_s=w_{r+s},\qquad
             \|w_s\|_{\operatorname{Dom}(\sqrt{H_F})^*}^2
                   =\int_0^\infty e^{-r}\|w_{s+r/2}\|^2\,dr .
$$
由连续嵌入及 $\gamma\in E_A^*$，右端有界且在 $s\downarrow0$ 时趋于 $\|\gamma|_{E_A}\|_{E_A^*}^2$，此处等式按 $1+A$ 的图范数读取。更直接地，$w_s-w_{s'}$ 同样满足两份热演化，所以在 $F^*$ 的范数与其在 $E_A^*$ 的范数相等。因而 $w_s$ 在 $F^*$ 中收敛，极限与 $\gamma$ 在 $E_A$ 上相同，由 $E_A$ 在 $F$ 中稠密，即为 $\gamma|_F$。

现令 $s\downarrow0$，有 $g_{t-s}\to g_t$ 在 $F$ 中，故 $B(t-s,s)\to\langle g_t,\gamma\rangle$。两端相等给出 $\|g_s\|^2=\|w_s\|^2=\langle g_s,w_s\rangle$，证明 (2)。
