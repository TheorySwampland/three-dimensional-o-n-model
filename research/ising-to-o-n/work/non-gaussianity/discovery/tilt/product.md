# 直到第一枚点读完的普通二点函数

**研究推导，待复核。** 用[一根普通腿](leg.md)的模型、磁窗、先验及逐面速率 (1)。这里给出两枚可能切向相隔很远的普通点的估计，再放回[切向点对检验](pair.md)。仍未控制同两点的振幅协方差。

## 两枚普通点

取不同的 $i,j\in I$，$i_1\ge j_1$，用相对距离
$$
          t=\frac{1\vee(i_1-j_1)}R,\qquad
                       x=\frac{|i-j|_\infty}R .
$$
对 $Z=X,Y$ 任一轴，记 $G^Z_{ij}(s)=\widehat{Z_i Z_j}_s$。令
$\sigma=\rho-\gamma+\epsilon$，$\epsilon>0$ 充分小。则任意固定 $p\ge2$ 下
$$
 \boxed{\quad
    \left\|\sup_{s\le e_j}|G^Z_{ij}(s)-G^Z_{ij}(0)|\right\|_p
             \lesssim_{p,\epsilon}
     g_R\left[
       \sqrt\tau\,x^{-\rho}
       +\sqrt\tau\,x^{-\rho/2}t^{-\sigma/2}
       +\tau t^{-\sigma}\right] .
     \quad}                                                        \tag{1}
$$
特别到 $e_j$ 为止的上确界范数至多 $C_p g_R(x^{-\rho}+\tau t^{-\sigma})$。在 $\rho=1+\eta,\gamma=1-3\eta$ 的试验中，$t$ 的损失可取 $5\eta$。

## 给真实过去的产品预测

先用原图 $\mu$。以第 $k$ 面为过去 $\mathcal P_k$ 的末面，$k\le j_1$。令
$$
    u=\frac{1\vee(j_1-k)}R,\quad v=\min(u,x),\quad
            w=\min(u+t,x),\qquad D=g_R(vw)^{-\rho/2}.
$$
证明对任意固定 $p\ge2$，
$$
           \|\mathbb E_\mu[Z_i Z_j\mid\mathcal P_k]\|_p
                                    \lesssim_p D .                 \tag{2}
$$
以下只需 $u\le C$。思想是对**两个点作同一平移**。$u\ll t$ 时要额外保留较深那一枚腿的预测。

