# 相邻两层之间的连续观测与整层旋转

研究推导，待复核。三维最近邻零场铁磁 XY。与[双角的实高斯记录](../erosion/bridge.md)不同，这里只用一份物理角，在每一处割面插入实二维高斯场。把预测量在不同割面上的损失精确相加，只需一个普通自旋的两点。其结果是，即使允许局部角的选择依赖整个记录，携带一荷的预测对记录的梯度也比按平面磁化线性预测所需的小一个幂次。下面还辨认整层转动中不能舍去的项。

## 一道割面

取任意有限连通截面 $D\subset\mathbb Z^2$ 上的自由长柱 $\mathbb Z\times D$，时间为第一坐标。先在有限长柱作以下变换，端面取自由边界。固定一条位置 $i\in D$，令 $o=(0,i)$，$Z=z_o=e^{\mathrm i\theta_o}$。在时间 $k$ 和 $k+1$ 之间，$k\ge1$，写 $X=(s_{k,j})_{j\in D},\,X'=(s_{k+1,j})_{j\in D}$。取 $t\in\mathbb R$，
$$
        a=\sqrt\beta e^{-t},\qquad b=\sqrt\beta e^{t},\qquad
        Y=aX+bX'+W
$$
其中 $W$ 是独立标准高斯，维数 $2|D|$。记
$$
 \begin{aligned}
      f_{k,t}(Y)&=\mathbb E[Z\mid Y],&
      m_-(Y)&=\mathbb E[X\mid Y],& m_+(Y)&=\mathbb E[X'\mid Y],\\
      M_k(t)&=\mathbb E|f_{k,t}|^2,&
      B_k(t)&=\mathbb E|\nabla f_{k,t}|^2 .
 \end{aligned}
$$
梯度只作用在 $Y$ 上。不同割面与 $t$ 取边缘观测即可，以下不要求这些高斯向量的联合取样。记 $g_D(l)=\langle s_o\cdot s_{l,i}\rangle$ 为无限长柱两点。

在无限长柱上有
$$
 \boxed{\begin{aligned}
    M_k(-\infty)&=g_D(2k),& M_k(0)&=g_D(2k+1),&
           M_k(+\infty)&=g_D(2k+2),\\
        -M_k'(t)&=2 B_k(t),&
        \nabla_j f_{k,t}(Y)&=a\operatorname{Cov}(Z,X_j\mid Y).
 \end{aligned}}                                                     \tag{1}
$$
特别对 $1\le l\le n$，
$$
 \int_{\mathbb R}\sum_{k=l}^{n}
             \frac{B_k(t)}{M_k(t)}\,dt
           =\frac12\log\frac{g_D(2l)}{g_D(2n+2)} .                  \tag{2}
$$
每项在任何固定有限参数范围都有限。

具体地，以 $\rho$ 为标准高斯测度，$U_t$ 为割面左半柱自由律上 $e^{aX\cdot Y-a^2|D|/2}$ 的平均，$V_{-t}$ 为右半柱自由律上 $e^{bX'\cdot Y-b^2|D|/2}$ 的平均。对 $Y$ 积分恢复 $e^{\beta X\cdot X'}$。故 $Y$ 的律正比于 $U_t V_{-t}\rho$，归一化常数不依赖 $t$。给定 $Y$ 后两侧独立，左半柱的归一平均就是 $f_{k,t}$ 所用的条件律。因此有 (1) 的协方差公式。取 $L=\Delta_Y-Y\cdot\nabla_Y$，则
$$
      \partial_t U_t=L U_t,\qquad
      \partial_t(U_t f_{k,t})=L(U_t f_{k,t}),\qquad
      \partial_t V_{-t}=-L V_{-t}.
$$
乘法公式给
$(\partial_t-L)(U_t |f_{k,t}|^2)=-2U_t|\nabla f_{k,t}|^2$，积分即得 (1) 末行的微分式。固定 $D$ 后半柱自由端的联合分布由正紧转移算子得到，有限长柱的全部公式可直接用这些端面分布代替，两端指数在任何紧 $t$ 区间都有可积的共同上界。

$t=0$ 时两半关于割面对称，由条件独立得中间值。对于趋向两端的参数，给定 $X$ 后 $Z$ 与 $Y$ 独立，给定 $Y$ 后 $Z$ 与 $X'$ 独立。故
$$
  \mathbb E|\,\mathbb E[Z\mid X']\,|^2
       \le M_k(t)\le\mathbb E|\,\mathbb E[Z\mid X]\,|^2 .
$$
当 $t\to-\infty$，$Y/a$ 在均方意义下恢复 $X$，用有界连续测试逼近其条件均值得上端取等。当 $t\to+\infty$，用只保留 $bX'+W$ 的观测代替 $Y$，与 $Z$ 的联合律变化在总变差下为 $O_D(a)$，因为先给定两层和 $Z$ 后只平移标准高斯。预测范数平方等于在 $|u|\le1$ 的可测测试上取 $\mathbb E[2\operatorname{Re}\bar Zu(Y)-|u(Y)|^2]$ 的上确界，故其变化也是 $O_D(a)$。只保留右层时的预测不超过直接看见右层的值。这就证明另一个端点。最后用过顶点面的反射得到 $g_D(2k),g_D(2k+2)$。积分后相邻两个割面的端点正好消去，证得 (2)。

## 平面上有一个幂次差距

以下 $\beta_\chi\le\beta\le\beta_c$，无需预设开温带。令 $R$ 为大整数，取 $D=[-A R,A R]^2\cap\mathbb Z^2$，$A$ 为固定充分大整数，$i=0$。记 $p>1$ 为[闭温带的严格幂次](endpoint.md#结论)，可以取小于 $3/2$。用 $\operatorname{Av}$ 表示在 $R\le k\le2R$ 的整数和 $-T\le t\le T$ 上取均匀平均，$T>0$ 固定。则
$$
 \boxed{\qquad
    \operatorname{Av}\frac{B_k(t)}{M_k(t)}
                     \le C_{A,T}(\log R)/R,\qquad
       \|\operatorname{Cov}(Y)\|_{\rm op}\le C_{A,T} R^{2-p}.
       \qquad}                                                       \tag{3}
$$
第一项用 (2)。事实上 $g_D(4R+2)\gtrsim R^{-2}$。可将 $Q_{A R}$ 的自由核放大到本柱，在原点与 $(4R+2,0)$ 之间用[触面后丢掉的质量](inside.md#带根闭迹与内部二荷)中 (7) 的证明。具体用普通链触及任一删去面时的反射 Cauchy 界，至多丢掉 $6g(\lfloor A R/2\rfloor)$，$g$ 是全格轴值。由[轴向下降 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)选 $A$ 使其不超过 $g(4R+2)/2$，再用[全尺度下界](../../../ising-to-o-n/work/infrared/sharpness/extension.md)。第二项将两层任一自旋分量的点积放大到全格，按横向位移求最大行和即可。

为使这个差距具有直接的观测意义，给定 $X,X'$，另用独立标准高斯 $W'$ 形成 $\widetilde Y=aX+bX'+W'$。在 $Y$ 的空间中令 $P_{\rm lin}$ 为到所有仿射函数的正交投影。则
$$
 \begin{aligned}
  \operatorname{Av}\frac{\mathbb E|f_{k,t}(Y)-f_{k,t}(\widetilde Y)|^2}
                          {M_k(t)}
          &\le C_{A,T}(\log R)/R,\\
  \operatorname{Av}
       \frac{\mathbb E|Y\cdot\mathbb E[\nabla f_{k,t}]|^2}
            {M_k(t)}
          &\le C_{A,T}R^{1-p}\log R .
 \end{aligned}                                                       \tag{4}
$$
首式是给定物理自旋后对高斯使用 Poincaré 不等式。第二式用 (3) 和 Jensen，它表明用梯度的均值作系数，所得线性预测远小于所需的量级。对任意一列仿射函数 $u_{k,t}$，若满足
$\|u_{k,t}\|_2^2\ge c M_k(t)$ 且均值为零，则逐点有
$$
       \frac{\mathbb E|\nabla u_{k,t}|^2}{M_k(t)}
                              \gtrsim R^{p-2}.
$$
另一方面，取 $\beta_\chi<\beta\le\beta_c$，沿正下密度的一组二进尺度，有
$$
         \|P_{\rm lin}f_{k,t}\|_2^2\gtrsim M_k(t)
                     \qquad(R\le k\le 2R,\ |t|\le T).               \tag{5}
$$
因此，在这些尺度上
$$
          \operatorname{Av}
          \frac{\mathbb E|\nabla f_{k,t}|^2}
               {\mathbb E|\nabla P_{\rm lin} f_{k,t}|^2}
                      \lesssim R^{1-p}\log R\to0 .                  \tag{6}
$$
这里说的是同一观测律、同一目标自旋的最优线性及全部预测，分母中的投影不能换成梯度的投影。

为证 (5)，先取满足 $g(R/2)\le Cg(8R)$ 的二进尺度，稍后说明怎样再作筛选。取 $A$ 更大使上节的触面损失对所有 $k\le 2R$、$|j|\le R$ 的 $(k,j)$ 也至多为 $g(8R)/2$。于是以二维向量的第一二分量读为复数，
$$
     \mathbb E\left[\bar f_{k,t}(Y)
                 \sum_{|j|_\infty\le R}(Y_{j,1}+\mathrm iY_{j,2})\right]
                          \gtrsim R^2 g(R).
$$
要在 (5) 中使用此式，还须该平面和的二阶矩至多 $C R^4g(R)$，不宜只用 (3)。在尺度选择时再要求
$$
         g(s)\le C(R/s)^{7/4}g(R)
                    \quad(1\le s\le R,\ s\text{ 二进}).              \tag{7}
$$
在 $\beta>\beta_\chi$ 时，或只要 $g(R)\ge c R^{-3/2}$，这样的尺度有正下密度。事实上令 $h_j=\log_2(2^{7j/4}g(2^j))$，其正增量至多 $7/4$，且 $h_j\ge j/4-C$，故历史纪录指标有正下密度。舍去 $g(R/2)>C g(8R)$ 的指标只损失任意小的上密度，因为相邻对数降幅非负且累计至多 $2j+O(1)$。在这些纪录尺度上，(7) 对平面和直接分壳给出了所需二阶矩。最后 $M_k(t)\le g_D(2k)\le g(R)$，故 Cauchy 给出 (5)。

上述证明中，$\beta_\chi<\beta\le\beta_c$ 时使用[二点倒数和](../../../ising-to-o-n/work/infrared/inverse.md#结论)得到所需的 $g(R)\gtrsim R^{-3/2}$。若 $\beta=\beta_\chi$，前面的 (1)–(4) 照常适用，这里不从 $R^{-2}$ 下界推出 (7)。

## 整层旋转的主项

以下不要求 (7)，取 $\beta_\chi\le\beta\le\beta_c$。令 $J$ 为每对实坐标上逆时针转九十度的正交阵，简写 $f=f_{k,t}$，$m=a m_-+b m_+$。有
$$
    \left| M_k(t)-\operatorname{Im}
                \mathbb E\,\bar f\, (Jm)\cdot\nabla f \right|\le B_k(t).
                                                                    \tag{8}
$$
事实上 $f(e^{uJ}Y)=e^{\mathrm i u} f(Y)$。故将 $m$ 换成 $Y$ 时，取虚部恰为 $M_k(t)$。$Y$ 的对数密度梯度是 $m-Y$。逐坐标分部，二阶差分被反对称阵消掉，余下为 $\sum_{i,j}J_{ij}\mathbb E(\partial_j\bar f)(\partial_i f)$，模至多 $B_k(t)$。

任取 $1/p<\gamma<1$，把截面分成边长介于 $R^\gamma$ 和 $3R^\gamma$ 的矩形，$P$ 为每格逐坐标平均。则
$$
    \boxed{\qquad
       \operatorname{Av}\left|
       1-\frac{\operatorname{Im}\mathbb E\,\bar f\,
                 [J(I-P)m]\cdot\nabla f}{M_k(t)}\right|
                \ \longrightarrow\ 0 .
       \qquad}                                                       \tag{9}
$$
要证的是大格平均部分即使经过 $|f|^2$ 加权仍然足够小。记 $L=R^\gamma$。对任一格 $C$，有
$$
       \Pr\left\{\left|
              |C|^{-1}\sum_{j\in C} m_j
                       \right|>u\right\}\le C_T e^{-c_T L^p u^2}.
$$
确实 $m$ 是 $a X+b X'$ 的条件均值，对线性指数先用 Jensen。两层任一同轴分量用普通磁场配对上界，每个格平均的方差至多 $C_T L^{-p}$，其偶矩不超过同方差高斯的相应矩。也可直接在 $\left|\sum z_j\right|^{2n}$ 中作[同号配对](../../../ising-to-o-n/work/loop/overlap.md)，至多 $n!$ 倍二阶矩的 $n$ 次幂。两层合并的系数非负且有界。故有上述尾界。

用 $|f|\le1$ 及 $M_k(t)\gtrsim R^{-2}$，任一格上面平均值平方在 $|f|^2/M_k(t)$ 加权后的均值至多 $C_T L^{-p}\log R$，直接在 $u^2=C L^{-p}\log R$ 处截断。于是
$$
   \operatorname{Av}\frac{|\mathbb E\,\bar f(JPm)\cdot\nabla f|}
                           {M_k(t)}
     \le C_{A,T}\Big(R^2 L^{-p}\log R\Big)^{1/2}
                   \Big(R^{-1}\log R\Big)^{1/2}=o(1).
$$
代回 (8) 即得 (9)。这说明整层角的转动方向不能用截面大格的平均场代替。这里的估计仍允许细格内的条件均值和条件响应相关，尚未从普通温度响应中取出控制该项的额外小量。
