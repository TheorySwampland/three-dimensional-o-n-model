# 真面量子奇算子的一荷首项

**原格推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，不要求 W。令 $s_x=(\cos\theta_x,\sin\theta_x)$，$a_r^2=E[s_0\cdot s_{r e_1}]$。用[真实首荷 (1)–(2)](../aperture/principal.md#两种真实预测)的 $B_r,H_R$，它们为实二维向量，$H_R=E[s_0\mid\mathcal Y_R]/a_R$，$\mathcal Y_R$ 为 $Q_R$ 整壁及以外真角。$B_r$ 仅依赖 $\partial Q_r$，$B_r/a_r$ 在递增盒中为鞅。给定量子算子 $T$，用[有界局部读数](proxy.md#真实格面)的整面波函数 $\eta_T=T\Omega$，与真格场耦合。下文用双线性配对，复系数需要共轭时先对读数作共轭。

## 结论

有固定 $\kappa>0$，对任意中心方片 $D_h=\Pi\cap Q_h$ 上关于自旋整体反号为奇的有界量子算子 $T$，存在关于 $T$ 线性的二维系数 $m(T)$，对 $R\ge C_0 h$ 有
$$
  \boxed{\begin{aligned}
        |m(T)|&\le C\|T\|/a_h,\\
        \left\|E[\eta_T\mid\mathcal Y_R]-2a_R\, m(T)\cdot H_R
             \right\|_1
             &\le C\,\frac{a_R}{a_h}(h/R)^\kappa\,\|T\| .
   \end{aligned}}                                                   \tag{1}
$$
一阶范数还可换为某个 $p'>1$，减小固定 $\kappa$ 即可。故对任意 $p\ge p'/(p'-1)$ 和外端 $F\in L^p(\mathcal Y_R)$，
$$
         \left|E[\eta_T F]-2\,m(T)\cdot E[s_0 F]\right|
                \le C\,\frac{a_R}{a_h}(h/R)^\kappa\,
                                    \|T\|\,\|F\|_p .                \tag{2}
$$
系数对所有外径、外表及外端次数共同。若 $T$ 自伴，$m(T)$ 为实，若又在第二坐标反射下不变，则 $m_2(T)=0$。$T$ 取对角乘子 $s_0^j$ 时 $2m(T)$ 为第 $j$ 个单位向量。$T$ 可以只用方片中任意子集。相应中心和格轴可一起平移、置换。

## 经典读数及反向估计

由[原格两阶尺度 (1)](../aperture/kernel.md)及[普通增长](../aperture/drift.md)，有固定 $d_+<3/4,\ \alpha>0$ 满足
$$
       a_h/a_R\le C(R/h)^{d_+},\qquad
                    d_R/d_h\le C(h/R)^\alpha,\quad
                     d_r=b_r/a_r^2 .
$$
对 $Q_l$ 内真角读数 $G$ 及 $\mathcal Y_R$ 的 $F$，$R\ge C_0 l$，有
$$
 \boxed{\quad
 \left|E[GF]-E[G]E[F]
               -\frac{2}{a_l}E[GB_l]\cdot E[s_0 F]\right|
         \le C\,\frac{a_R}{a_l}(l/R)^\alpha\|G\|_r\|F\|_p ,
         \qquad \frac1r+\frac1p\le\frac12 .
           \quad}                                                   \tag{3}
$$
事实上由[真实首荷式 (2)](../aperture/principal.md#两种真实预测)，联合律与密度 $1+2(a_R/a_l)B_l\cdot H_R$ 乘边缘积的两平方根之差在二阶范数中至多 $C(a_R/a_l)(l/R)^\alpha$。把两平方根之和乘 $GF$，用 Cauchy 和 Hölder，两律的边缘相同即得。允许两端各自使用私有报告。如果另有与内盒保持同样正距的共同资料 $Z$，也可把 $Z$ 作为外端的一部分。例如对给定 $Z$ 的固定 $F$ 之配对，把 (3) 中外端换为 $F$ 乘任意模至多一的 $Z$ 读数，即得
$$
 \big\|E[(G-E G)F\mid Z]
       -2a_l^{-1}E[G B_l]\cdot E[s_0 F\mid Z]\big\|_1
              \le C\,\frac{a_R}{a_l}(l/R)^\alpha\|G\|_r\|F\|_p.
$$
这一步不包括穿过间隔的预读表。

对反号奇的任意有界外端 $F$，另有
$$
        \|E[F\mid Q_l]\|_\infty
                     \le C(a_R/a_l)\|F\|_\infty.                   \tag{4}
$$
这里 $Q_l$ 表其真角。由马氏性先投影到 $\partial Q_R$，再给两面上的共同转角轨道。在内端固定时，外端剩余共同转角的第 $j$ 阶谐波由[任意相位与全对齐](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)上盖为两端接线的 $\tau_j(l,R)$。可先对有限外图作此积分，或把上一步投影后的有界函数直接当作壁函数。按[接线谐波](../aperture/kernel.md#两阶接线)，$\tau_1\lesssim a_R/a_l$，取 $C_0$ 大使其小于 $1/2$，且 $\tau_j\le\tau_1^j$。共同转角权的 Fourier 级数绝对收敛，奇读数没有零频，取和得 (4)。此处只用[共同转角 (2)](../wire.md#两张角表的共同转角)的有限图证明，两端角色互换，未用该页的共形假设。

## 系数与层间差

固定 $\theta\in(3/4,1)$，取[局部读数 (2)、(3)](proxy.md#真实格面)的 $G_l=G_l(T)$，定义
$$
                     m_l=E[G_l B_l]/a_l\qquad(l>h).
$$
若 $l\le l'\le 2l$，由鞅性与 $B_{l'}$ 的边界支撑，
$$
       |m_{l'}-m_l|
            =a_{l'}^{-1}|E[D_{l,l'}(T) B_{l'}]|
               \le C (h/l)^\theta\,\|T\|/a_l .
$$
其中只在投到共同较大壁之后使用 $D_{l,l'}$。因此 $m(T)=\lim_{l\to\infty}m_l$ 存在，且
$$
             |m(T)-m_l|
                   \le C(h/l)^{\theta-d_+}\,\|T\|/a_h .            \tag{5}
$$
对不在同一二进链的半径，最后补一次比例不超过二的比较。取 $l=2h$ 得 (1) 首行。线性、实性及内部反射结论由 $G_l$ 的定义。若 $T$ 是有界对角乘子，$G_l$ 是该乘子给定壁及面圈的条件均值，故 $m_l=E[T B_l]/a_l$；鞅性使它与 $l$ 无关，$E[H_l\cdot B_l]=1$ 及内部对称给出声明的归一化。给算子另选较大支撑方片时，$m(T)$ 也不变。此事还可在下节由一枚远端检验直接看出。

## 一份远表的全部奇测试

为证 (1) 的一阶界，取任一 $|F|\le1$ 的外端；因 $\eta_T$、$G_l$ 和主项均反号奇，可只取 $F$ 的奇部。记 $J=R/h$，取小的固定 $\beta\in(0,1)$，令 $l=\lceil h J^\beta\rceil$。只需处理充分大的 $J$。先用 (3)，
$$
         |E[G_l F]-2m_l\cdot E[s_0 F]|
                 \le C(a_R/a_l)(l/R)^\alpha\|T\| .
$$
由 $\|H_R\|_\infty\le C$ 及 (5)，将 $m_l$ 换成 $m(T)$ 另付 $C(a_R/a_h)(h/l)^{\theta-d_+}\|T\|$。

把 $l$ 逐次加倍，直到最后一档 $L$ 满足 $R/(2C_0)<L\le R/C_0$。每一档从 $s$ 到 $2s$，用[局部读数之差 (3)](proxy.md#真实格面)与 (4) 得
$$
        |E[(G_{2s}-G_s)F]|
            \le C(h/s)^\theta(a_R/a_{2s})\|T\|
            \le C(a_R/a_h)(h/s)^{\theta-d_+}\|T\| .
$$
各项之和至多首项右端的固定倍。最后把 $G_L$ 换成 $\eta_T$，由[条件代理 (2)](proxy.md#真实格面)只付 $C(h/R)^\theta\|T\|$。除以 $(a_R/a_h)\|T\|$ 后合计至多
$$
                  C\left[J^{\beta d_+-\alpha(1-\beta)}
                                      +J^{-\beta(\theta-d_+)}\right] .
$$
取 $\beta<\alpha/(d_++\alpha)$ 即给正的余隙。证明只在第一档调用两端主项；若每一档都只以二阶范数控制 $G_{2s}-G_s$，会丢掉 $\theta-d_+$ 的严格性。

对支撑选择的独立性，在 (1) 中用 $H_R^j$ 测试，$E[H_R^jH_R^k]=c_R\delta_{jk}$，$c_R\gtrsim1$ 由 $E[H_R\cdot B_R]=1$ 及 $B_R$ 一致有界。两份 (1) 相减再除以 $a_R$，取 $R\to\infty$ 即得唯一性。

最后 (1) 左侧的条件差有平凡二阶界 $C\|T\|$。与一阶式插值，若 $1/p'=1-\lambda/2$，则多付 $(a_h/a_R)^\lambda$，原来余隙变成其 $1-\lambda$ 倍。选择固定充分小的 $\lambda>0$ 后仍有正余隙，从而 (2) 得证。
