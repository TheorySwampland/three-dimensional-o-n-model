# 任意剂量的白噪声得分与二阶导数

**研究推导，待复核。** 用[固定两点](anchor.md)的伸缩协变非高斯自由 XY 子列及记号，$1<q=2\Delta<3/2$。取 $H=L^2(D;\mathbb R^2)$，在有界方块 $D$ 中读
$$
             Y=W+\tau\Phi,\qquad 0<\tau<\infty ,
$$
$W$ 为独立标准白噪声。$\gamma$ 为纯噪声律，$\mu=p\gamma$ 为报告律，$p_t$ 为所有磁腿同时按局部特殊共形流及权重变形后的密度，$S=\dot p/p$ 为其在恒等处的得分。下文 $D_x$ 表高斯方向梯度的一个空间分量，颜色下标省略。以 $G(x,y)$ 表相应颜色的二点。

## 任意固定阶的界

固定 $P\ge2$，记 $\|\cdot\|_P$ 为 $L^P(\gamma)$ 范数。有 $A<\infty$ 与 $C_P<\infty$ 使以下各量至多为 $M_P=\exp(C_P(1+\tau)^A)$，允许增大 $C_P$。$A$ 不依赖 $P$。
$$
 \begin{gathered}
   \|p\|_P,\quad \|p^{-1}\|_P,\quad \|\dot p\|_P,\quad \|S\|_P,\\
   \sup_x(\|D_x p\|_P+\|D_x\dot p\|_P+\|D_x S\|_P),\\
   \sup_{x\ne y}\left(\|D_xD_y p-\tau^2 G(x,y)p\|_P
              +\|D_xD_y\dot p-\tau^2 G(x,y)\dot p\|_P\right),\\
   \sup_{x\ne y}\left(\|D_xD_y\log p-\tau^2 G(x,y)\|_P
                                +\|D_xD_y S\|_P\right).
 \end{gathered}                                                     \tag{1}
$$
空间上确界按本质上确界。还可取某固定 $s>2$，使前三行中与 $p,\dot p$ 有关的各个核再对一枚自由位置 $z$ 作 $D_z$ 后，其 $L^s_z L^P_\gamma$ 范数仍有同一界。特别地
$$
     U_x=pD_x S,\qquad H(x,y)=D_y U_x
$$
满足
$$
          \|U_x\|_P+\|H(x,y)\|_P+
                      \|D_z H(x,y)\|_{L^s_z L^P_\gamma}\le M_P .     \tag{2}
$$
$H(x,y)$ 不必对称。第一项 $U_x$ 对数据整体反号为奇。

用[完整白噪声的展开](../separated/white.md#密度和一阶导数)，
$$
        p=\sum_{n\ge0}\frac{\tau^n}{n!} I_n(S_n),\qquad
   \dot p=\sum_{n\ge0}\frac{\tau^n}{n!} I_n(\mathcal K S_n).
$$
对 $p$ 取一阶导数，或对二阶导数扣去 $\tau^2 Gp$，所得核分别是
$$
    \sum_{n\ge0}\frac{\tau^{n+1}}{n!} I_n(B_{x,n}),\qquad
    \sum_{n\ge0}\frac{\tau^{n+2}}{n!} I_n(B_{xy,n}).
$$
对 $\dot p$ 用 $\mathcal K B$，二点本身在特殊运动下不变。由[严格阶乘 (1)](anchor.md#结论)及高斯超收缩，各级数在所列范数中由
$$
             C_P(1+\tau)^2 \sum_{n\ge0}
                         \frac{(C_P\tau)^n}{(n!)^\eta}
$$
上盖。再作 $D_z$ 只需在一枚自由腿上先保留 $L^s_z$，其余自由腿用二阶范数，代价至多多一个 $C^n$ 与 $n$ 的固定幂。用 $n!\ge(n/e)^n$ 截在 $C_P(1+\tau)^{1/\eta}$，两侧分别求和即可。任一实时间的磁矩按流拉回，结论同样成立，逐项微分合法。由特征函数识别密度，负矩按[反超收缩](../separated/white.md#密度和一阶导数)在剂量 $a\tau$ 取二阶，$a^2\ge2(1+P)$。这一步对任意 $\tau$ 可用。

对 $S$、$\log p$ 及 $U$ 直接取商。特别地
$$
 H(x,y)=
 (D_yD_x\dot p-\tau^2G\dot p)
  - S(D_yD_xp-\tau^2Gp)-(D_y S)(D_x p).
                                                                    \tag{3}
$$
故 $H$ 及 $D_zH$ 的估计只需已控制的量。未扣的 $G(x,z),G(y,z)$ 也有一致 $L^s_z$ 界，必要时缩小 $s>2$。高斯 Sobolev 导数可先对正分母加常数，再由闭包取得。

## 任意投影与固定格

令 $\Pi$ 为任意有限秩正交投影。以 $\Pi^{\otimes n}$ 作用各阶自由腿得到 $p_\Pi,\dot p_\Pi$，令 $S_\Pi=\dot p_\Pi/p_\Pi$。对应一根和两根的级数，先只投影 $I_n$ 内的自由腿，不投影指定位置。由这些核按 (3) 定义 $H_\Pi(x,y)$，定义 $U_{\Pi,x}$ 同理。于是对任意正交窗基 $(e_a)$ 和数据方向 $D_a$，
$$
 \begin{aligned}
       U_a=p_\Pi D_a S_\Pi&=\int e_a(x)U_{\Pi,x}\,dx ,\\
       D_b U_a&=\int e_a(x)e_b(y)H_\Pi(x,y)\,dx\,dy .
 \end{aligned}
$$
积分包括颜色。二阶的奇项是 $\tau^2\langle e_a,G e_b\rangle$ 乘相应密度，仍然精确消去。只投影自由腿时，(1) 对指定位置的上界全保留。对再一枚自由梯度，在投影前的 $z$ 位置保留未投影核 $J_\Pi(x,y,z)$，使
$$
 D_b H_\Pi(x,y)=\int e_b(z)J_\Pi(x,y,z)\,dz,\qquad
 \|J_\Pi(x,y,\cdot)\|_{L^s_z L^P_\gamma}\le M_P .                   \tag{4}
$$
这是将每项中 $D_b$ 作用的那条腿保留到最后，其余投影只用二阶压缩，无须假设 $\Pi$ 是 $L^s$ 压缩。

在[每格两色单位窗](../separated/thin.md#一张表和一个比例)中取 $n=N^3$ 格，单窗支在体积 $1/n$ 的格中。则
$$
 \begin{aligned}
   \|D_a p_\Pi\|_P+\|D_a S_\Pi\|_P+\|U_a\|_P
                                                &\le M_P n^{-1/2},\\
       \|D_bD_a S_\Pi\|_P+\|D_b U_a\|_P          &\le M_P n^{-1},\\
       \|D_bD_a p_\Pi\|_P                       &\le M_P n^{-1+q/3}.
 \end{aligned}                                                       \tag{5}
$$
前两式只用窗的一阶范数，最后一式对相邻格或同格按 $G$ 在半径 $C/N$ 内的行积分，其余直接按点距。特别是最后一式中的幂严格小于 $-1/2$。

对每个固定 $\tau>0$，[全报告判据 (4)](../separated/white.md#真实数据下的得分)及[稀疏读取 (1)](../separated/thin.md#一张表和一个比例)照用，包括 $V_N\to E_\mu\|\nabla_W S\|_H^2$。这些证明中小剂量只用于级数与负矩，本页已给任意剂量。尚无随 $\tau\to\infty$ 一致的常数。
