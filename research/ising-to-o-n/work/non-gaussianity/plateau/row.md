# 一个实场下横向二点的逐项和逐行上界

**研究推导，待复核。** 有限零场铁磁单位球面图，固定整数 $N\ge2$，$z=s^1+\mathrm i s^2$，$X=\sqrt2 s^1$，$Y=\sqrt2 s^2$。对 $f\ge0$，记
$$
 \begin{gathered}
    G_{ij}=\langle z_i\bar z_j\rangle,\qquad w_i=\sum_j G_{ij}f_j,\qquad
    \langle\cdot\rangle_t=\frac{\langle\cdot\, e^{tX_f}\rangle}
                                    {\langle e^{tX_f}\rangle},\\
       K_{ij}(t)=\langle Y_iY_j\rangle_t,\qquad t\ge0 .
 \end{gathered}
$$
这里 $K$ 只表示带场横向二点。$f$ 无需方差归一。下文允许场强随图任意变化。

## 有限图

有
$$
 \boxed{\quad
    0\le (K(t)f)_i\le w_i,\qquad
    0\le\langle z_i z_j\rangle_t\le\tfrac{t^2}{2} w_i w_j,\qquad
    0\le K_{ij}(t)\le e\left(G_{ij}+\tfrac{t^2}{2} w_iw_j\right).
       \quad}                                                       \tag{1}
$$
第一项和第二项也就是 $i\to f$ 单桥、$i\to f$ 和 $j\to f$ 两条指定桥、每次在扣完这些桥的余图保留场 $tX_f$ 再除原带场配分的质量上界，第二项的两条桥质量要先除以 $t^2/2$。在 $t=0$ 由连续性取值。

为证，令
$$
       Z(p,q)=\langle \exp(p\cdot z+q\cdot\bar z)\rangle,\qquad p,q\ge0 .
$$
固定 $q$，由[平面荷的逼近系数](../../continuity/cone-source.md#平面荷的逼近系数)及[同号导数比较](../reconnect/pin.md#钉点后的同号源)，$\partial_{p_i}\log Z$ 关于各个 $p_j$ 不增，包含 $i=j$。因而
$$
     0\le\partial_{p_i}\log Z(p,q)\le(Gq)_i,\qquad
     0\le Z_{p_i p_j}/Z\le (Gq)_i(Gq)_j .
$$
第一式的右端是把 $p$ 置零后的准确值。交换 $p,q$ 同理。取 $p=q=tf/\sqrt2$，由整体旋转 $\langle X_i\rangle_t=t(K(t)f)_i$。故 $\langle z_i\rangle_t=t(K(t)f)_i/\sqrt2$。这给 (1) 的头两项。各个桥解释由[给定实场的路径](../polar/batch.md#多桥的测度)或直接配对展开。特别两枚同号的 $z$ 只能接两枚不同的场腿，各接合相对一条实际桥有 $t/\sqrt2$ 的系数。

对于异号，固定 $r>0$。因系数非负，只保留新场中的一次项，再用同号比较及其积分式，
$$
   r Z_{p_iq_j}(p,q)
     \le Z_{p_i}(p,q+r\delta_j)
     \le \big((Gq)_i+rG_{ij}\big) Z(p,q)\exp(r(Gp)_j).
$$
取 $r=1/(Gp)_j$，分母为零时用 $r\to\infty$。再取上述实场，由
$$
      \langle z_i\bar z_j\rangle_t
                  =K_{ij}(t)+\langle z_i z_j\rangle_t
$$
得 (1) 末项。$K_{ij}(t)$ 本身非负，因为两条横色腿只能互接，剩余纵场有正配分。这里不要求横向核逐点随实场单调。

## 在三维盒内求和

在[偶周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 的选态，先送热力学极限。$R\ge2$，取非负窗 $f$ 支在 $[-C R,C R]^3$，$f_i\le C R^{-5/2}$。取格点子集 $B\subset\{i:f_i\ge c R^{-5/2}\}$，$c>0$。由红外点值界有 $G_{ij}\lesssim(1+|i-j|)^{-1}$ 和 $w_i\lesssim R^{-1/2}$，故
$$
  \boxed{\begin{aligned}
    \sum_{i,j\in B}K_{ij}(t)&\lesssim R^5,\\
    \sum_{i,j\in B}K_{ij}(t)^2&\lesssim R^4(1+t^2),\\
    \sum_{i,j\in B}K_{ij}(t)^3&\lesssim R^3\big(\log(2R)+t^4\big).
  \end{aligned}}                                                    \tag{2}
$$
确实，由 (1) 首项，每行之和至多 $C R^2$。用 (1) 末项，若 $K_{ij}\le 2eG_{ij}$，平方、三次方的行和分别至多 $C R,C\log(2R)$。否则 $K_{ij}\lesssim t^2/R$，将余下的一次幂用每行之和估计即可。每个固定 $R$ 时，充分大的偶周期盒在所需的有限个点上满足相同红外界，常数略放大。这允许 (2) 在热力学极限前使用。
