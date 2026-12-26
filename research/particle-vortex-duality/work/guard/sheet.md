# 有边界的整张格面，扣除零场后的净流二次型

**研究推导，待复核。** 三维临界最近邻自由 XY，只假设标准柱曲率一致有界。沿用[高频场差](ultraviolet.md)，$s\to\infty$，$0\le h\le C_*H_s$。本页直接在穿过一张格面的普通键上对净流求和，不把面内缘抹宽。零场和正场各自的边缘费用允许发散，只对二者的**协方差差**取极限。

## 面和边缘

取实普通边表 $B_s$，支于半径 $Cs$ 的格盒。其有向旋度 $C_s=d_{\rm lat} B_s$ 取每个正向格面的四边有向和，按对偶轴方向读作向量。设任一半径 $r\ge1$ 的格盒内有
$$
           \sum_{e}|B_s(e)|\le C r^2,\qquad
           \sum_f |C_s(f)|\le C r .                                \tag{1}
$$
按键中点和面心落在盒内计数。典型例子是任意若干固定格轴多边形面，按 $1/s$ 的格距逼近。每张面是由对偶格方片拼成的有向面，穿过它的键按方向给 $\pm1$，重叠叠加，$C_s$ 就是对偶面的有向边界。交叉、重合和封闭面均可。一般只要求 (1) 和以下弱收敛，
$$
        \nu_s=s^{-2}\sum_e B_s(e)\,e_{i(e)}\,\delta_{m(e)/s}
                               \ \rightharpoonup\ \nu .
$$
$m(e)$ 为键中点，$e_{i(e)}$ 为其正向单位向量。对格轴多边形 $\nu$ 是带方向法向量乘面积元。给定 (1)，总变差一致有界，可同时取多张面的子列。其旋度测度为相应 $s^{-1}\sum_f C_s(f)e_{i(f)}\delta_{m(f)/s}$ 的弱极限，由离散分部求和即得。

写
$$
        \Delta_s(p)=s\big[\widehat L_h(p/s)-\widehat L_0(p/s)\big],
                \qquad p\in[-\pi s,\pi s]^3 .
$$
给定一份 $\Delta_s\to\Delta$ 局部一致的子列，总能取到。沿该列，
$$
  \boxed{\quad
     V_h(B_s)-V_0(B_s)
           \longrightarrow
            \int_{\mathbb R^3}\widehat\nu(p)^* \Delta(p)
                          \widehat\nu(p)\,\frac{d^3p}{(2\pi)^3} .
      \quad}                                                         \tag{2}
$$
右侧有限非负。极化得到任意两份的协方差差，包括相同或相交的面。若把极限面在三维连续空间中先以固定核平滑，再令平滑宽度趋零，也得到同一值。当 $\liminf s\rho(h)>0$ 且总向量面积 $\nu(\mathbb R^3)\ne0$ 时，(2) 的下极限严格正。

## 两种极化各自的尾项

记 $k=p/s$，$d_j=2\sin(k_j/2)$，$\Pi$ 是 $d^\perp$ 投影。由[高频小量 (1)](ultraviolet.md)及[纵向 Ward 公式](../../../ising-to-o-n/work/xy-cft/smoothing/symbol.md#任意场强的点态上界)，
$$
 \begin{aligned}
       0\preceq\Delta_s(p)&\preceq C (1+|p|)^{-\eta}I,\\
       d^{\mathsf T}\Delta_s(p)d
          &=s h^2\sum_x K_h(x)(1-\cos(k\cdot x))
                                                   \le C s^{-2} .
 \end{aligned}                                                       \tag{3}
$$
第二式用 $hM(h)\le C/s^3$。由[齐次谱的频率导数](ultraviolet.md#所有场强共用的高阶频率正则性)，$\Delta_s$ 在离零紧集等度连续，零附近直接用 $\Delta_s(p)=s\rho(h) I+O(|p|)$。这证明所称相对紧性。

按边中点、面心 Fourier，$\widehat C_s(k)=\mathrm i d\times\widehat B_s(k)$，取相同符号约定。置
$$
                  b_s(p)=s^{-2}\widehat B_s(p/s),\qquad
                  c_s(p)=s^{-1}\widehat C_s(p/s).
$$
则 $b_s=\widehat\nu_s$。由 $s|d|\asymp |p|$ 及 (3)，对 $|p|\ge1$，
$$
  b_s^*\Delta_s b_s
       \le C |p|^{-2-\eta}|c_s|^2+C |p|^{-2}|b_s|^2.                \tag{4}
$$
确实平行分量的投影系数由第二式压到 $C/|p|^2$，垂直分量的平方是 $|c_s|^2/(s^2 |d|^2)$。交叉项用正矩阵的 Cauchy 即可。若只用第一式上盖全部分量，一张面积窗的平行分量未必能通过高频求和。

对 $1\le T\le 8s$，由 (1) 有
$$
       \int_{|p|\le T}|b_s(p)|^2d^3p\le C T,\qquad
       \int_{|p|\le T}|c_s(p)|^2d^3p\le C T^2 .
$$
这里两枚 Fourier 表按格点和继续到全频率。分别取对应归一化向量测度的总变差 $\lambda$。它们的球质量在半径 $r\ge1/s$ 时至多 $C r^\alpha$，$\alpha=2,1$，小于一格时用 $C s^{-\alpha}$。把频率球放大为高斯上盖，得到
$$
             C T^3\iint e^{-cT^2|x-y|^2}d\lambda(x)d\lambda(y)
                                             \le C' T^{3-\alpha}.
$$
由 (4) 按二进档求和，$|p|\ge T$ 的积分至多为 $C(T^{-\eta}+T^{-1})$，在整个 Brillouin 区上一致。低频由 (3) 及紧支弱收敛直接通过。按 Parseval 与换元 $p=s k$ 即得 (2)。对连续平滑用同一可积上界或直接对极限插入趋于一的有界 Fourier 乘子。最后 $\liminf s\rho(h)>0$ 时，零附近有固定正的矩阵下界，故所述向量面积条件给非退化。

## 封闭表面

若 $B_s$ 是有限区域 $E_s$ 的指标函数的格梯度，则 $V_0(B_s)=0$。此时不论 (1) 如何，原有端角公式为
$$
             V_h(B_s)=h^2\sum_{x\in E_s,\ y\notin E_s} K_h(x,y)
                          \le h M(h)|E_s|.
$$
若 $|E_s|=O(s^3)$，还可对任意固定实角 $t$ 用[端角比较](arc.md)得
$$
       (1-\cos t)V_h(B_s)\le D_h(tB_s)
           \le \tfrac12\operatorname{dist}(t,2\pi\mathbb Z)^2 V_h(B_s).
$$
开面只证明了 (2) 的二次型极限，没有把零场配分比本身作为任意实角下的相消因子。
