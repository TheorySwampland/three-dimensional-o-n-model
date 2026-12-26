# 局部平均格差给原格形变得分的统一误差

**原格定理，研究推导待复核。** 取[原格白表](lattice.md)中的三维零场自由 XY，$\beta_\chi$ 及 W。允许任意 $B$，包括同一点的重复报告。$D$ 为所有读点，$U\ge2$ 上盖其直径除以 $R$、$\|B\|_{\rm op}$，并上盖 $v,c$ 的上确界及物理 Lipschitz 常数。沿用 $X,C$ 的格点单位和 $\mathcal D=v\cdot\nabla_R+c$。

取 $0<h\le1/4$。$h R<4$ 时置 $P_h=1$，否则 $P_h$ 为逐色卷积，核取一枚偶的非负光滑概率窗，支在单位最大范数球，在零点附近为正，按宽度 $h R$ 采样后按格点和归一。记
$$
       S_h(Y)=E[H_h\mid Y],\qquad
       H_h=\langle W,B\mathcal D P_h X\rangle,\qquad Y=B X+W .
$$
先卷积和作格差，再乘 $v,c$。$S$ 为不加平滑的实际得分。取任意 $0<\alpha<3/2-q$，$q=2\Delta$。则对各固定 $p\ge2$、整数 $k\ge0$，
$$
 \boxed{\begin{aligned}
       \|H_h\|_p&\le C_p U^b h^{-1-q'/2},\\
       \big\|\,\|D_Y^k(S-S_h)\|_{\rm HS}\,\big\|_p
                         &\le C_{p,k,\alpha} U^b h^\alpha,\\
       \big\|\,\|D_Y^k S\|_{\rm HS}\,\big\|_p&\le C_{p,k}U^b .
 \end{aligned}}                                                      \tag{1}
$$
这里 $q<q'<3/2-\alpha$，$b$ 可随各固定参数改变。第一行的变量只用输出噪声和距 $D$ 至多 $hR+1$ 格的真角。尤其，若 $D$ 是含数个相隔区域的逐点报告，各区贡献可在**给定报告以前**分别局限到它们的邻域。与[平滑子表](slide.md)不同，(1) 只改被微分的信号，原表的角和噪声始终不动。

## 先验费用

$h R\ge4$ 时，窗的系数至多 $C(hR)^{-3}$，作一次物理格差后至多 $C h^{-1}(hR)^{-3}$。由[二点正规变化](../normalization.md#标度和指数)及 Wick，逐点的 $P_h X,\nabla_R P_h X$ 在各固定阶至多 $C_p h^{-q'/2}, C_p h^{-1-q'/2}$。$h R<4$ 时由 $a_R^{-1}\lesssim R^{q'/2}$ 仍有同界。在 $\ell^2(D,dm)$ 内求和，再先对独立标准高斯 $W$ 取矩，得 (1) 第一行。

## 在强表中对称化

由[同一强报告的恒等式 (6)](lattice.md#同一强报告上的得分)，对 $\mathcal L=\mathcal D(1-P_h)$ 有
$$
  \|S-S_h\|_p\le C_p U^b
    \left(
     \big\|\,\|\mathcal L r^Z\|_{\ell^2(D,dm)}\big\|_p
                +\|\operatorname{sym}(\mathcal L C)\|_{{\rm HS}(D)}
     \right).                                                        \tag{2}
$$
强表 $Z$ 的范围扩大到包含所有卷积及格差位置。所引等式的证明在噪声上两次分部积分，只用 $\mathcal L$ 是固定实线性算子，对此算子无须换元。按[余项估计 (1)](lattice.md#结论)，第一项至多 $C_p U^b h^{1/2}$，因卷积可与固定的中心格差交换。

设 $A(z)=(1-P_h) C_R(z)$，$C_R$ 是标量二点。由偶性，(2) 中对称核的两倍为
$$
         (v_i-v_j)\cdot\nabla_R A(i-j)+(c_i+c_j)A(i-j).
$$
只看 $hR\ge4$。记 $d=(1+|i-j|_\infty)/R$，对 $d\le 4h$，
$$
                |A(i-j)|+d|\nabla_R A(i-j)|\le C U^b d^{-q'} .
$$
裸核用[分离格差](../../ward/flux/chart.md#结论)，平滑核将格差移到卷积窗，付 $C h^{-1-q'}$。对 $d>4h$，由一阶、二阶分离格差沿每枚卷积位移望远镜，上界可改为 $C U^b d^{-q'}h/d$。$d>1$ 时用总直径支付所需的固定幂。对固定 $i$，按距离二进求和，对称核平方的 $dm(j)$ 积分至多为
$$
                  C U^b\sum_d d^{3-2q'}\min(1,h/d)^2
                              \le C' U^b h^{3-2q'} .
$$
由此得第二行的 $k=0$ 情形。

## 全体数据方向

将信号振幅提高到 $\sqrt2 B$ 得到表 $Y'$，按 $Y=(Y'+W')/\sqrt2$ 生成弱表，$W'$ 独立标准。两种运动在降级中使用同一个核，故 $S-S_h$ 是强表对应差 $Z_0$ 的真实条件均值。由[两份噪声的 Hermite 收缩](../gradient/fisher.md#两份高斯噪声)，
$$
       \|D_Y^k E[Z_0\mid Y]\|_{\rm HS}
          \le B_k(Y)\left(E[Z_0^2\mid Y]\right)^{1/2}.
$$
$B_k$ 只用有限阶后验信号矩张量的 Hilbert 范数的多项式。按[原格真实张量 (6)](../entropy/long.md#对全部报告坐标同时求导)，各固定 $p$ 阶范数至多 $C_{p,k}U^b$，此处不给真过去，信号单位相差有界常数。用 Hölder 和强表的 (2) 即得第二行所有阶。单独用[原格得分 (2)](lattice.md#结论)同理得第三行。

## 从标量比较保留任意固定阶

设 $A$ 是固定有限个子表的得分的有界线性组合，全部坐标嵌入同一张逐点报告。系数可用与真角及噪声独立的公开计划。若
$$
               \|A\|_2\le \varepsilon,\qquad 0<\varepsilon\le1 ,
$$
范数可以包括对该计划的平均，则对 $k\ge1$ 和 $p\ge2$，
$$
       \big\|\,\|D_Y^k A\|_{\rm HS}\,\big\|_p
                 \le C_{p,k} U^b\varepsilon^{1/(2(p-1))}.            \tag{3}
$$
事实上先固定真角和计划，关于全部标准高斯噪声作正交展开。记 $A_j$ 为总次数 $j$ 的分量，积分回所有变量后，
$$
        E\|D_Y^k A\|_{\rm HS}^2
             =\sum_j (j)_k E|A_j|^2,\qquad
        (j)_k=j(j-1)\cdots(j-k+1).
$$
每张有限表上的真信号有界，得分与导数至多多项式增长，故可在高斯二阶空间用分部积分及 Parseval。由 $(j)_k^2\le C_k(1+(j)_{2k})$，一次 Cauchy 及 (1) 第三行的 $2k$ 阶给右边至多 $C_k U^b\varepsilon$。再将数据导数的二阶与 $2p$ 阶插值到 $p$ 即得 (3)。此推论无需给强表另证一次同样的标量小量。
