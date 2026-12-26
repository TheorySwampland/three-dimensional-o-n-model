# 逐点固定主磁参数的临界报告

**研究推导，待复核。** 采用[补偿磁场的频率估计](frequency.md)中三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点先取周期热力学极限、W 和可积二荷纪录及共同子列。继续用该页 $U,W,B,\overline M,\Delta,x$，$D_*=\prod_{j\ge2}(1-\ell_j^2)^{-1/2}$。$\mathcal L$ 为单层磁根剖面。

## 主模式局部极限

给定 $a>0$，在整个 $\mathbb R^N$ 上连同每个固定阶导数一致有
$$
   \boxed{\quad
     \left(\frac a\pi\right)^{N/2}
          \mathbb E e^{W-a|\overline M-u/\eta|^2}
          \longrightarrow
              (2\pi)^{-N/2}D_*^N\,\mathcal L(u)^2 .
            \quad}                                                 \tag{1}
$$
确实左边关于 $u$ 的傅里叶变换是 $e^{-\tau|\xi|^2/(4a)} A(0,\xi)$。由[全耦合极限](integer.md#二次型的一根大特征值)和[全耦合压强](terminal.md)，逐点收敛到右边的变换。$|\xi|\le c_*/\tau$ 用[频率估计 (1)](frequency.md#结论)，其外用 $|A|\le C$ 与高斯尾。故乘任一固定多项式之后仍在一次均值中收敛。反演即得 (1)。

## 独立实场图的指数矩

写 $h=u/\eta$，$\mathbb P_h$ 表在单层以 $e^{h\cdot M}$ 倾斜归一，$\mathbb E_h$ 表两份独立的同一倾斜。沿任意有界的 $u$ 序列，
$$
 \boxed{\quad
       \mathbb E_h e^B\longrightarrow D_*^N ,
       \qquad e^B\ \text{在 }\mathbb P_h^{\otimes2}\text{ 下一致可积}.
       \quad}                                                       \tag{2}
$$

只须看 $u\to u_*$。置 $\mathcal L_R(u)=e^{-|h|^2/2}\mathbb E e^{h\cdot M}$。由 (1) 取 $a=1$，
$$
   \begin{aligned}
     \mathcal L_R(u)^2\mathbb E_h e^{B-|\Delta|^2/4}
        &=\mathbb E e^{W-|\overline M-h|^2}\\
        &\longrightarrow 2^{-N/2}D_*^N \mathcal L(u_*)^2 .
   \end{aligned}                                                     \tag{3}
$$
按[独立实场的联合极限](../largefield/pressure.md#初始强场的重叠)，$\mathcal L_R(u)\to\mathcal L(u_*)>0$，$B$ 趋于主模以外两组独立高斯的内积，指数期望是 $D_*^N$。$\Delta$ 趋于与其独立的协方差 $2I_N$ 的中心高斯。因此 (3) 的非负量有匹配的一次矩，$e^{B-|\Delta|^2/4}$ 一致可积。

给差模式留出余量。固定 $0<a<1$，在原图的每层先乘 $e^{-a|M-h|^2/2}$，再按两层共同的 $e^W$ 归一。此时[差模式界 (8)](../duplicate/approach.md#同一场的竖边展开)仍对主磁窗成立，因为层内的改权相同。故对 $b+a/4<1/2$，有
$$
 \begin{aligned}
       \mathbb E e^{W-a|\overline M-h|^2+b|\Delta|^2}
         &\lesssim_{a,b}
             \mathbb E e^{W-a|\overline M-h|^2-a|\Delta|^2/4}\\
         &\le\mathbb E e^{W-a|\overline M-h|^2}\lesssim_a1.
 \end{aligned}                                                       \tag{4}
$$
最后用 (1)。取 $b>1/4$，即由 (4) 控制
$\mathcal L_R(u)^2\mathbb E_h e^{B+(b-1/4)|\Delta|^2}$。因此在 (3) 撤去差模式权时，$|\Delta|$ 很大的贡献可一致去掉，其余部分用 (3) 已得的一致可积性。这就证明 (2)。

## 位置余量的完整报告

令 $P=I-vv^{\mathsf T}$，$\gamma$ 是 $PY$ 的本征坐标所用的标准高斯噪声律，$L_\perp$ 是[高斯余模式的密度](../onset/report.md#整份密度)。对固定 $\beta\ge0$，有
$$
 \boxed{\begin{aligned}
  &\sup_{u\in\mathbb R^N}\left\|
      \mathbb E \exp\{h\cdot M-|h|^2/2-\beta|M-h|^2/2+
                                \langle w,PY\rangle-\|PY\|^2/2\}
        -(1+\beta)^{-N/2}\mathcal L(u)L_\perp(w)
                 \right\|_{L^2(d\gamma(w))}\longrightarrow0 .
 \end{aligned}}                                                      \tag{5}
$$
$\beta=1$ 是[主报告 (1)](../onset/report.md#整份密度)中的 $F_R$ 逐点取 $u$。$\beta=0$ 的平方范数正是[此前的径向函数](radial.md) $f_R(u/\eta)$。

对有界 $u$，先取收敛子列。在有限个噪声坐标的有界连续测试上，高斯平移和独立实场的单层极限给弱收敛。平方范数是
$$
       \mathcal L_R(u)^2\mathbb E_h
          e^{B-\beta(|M-h|^2+|M'-h|^2)/2} .
$$
由 (2)，其极限是 $\mathcal L(u_*)^2 (1+\beta)^{-N}D_*^N$，即目标范数平方。强收敛随之成立。若 $|u|\to\infty$，则实际项的平方范数至多
$$
       \mathbb E e^{W-|\overline M-h|^2+|\Delta|^2/4}
               \lesssim\mathbb E e^{W-a|\overline M-h|^2}\to0
$$
用 (4) 第一行和 (1)。目标项也趋零。因此得到所列整个实空间的上确界。

同理，[全纯报告 (4)](radial.md#单层全纯报告)直接对 $d\gamma$ 给强收敛，$u$ 可取整个实空间，差模式的频率参数 $b$ 取任意固定紧集。使用同一证明，逐个收敛的参数序列用 (2) 代替几乎处处结论，无穷远直接用上述上界。由此也得到确定 $u$ 的余模式各阶矩张量在阶乘平方和中的强收敛。

上述结论还可全部只在前 $k$ 轴上使用，$1\le k\le N$，以 $k$ 替换公式中的维数幂，主磁源在这些轴内。由[频率估计的部分颜色版本](frequency.md#只对部分颜色耦合)，(1) 保留。差模式与实场极限均可只看这些轴，故证明不变。
