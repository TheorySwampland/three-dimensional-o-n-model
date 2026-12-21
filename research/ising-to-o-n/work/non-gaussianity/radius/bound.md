# 只在给定半径保留弱外端的代价

**研究推导，待复核。** 三维最近邻临界自由 XY。设 W，即方差规范磁场的每个标度子列极限满足四点 Wick 分解。允许其它半径列上有纯接触协方差。全格自由二点记为 $G_{\rm lat},K_{\rm lat}$，分别为普通点积和二荷二点，记
$$
 g_i=G_{\rm lat}(i e_1),\qquad b_i=\sqrt{K_{\rm lat}(i e_1)},\qquad
 X_i=\sum_{Q_i}G_{\rm lat},\qquad q_i=b_i/g_i,\qquad
 N=R^3,\qquad m_R=N b_R .
$$
用最大范数。只在所选二进半径 $R\to\infty$ 要求
$$
      b_i\le C_0(R/i)^\rho b_R
                     \quad(1\le i\le R),\qquad
                       3/2<\rho<14/5 .                             \tag{1}
$$
例如若存在固定 $1<\delta\le2$ 使 $X_i/X_R\le C(i/R)^\delta$ 于 $i\le R$，由[自动合格 (2)](../ratio/record.md#结论)，可以取 $\max(3/2,4-3\delta/2)<\rho<5/2$。

有限图 $0\le J\le\beta_\chi$ 在 $Q_{LR}$ 内保留全部临界键，$w$ 在其外，允许孤立点。记
$$
 F_{ij}=G^J_{ij},\quad h_x=F_{wx},\quad h(E)=\sum_{z\in E}h_z,\quad
 U_x(i,j)=\langle\sigma_x^2\bar\sigma_i\bar\sigma_j\rangle_J,
                      \qquad \sigma_v=e^{\mathrm i\theta_v}.
$$
$\mu_{wt}$ 为以真空配分归一的普通桥，质量 $h_t$，$T_B$ 为路径在 $B$ 的实际时间。取 $D=Q_{\lfloor C_1R\rfloor}$，$C_1\ge1$ 任意固定。$D^+$ 表所需的固定倍数加厚，先固定全部窗口再取 $L$ 充分大即可。以下 $H=h(D)>0$ 可任意小，真终点先验在 $D$ 上等权，即
$$
                 \mathbb P_D=H^{-1}\sum_{t\in D}\mu_{wt}.
$$
证明中不得以全格上界替代含 $w$ 的读数。

## 固定倍率的准备

由[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)，有
$$
       X_R\asymp N g_R,\qquad
       \frac{X_i}{X_R}\lesssim (i/R)^{3-\rho}\quad(i\le R).
$$
在 $[cR,CR]$ 的固定倍率内两种二点分别与 $g_R,b_R^2$ 可比。由[逐点预测 (6)](../../continuity/prediction.md#逐点的尺度比较)有 $g_R/g_i\lesssim i/R$。在 $D^+$ 内，原图普通二点至少为全格的一半，用[未动内盒比较 (2)](../speed/arm.md#在入盒后作三角)的六面截断即可。由[内窗平均值下界 (2)](../interior/trial.md#一条相反方向的平均值不等式)在固定倍数的同心大盒上，有
$$
           h(D^+)\lesssim H,\qquad
                    \min_{D^+} h_x\gtrsim H/N .                    \tag{2}
$$
该证明只用当前半径的普通二点和行和比较。此处没有推用到 $D$ 内的任意比率小胞。

固定 $\rho<\rho'<3$，置 $B(i)=\max_{j\le i}(j/i)^{\rho'}b_j$ 和 $m(i)=i^3 B(i)$。任意 $1\le i\lesssim R$ 有
$$
                 m(i)\lesssim m_R(i/R)^{3-\rho}.                   \tag{3}
$$
特别，按[近端平滑矩 (1)](../interiorbox/envelope.md)，在 $\mathbb P_D$ 下 $T_D/m_R$ 的全部固定阶矩一致有界。在 $D^+$ 上作相同的终点及时间放大也成立。

## 小胞最大时间

对 $1\le l\le R$ 用边长 $l$ 的格胞分割 $D$，允许每座胞并入固定层数的邻胞，记所得胞族为 $\mathcal B_l$。对任意固定 $p\ge1$，
$$
   \sum_{C\in\mathcal B_l}
            \mathbb E_D (T_C/m_R)^p
              \lesssim_p (l/R)^{(3-\rho)p-2}.                     \tag{4}
$$
确实对距 $C$ 不到四倍边长的真终点用加厚胞内的近端平滑矩，代价为 $C_p h(C^+) m(l)^p/H$。其余终点按到 $C$ 的距离分二进带 $d$，由[保留完整分母的远端矩 (1)](../interiorbox/far.md)，每带至多
$$
                    C_p\frac{X_d}{X_l}\frac{h(C)}H m(l)^p .
$$
这里远端上界用 $X_d/d^3$，未把 $g_d$ 代换成同阶平均。由 (1) 的推论，$\sum_{d\lesssim R} X_d\lesssim X_R$，只对二进 $d$ 求和。加厚胞有界重叠，用 (2)、(3) 及[滑动红外 (1)](../../infrared/scale.md)的 $X_R/X_l\lesssim(R/l)^2$ 得 (4)。

因此取 $\eta=(3-\rho)/2>0$ 后，对任意固定的 $p$ 有
$$
        \left\|\max_{C\in\mathcal B_l}T_C/m_R\right\|_{L^p(\mathbb P_D)}
                                      \lesssim_p(l/R)^\eta .         \tag{5}
$$
只需在 (4) 中先取大阶再降阶。于任意固定阶的时间标记和中，去掉两标记之间或任一标记与真终点之间距离小于 $l$ 的部分，代价至多 $C_p(l/R)^\eta$。给定轨迹后，其中一个标记的选择只需最大胞时间，其余按总时间求和，再用 Hölder。这个论证对停止以后的绝对时间仍成立，因只放大至全程。

## 外腿接一枚短辅助端

设 $P(v)$ 是全格普通无限臂的一访概率，$t_h=P(he_1)/g_h$。固定
$$
                \frac{3(\rho-1)}{11-2\rho}<\chi<1 .
$$
任给 $1\le s\le R$，按[一条可用的本地腿 (6)](../ratio/arm.md#寻找一条可用的本地腿)取同一整数 $1\le h\le s$，使 $t_h\lesssim Q=q_R(R/s)^\chi$。下式中 $h$ 是距离，带点下标的 $h_x$ 仍是实际外端响应。写 $v(x)=x+h e_1$，$M=g_h$。有
$$
       \boxed{\quad
        \sum_{x\in D} U_x(w,v(x))\lesssim H Q M .
       \quad}                                                       \tag{6}
$$
在任意单列上不能把 $t_h$ 换成 $B(h)/g_h$ 后直接使用其上界。改在**大半径**上添一根腿。取包含于 $D^+$、与 $D$ 相距 $R$ 量级的边长 $R$ 辅助胞 $V$。逐点有
$$
      U_x(w,v(x)) F_{xz}
         \le U_x(w,z) F_{x v(x)}+h_x U_x(z,v(x))
                                     \qquad(z\in V).
$$
左边二点至少 $c g_R$，右侧 $F_{x v(x)}\le M$。末项三点先恢复全格，由[单臂三角 (3)](../../embedding/association/three-shell.md#不同根的一次损失)得
$$
       U_x(z,v(x))\le P(z-x) M+G_{\rm lat}(z-x)P(h e_1)
                       \lesssim b_R M+g_R M t_h
                       \lesssim g_R M Q .
$$
其中 $P(z-x)\lesssim b_R$ 用[近腿上界 (1)](../../embedding/association/residence-power.md#结论)。第一项在 $x,z$ 上求和，$U_x(w,z)$ 总和至多 $C H m_R$，由大盒近端一次矩。除以 $cN g_R$ 即得 (6)。

若改用任意两个可独立求和的标记位置，直接有
$$
      \sum_{x,z\in D^+}U_x(w,z)\lesssim H N b_R .                    \tag{7}
$$
这两种末项分别用于[相干的多枚小偶极](adaptive.md)。全程只有不含 $w$ 的腿使用了全格上界。