取[三维消矩平均 (5)](../../../large-charge/pointprediction.md#一个消矩平均)的乘积权 $\Omega_h$，阶数参数 $d$ 先固定，支于 $|a|_\infty\le3h$，总绝对权 $O_d(1)$，单权至多 $C_d h^{-3}$。置 $L=Rv$，取 $1\le h\le c L$，$c$ 小。令
$$
       U_h=\mathbb E_\mu\left[
            \sum_a\Omega_h(a) Z_{i+a}Z_{j+a}\ \middle|\ \mathcal P_k\right],
      \qquad U=\mathbb E_\mu[Z_i Z_j\mid\mathcal P_k].
$$
有
$$
        \|U-U_h\|_2\lesssim_d(h/L)^d D,\qquad
        \|U_h\|_{2p}\lesssim_{p,d}(L/h)^\rho D .                    \tag{3}
$$

第一式可用时间正移与两根切向平移的[联合谱锥](../../../ward/flux/cone.md#联合谱的下界)。将产品的两个点同时向过去挪 $\lfloor L/2\rfloor$，在反射空间中得一向量，平方范数就是这一对与其镜像的四点矩。由[带重数配对界 (1)](../charge.md#带重数的两端)（将实色写成两种复荷的半和，只付固定阶常数）及[普通轴值增长 (4)](leg.md#普通点的高阶预测和差分)，该四点矩至多 $C D^2$。确实原对本身距 $Rx$，近腿与镜像至少隔 $c' Rv$，深腿与镜像至少隔 $c' Rw$，交叉配对的两个距离也至少 $c' Rw$。对移动后的向量作用 $\lfloor L/2\rfloor$ 步正移，并取恒等与消矩共同平移之差。谱乘子模至多
$$
       C_d (hE)^{2d} e^{-c'L E}\lesssim_d (h/L)^{2d},
$$
由消矩至 $2d-1$ 阶、$|p_{\rm tan}|\lesssim E$ 及 $3h$ 留出的空带。反射范数等于真实过去预测二范数，给出第一式。有限小 $L$ 可在下文直接处理。

为证第二式，先取 $u\ge t/16$，此时 $w\asymp v$。展开 $2m$ 次矩，$m$ 是不小于 $p$ 的整数。同一实色配对上界中，同一平移的两腿若相互配对，付 $C g_R(R/h)^\rho$。其余每一对平移标号间的边，在各平移取权 $|\Omega_h|$ 下，二范数也至多 $C_d g_R(R/h)^\rho$。这是因为
$$
  h^{-3}\sup_y\sum_{|a|\le 3h}
            \langle Z_{a+y} Z_0\rangle^2
                     \lesssim g_R^2(R/h)^{2\rho}
$$
由 (4) 的向内上界、$2\rho<3$ 及轴值单调而得。每个标号恰有两条腿，余图是圈之并，逐圈用核的 Hilbert–Schmidt 范数乘积控制迹，包括二重边。总共 $2m$ 条边，取根并用条件 Jensen 即得第二式。

当 $u<t/16$，有 $v=u,\ w\asymp t$。先把过去扩大到第 $j_1+\lfloor tR/2\rfloor$ 面，把 $Z_{i+a}$ 换成这一真实过去预测 $V(a)$。由[普通点的预测和差分 (5)](leg.md#普通点的高阶预测和差分)，
$$
      \|V(a)\|_{4p}\lesssim_p\sqrt{g_R}t^{-\rho/2},\qquad
      \|V(a)-V(a')\|_{4p}\lesssim_p
           \sqrt{g_R}t^{-\rho/2}|a-a'|_\infty/(tR).
$$
对 $a$ 的支撑作边长依次减半的分格，在每座子盒用一个代表点值替代 $V$，直到单点为止。边长 $r$ 的盒内有
$$
      \left\|\sum_{a\text{ 在该盒}}\Omega_h(a) Z_{j+a}\right\|_{4p}
         \lesssim_{p,d}(r/h)^3\sqrt{g_R}(R/r)^{\rho/2},
$$
由同轴磁矩界及普通核行和。乘上子盒到父盒代表值之差，对该层各盒作三角不等式并用 Hölder。增量至多
$C_{p,d} g_R t^{-\rho/2}(R/r)^{\rho/2} r/(tR)$，因 $\rho/2<1$ 可和。顶层常数项按 $r\asymp h$ 计算，去掉 $r/(tR)$。再投回 $\mathcal P_k$ 即得 (3)。若 $L$ 有界而 $u<t/16$，直接把一根深腿作上述预测，$|Z_j|\le1$ 及 $g_R R^\rho\gtrsim1$ 给出 (2)。其余 $L$ 有界情形用两腿有界性即可。

最后从 $h\asymp c L$ 的最大二次幂开始减半，(3) 给相邻两份预测差的二阶、$2p$ 阶界。取 $d>(p-1)\rho+1$ 后插值到 $p$ 阶可和，最小平均可取点质量。这证明 (2)。

## 逐段加总

在 $\nu$ 下用 $Z_i Z_j/g_R$ 到当前子段结束时所有已启用振幅的条件均值 $L_*$，它非负。把条件扩大到该面的真实自旋过去后，可以用零场 (2) 的预测，因为倾斜及已经启用的信号只读这一侧。故 $\|L_*\|_p\lesssim_p (vw)^{-\rho/2}$，其中 $u$ 取到子段末面。首值至多 $C x^{-\rho}$，在第一面前的磁窗空带中间取 $k$，此时 $u\gtrsim1$，用 (2) 即可。

像[一根普通腿的分段](leg.md#还剩正距离时的非负读数)那样，按到 $j$ 的面距分成二进段，再截到对齐块内。用[时钟的高阶估计 (3)](leg.md#一段时钟的高阶估计)，阈值取
$$
               K=u^{-\epsilon}(vw)^{-\rho/2}.
$$
因为 $(vw)^{-\rho/2}\lesssim u^{-\rho}$，任意高阶界给截断尾的 $p$ 阶范数至多 $C_{p,\epsilon}$。记
$$
      H=\left\|\sup_{s\le e_j}G^Z_{ij}(s)/g_R\right\|_p .
$$
则所有段上鞅增量极大值的 $p$ 阶范数之和至多
$$
          C\sqrt\tau(1+H)^{1/2}
                \sum_u u^{(\gamma-\epsilon)/2}(vw)^{-\rho/4}
             \lesssim\sqrt\tau (1+H)^{1/2}
                                (x^{-\rho/2}+t^{-\sigma/2}).
$$
最后的和中，$u\ge x$ 用 $v=w=x$，$t\le u<x$ 用 $v,w\asymp u$，$u<t$ 用 $v=u,w\asymp t$，此时 $\gamma-\epsilon>\rho/2$。同面包括在 $u=1/R$。$H$ 至多是首值加上这一上界，解二次不等式，得到 (1)。

## 横向的两个实轴

同一历史下有
$$
        0\le\widehat{X_iY_i X_jY_j}
                             \le G^X_{ij}G^Y_{ij}.
$$
给定振幅后两块独立，两块的条件实二点各随自己的振幅递增，倾斜时用同向场的比较。对后验振幅用 FKG 即得。所以对该横向四点，到 $e_j$ 为止有
$$
       \left\|\sup_{s\le e_j}\widehat{X_iY_i X_jY_j}_s\right\|_p
                      \lesssim_p g_R^2
                              (x^{-2\rho}+\tau^2t^{-2\sigma}).      \tag{4}
$$
同理在[一根普通腿](leg.md)的情形，$\widehat{X_iY_i X_fY_f}$ 到 $e_i$ 为止、再对所有 $i$ 取上确界，任意固定阶范数至多 $C_p g_R$。后一结论与[确定轮廓下的横向发散](../../symmetric/projection.md#确定轮廓下的横向平方和)使用的报告不同，本页在每个格点用到其所在面结束的时刻，且允许速率依赖过去。
