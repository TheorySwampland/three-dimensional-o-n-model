# 长管比较和带荷谱底的线性上界

**研究推导，待复核。** 保持[全格动量上界](momentum.md#结论和参数)的原 GG 齐次选族以及固定参数紧段。以横向宽度 $W$ 的长管代替[高斯试测度](trial.md)的方盒，得到较[先前格步谱底界](upper.md#结论)更强的估计。以下 $d$ 用作非零整数磁荷，$g=e\sqrt\epsilon$，$c=g^2/(4\pi^2)$。

## 结论

令 $q_R=d(\delta_0-\delta_{R e_1})$，$H_{q_R}=e^{E_{q_R}/(2c)}z_{q_R}$。对各周期热力学聚点、任意 $R\ge1$，
$$
\boxed{\qquad
     C^{-1}(1+R)^{-2\Delta_d}e^{-C gR}
                 \le H_{q_R}\le
      C\big(1+\min(R,g^{-1})\big)^{-2\Delta_d}.
          \qquad}                                                  \tag{1}
$$
$\Delta_d$ 为[单点高斯指数](index.md)。因此[整个磁荷 $d$ 扇区的格步谱底](spectrum.md#点源看见整扇区的底)满足
$$
                0\le M_{d,N}(t)\le C_{d,T}g
                                  = C_{d,T}e\sqrt\epsilon .         \tag{2}
$$
这里实际取 $R\to\infty$ 时 $g$ 固定，故除以 $R$ 后点自能消失。按物理长度除以 $\epsilon$，(2) 尚不是有界的质量上界。在原有隙选族仍有[中性隙的一半](gap.md#接入有隙选族)作为物理质量下界。

上界是[插圈式 (1)](insertion.md#结论)。对 $R\le C_0/g$，下界已由[固定倍数比较 (8)](range.md#直径为电荷倒数的固定倍数)与[行列式有限常数](holonomy.md#结论)得到。以下只需 $R\ge 10W$，$W$ 为不超过 $c_0/g$ 的最大二次幂，$c_0>0$ 足够小且固定。

## 外部联络

记 $S$ 为两荷间的轴向线段，$r(x)$ 为到 $S$ 的最大范数距离，长管 $\Lambda$ 是 $r(x)\le W$ 的原格点。用[沿轴联络](determinant.md#结论) $A$，把它乘以在 $r\le W/4$ 为一、$r\ge W/3$ 为零、格差至多 $C/W$ 的实截断，记为 $A_0$，$A_1=A-A_0$。此处 $Z(v)$ 指只扭标量跳跃的配分比，即[原先的 $W(v)$](polarization.md#定义和结论)，避免与宽度混淆。由[双副本比较 (2)](range.md#盒外的相位代价)有
$$
     H_{q_R}Z(A-2A_1)\ge Z(A_0)^2 Z(A_1)^2 .
                                                                    \tag{3}
$$
按二次幂 $b\ge W/8$ 的距离壳分解 $A_1=\sum_b a_b$，用有限重叠的格差 $O(1/b)$ 截断。在壳 $r\asymp b$ 上，若 $b\le R$，沿线段求和一次、二次 Green 差分给
$$
       |A|\le C/b,\quad |dA|\le C/b^2,\quad
       \|a_b\|^2\le CR,\quad \|da_b\|^2\le CR/b^2 .
$$
因为该壳有 $O(Rb^2)$ 条边。若 $b>R$，分别是 $CR/b^2,CR/b^3,CR^2/b,CR^2/b^3$。用[全频极化](momentum.md#结论和参数)及[自由标量极化](polarization.md#磁行列式的二阶项)，对任一二次型 $Q=\Gamma_N,\mathcal P$ 都有
$$
       Q(A_1)^{1/2}\le\sum_b Q(a_b)^{1/2}
                     \le C\sum_b \|a_b\|^{1/2}\|da_b\|^{1/2}
                     \le C'\sqrt{R/W}.
$$
于是 $-\log Z(A_1)\le C R/W$，$\mathcal D(A_1)\le C R/W$。分壳避免多出 $\log(R/W)$。

## 内部条件律

记 $G_b^\Lambda$ 为管内给定联络的 Dirichlet 磁 Green 核，本节的 $b$ 表联络。沿两个横向坐标的 Dirichlet 间隙给 $K_b\succeq c W^{-2} I$，同样由模长差分的能量下界得到。并且
$$
     \sup_x\sum_y |G_b^\Lambda(x,y)|^2\le C W .
                                                                    \tag{4}
$$
先逐路径取模换普通 Green 核。其平方对角由 $\int_0^\infty t\,p_t^\Lambda(x,x)dt$ 给出，$p_t^\Lambda(x,x)\le C(1+t)^{-3/2} e^{-c t/W^2}$，用一半时间的自由热核对角界和另一半的谱隙即得。这也给离外边界 $cW$ 以上的每一点的普通 Green 对角至少 $G_*-C/W$，后一式亦可直接用子盒。

现在重复[同均值的高斯试验](trial.md#真空条件下的势能误差)。为明确长管的尺寸依赖，分别记录三笔代价。
* 条件实 Hessian 仍至少是 $K_b/2$。由 (4)，高斯插值的梯度协方差对势能期望之差贡献至多 $C g^4 |\Lambda| W\le C'R/W$，因为 $|\Lambda|\le C R W^2$ 且 $gW\le c_0$。
* 在 $r\le W/2$ 的点都可用半径 $W/4$ 的子盒，因此真实条件均值 $m$ 满足 $E|m|^2\le C/W$。取 $\theta=\pi/2$ 在 $r\le W/3$，在 $r\ge W/2$ 外为零，差分至多 $C/W$。试均值取 $(\cos\theta)m$。按[两份三角函数的能量恒等式](trial.md#均值在连接串附近置零)，梯度损失至多 $C R W^2 W^{-2}W^{-1}=C R/W$。$A_0$ 的支撑可在 $W/3$ 前两格即截断，故均值上不再付扭转代价。势的增加至多 $C g^2 |\Lambda|/W\le C'R/W$。
* 高斯协方差对角改变导致的势能期望误差，仍由[对角比较](trial.md#磁高斯对角的变化)处理。含 $|m|^2$ 的项，内管用均值界，外半用离 $A_0$ 支撑至少 $cW$，共付 $C g^2|\Lambda|/W$。普通协方差与 $G_b^\Lambda$ 的平均对角差至多 $Cg^2 W$，由试验同管的普通 Green 列及 (4)，局部实势规范可在固定 $R,W$ 的热力学极限前选好。故此项付 $Cg^4|\Lambda| W$。确定的 $A_0$ 相对于无扭转的对角差之和只需控制到 $C RW$。长度 $l>W^2$ 的回路用 $C|\Lambda|/W$，$l\le W^2$ 分开 $A$ 和 $A_1$，前者每长度有界，后者用 $C\sqrt l\|dA_1\|^2\le C'\sqrt l R/W^2$，总计至多 $C RW$。乘 $g^2$ 后所需代价仍是 $O(R/W)$。

同一条件熵比较遂给
$$
              -\log Z(A_0)\le\mathcal D_\Lambda(A_0)+ C R/W.
                                                                    \tag{5}
$$
仅由 $\mathcal D_\Lambda(A_0)\le 2\mathcal D(q_R)+2\mathcal D(A_1)$，以及 (3) 的另一侧配分比至多一，就已经能取谱底得到 (2)。

## 保留两端的对数项

为保留 (1) 中的幂，取两荷附近各自半径 $W/8$ 的原格盒 $D_\pm$。$A$ 上不包含在这两盒之一的回路损失至多
$$
                           C(1+\log(R/W)).
$$
长度 $l\le W^2$ 用[内外根点的分割](range.md#盒外的相位代价)，以 $W$ 取代 $L$ 计算两点各自附近。即每长度根点和至多 $C(\sqrt l/W+W^3l^{-3/2}e^{-cW^2/l})$，对距离并不大于 $10\sqrt l$ 的根点可用总和常数放大 $C$。长度 $W^2<l\le R^2$ 用每长度的常数界；更长用[可和桥误差](holonomy.md#定量的桥比较)及小偶极估计 (5)。故
$$
        \mathcal D_\Lambda(A_0)\le \mathcal D(q_R)+ C R/W,
$$
因为两个小盒内的 $A_0$ 就是 $A$，其余回路另以两倍 $A$ 损失加两倍 $A_1$ 损失控制。

在这两个小盒中作[逐尺度插圈](insertion.md#从长圈到短圈恢复相位)，最上档 $W$，删去未全在盒内的回路。按上一段短长度估计，删去 $l\le4W^2$ 中的损失总计有界。$A-2A_1$ 在选中回路上仍给同一相位，未选部分模至多一。因此
$$
             Z(A-2A_1)\le C W^{-2\Delta_d}
                         \le e^{-\mathcal D(q_R)+C' R/W}.
$$
第二步用了[行列式的有限常数](holonomy.md#结论)。将以上两式和 (5) 代回 (3)，得 $-\log H_{q_R}\le\mathcal D(q_R)+C R/W$。由于 $W\asymp g^{-1}$，这就证明了 (1)。
