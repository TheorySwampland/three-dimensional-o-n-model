# 一次真实磁通第二极点的权和阈值上的连续谱

**研究推导，待复核。** 沿用[单次磁通第二质量](mixed-pole.md)的量词。固定 $0<\mu=\sqrt{8\kappa}<2$，$d$ 充分小，$e$ 为充分弱的非零物理电荷。取任一配平聚点，以 $\rho_e$ 记[动能归一真磁通](proca.md#结论)的质量谱，变量为质量而非其平方。令
$$
       \tau=1+\mu,\qquad L=m_J+m_T,\qquad
       \Delta=L-M_{-+},\qquad v_*=\frac1{\log(1/\Delta)},\qquad
       \beta_*=\frac1{\pi(\tau^2-1)^2}.
$$
$L$ 和 $\Delta$ 都用同一聚点的实际质量。$v_*=c_{-+}e^2+O(e^4)$，$c_{-+}$ 如[静止系数 (1)](mixed-vertex.md#结论)。

## 结论

第二轻壳的质量谱权 $Z_2$ 满足
$$
         \boxed{\qquad
            Z_2=\rho_e\{M_{-+}\}
                 =(1+O(e^2))\,\frac{\beta_* e^2\,\Delta}{v_*^2}.
               \qquad}                                            \tag{1}
$$
存在固定 $h_0>0$，$\rho_e$ 在 $[L,L+h_0)$ 绝对连续，$L$ 处无原子。在 $0<h<h_0$ 密度严格正、实解析，并且
$$
     \boxed{\qquad
       \frac{d\rho_e}{dM}(L+h)=
             \frac{\beta_* e^2}
                  {(1-v_*\log(1/h))^2+\pi^2 v_*^2}
                 \Big[1+O\big(e^2+h(1+\log(1/h))^2\big)\Big].
                 \qquad}                                          \tag{2}
$$
常数可依赖 $\mu,d$ 及固定参数选择。特别对每个连续紧支 $f$，
$$
      \boxed{\qquad
        \lim_{e\downarrow0}\frac1{Z_2}
                    \int f\!\left(\frac{M-L}{\Delta}\right)
                                                       d\rho_e(M)
          = f(-1)+\int_0^\infty\frac{f(x)}{(\log x)^2+\pi^2}\,dx .
             \qquad}                                              \tag{3}
$$
(2) 是**每个充分小的电荷**的谱型结论，(3) 才取弱电荷极限。它与[先弱电荷取出的二次谱密度](../gauge/density.md#定理)在 $\tau$ 右侧相容。未由 (2) 断言高于所给区间或整个真实中性奇部的谱型。

## 两线积分在割两侧的延拓

在[混合分母](mixed-kernel.md#分母与对数项)处取总平面动量零，时间频率 $i d z$，写 $\delta=L-z$，$u=\log(1/\delta)$，割取 $\delta\le0$。在充分小固定圆中，
$$
           W(z)=u\,U_e V_e^\mathsf T+
                     R_0(\delta)+\delta u R_1(\delta),              \tag{4}
$$
$R_j$ 在整圆解析有界，实轴取实算子。说明为何正实侧的[原对数余项](pair-log.md#证明对数展开)确实可延到割的两边。

两线中至少一份正则，或平面相对频率不在零的小球内，给整个小圆上的解析有界项，按原证明使用相对坐标的指数权。两条都取时间极部，积去相对时间频率后，在平面小球中的分母为
$$
            1-\exp[-d(\delta+\xi(k))],
      \qquad
          \xi(k)=\sqrt{m_J^2+|k/d|^2}
                   +\sqrt{m_T^2+|k/d|^2}-L.
$$
分子包括外部两份相对权、矩阵留数、平面相位和一个时间几何比的非负整数次幂。幂次为相对时差的绝对值，比值的选择按时差符号决定。由[真实极部的动量解析性](pair-spectrum.md#实际奇块的可用条带)及[站部同样的性质](mixed-kernel.md#分母与对数项)，分子在 $k,\delta$ 的固定复邻域按全部矩阵元绝对和解析有界。幂次与相位的增长由 $w$ 的相对指数支付。对平面方向先作角平均，Taylor 级数只留半径偶次，故结果是 $|k|^2$ 的解析函数。$\xi$ 对 $|k|^2$ 的原点导数严格正，且一致远离零。选小固定 $\xi_0>0$，将 Jacobian 和解析的 $(\delta+\xi)/(1-\exp(-d(\delta+\xi)))$ 一并纳入，剩下
$$
                           \int_0^{\xi_0}
                          \frac{A(\xi,\delta)}{\xi+\delta}\,d\xi .
$$
减去分子在 $\xi=-\delta$ 的值后积分解析；所减项给
$A(-\delta,\delta)(\log(\xi_0+\delta)-\log\delta)$。原点系数按[混合对数式 (2)](mixed-kernel.md#分母与对数项)即 $U_e V_e^\mathsf T$。所有剩余项按解析或 $\delta u$ 乘解析归类，得 (4)。

## 外端的精确常数

写[一次面符号 (5)](mixed-pole.md#共同分母和外部测量)为
$$
        \mathcal S(z)=A(z)+P(z)(u^{-1}I-C(z))^{-1}Q(z),
                 \qquad C=V_e^\mathsf T K(I-RK)^{-1}U_e,
                 \quad R=R_0+\delta u R_1 .                         \tag{5}
$$
这里 $C$ 是二阶矩阵，$P,Q$ 都为二阶，不表示平移或基本协方差。对 $\delta$ 为正实或割上下边，
$$
   P=e P_*+O(e^3+e|\delta|),\qquad Q=e Q_*+O(e^3+e|\delta|).
$$
以 $b(s)=(\exp s-1)/s$，$b(0)=1$，$b_d(s)=b(ds)b(-ds)$，则
$$
                     P_* Q_*=-\frac{\tau b_d(\tau)^2}{2}\,
                                               \beta_* I_2 .       \tag{6}
$$
给出归一核对。按[非零面波的计算](mixed-vertex.md#外部的实际面)，在早、晚两端分别让一枚切向面波以 $\pm\tau$ 增长。其物理主像的横向响应为九十度转向后乘常数 $a_+,a_-$，有
$$
            a_+a_-=\frac{d\, b_d(\tau)}
                               {d^6(1-\tau^2)^2}
                      (\exp(d\tau)-1)(\exp(-d\tau)-1)
                  =-\frac{\tau^2 b_d(\tau)^2}{d^3(1-\tau^2)^2}.
$$
确实 $P_{\rm label}$ 在键块给 $\sqrt d$ 倍平均，细自由核按物理体积测度写，粗站和替换 Fourier 积分的主像再给 $d^{-3}$，见[粗细协方差](../gauge/label.md#物理高斯核)。亦可直接把一份主像通过 $P_{\rm label}$ 再映回粗键，得到[裸键主项](coarse.md#键块的逆在更宽带中解析) $b_d(\tau)/(d^2(1-\tau^2))$。两端的粗旋度给最后两个差分，时间原点偏移相消。每端三阶物理顶点给 $-2d^3 a_\pm$（已除以 $e$），两条内线的端值给 $1/(2\sqrt\mu\,d^2)$，双线对数权给 $\sqrt{d\mu/(2\pi\tau)}$，两端转向正交。相乘即 (6)。

## 真实根的留数

[混合奇部的可见性证明](mixed-pole.md#奇部的一次面)在 $\delta=\Delta$ 已给
$$
                         C(L-\Delta)=v_* I_2 .
$$
在 (5) 中 $\partial_z(u^{-1})=-v_*^2/\Delta$，而 $\partial_z C=O(e^2+e^4|\log\Delta|)=O(e^2)$，由 (4) 及 $K=O(e^2)$ 在固定带内全纯即可。因此 $\mathcal S$ 在 $z=M_{-+}$ 的留数为
$$
          -\frac{\Delta e^2}{v_*^2}
                               \big[P_*Q_*+O(e^2)\big].
$$
另一方面按[实际粗面的谱折回式 (6)](proca.md#从采样后的真流恢复原子)，在这一点只有零像奇异，给
$$
          \operatorname{Res}_{z=M_{-+}}\mathcal S
              =\frac{M_{-+}}2 b_d(M_{-+})^2\, Z_2 I_2 .
$$
由于 $M_{-+}=\tau+O(e^2)$，(6) 给 (1)。又 $C(L)$ 的本征值模与 $e^2$ 同阶，故沿 $z\uparrow L$ 跨过第二极点以后，(5) 在阈值点有有限极限。正谱不可能在 $L$ 有原子。

## 切口的跃变

令 $z=L+h\pm i0$，$l=\log(1/h)$，$u_\pm=l\pm i\pi$，$D_\pm=u_\pm^{-1} I-C_\pm$，下标表示 (5) 各量在相应边的值。定义
$$
           a_\pm=u_\pm^{-1}-v_* ,\qquad
                 H=1+l,\qquad
                 b_0=|1-u_+v_*|.
$$
这里 $a_\pm$ 与前面计算主像的两个常数无关。由 $b_0\ge\pi v_*$，$v_*\asymp e^2$，以及 (4)–(5)，
$$
 \begin{split}
    \|C_\pm-v_* I\|
       &\le C\left[e^2(h+\Delta)
                    + e^4(hH+\Delta\log(1/\Delta))\right],\\
    \|C_+-C_-\|&\le C e^4 h,\qquad
    \|P_+-P_-\|+\|Q_+-Q_-\|\le C e^3 h,\qquad
                            \|A_+-A_-\|\le C e^2 h .              \tag{7}
 \end{split}
$$
确实只有 $R$ 的跃变参与，$C$ 中须左右各有一份 $K$，$P,Q$ 须有一份 $K$，$A$ 用两端的 $O(e)$ 顶点。所有其余核在固定圆内解析，实轴取实值。又
$$
         |a_\pm|^{-1}=|u_\pm|/b_0,\qquad
       \|C_\pm-v_* I\||a_\pm|^{-1}
                          \le C\big(e^2+h H^2\big).
$$
最后一步中 $h$ 项直接用 $b_0\ge\pi v_*$，$\Delta$ 项用
$|u_\pm|/b_0\le C/v_*^2$ 及 $\Delta=\exp(-1/v_*)$。取 $h_0$ 小再取 $e$ 小，可使右端小于 $1/2$，故
$$
                D_\pm^{-1}=a_\pm^{-1}
                         \big[I+O(e^2+hH^2)\big] .                 \tag{8}
$$

取 (5) 的跃变除以 $2i$。逆矩阵的跃变为
$$
   \frac{D_+^{-1}-D_-^{-1}}{2i}
      =D_+^{-1}
           \left(\frac{\pi I}{|u_+|^2}
                       +\frac{C_+-C_-}{2i}\right)D_-^{-1}.
$$
由 (6)–(8)，其两侧分别接 $P_+, Q_-$ 后，得到
$$
          -\frac{\pi e^2\tau b_d(\tau)^2\beta_*}{2 b_0^2}
                              \big[I+O(e^2+hH^2)\big].
$$
另外两份外端的改动至多 $C e^4 h H/b_0$，直达项的跃变至多 $C e^2 h$。两者除以 $e^2/b_0^2$ 至多 $C h H^2$，因 $b_0\le C(1+e^2 H)$。这证明 $\mathcal S$ 在切口上的虚部为上式。这里直接计算跃变，避免在靠近极点时将一个很大的实部误差误用作虚部界。

对每个 $0<h<h_0$，上述分支在本点的复邻域内解析，因 (8) 给实边可逆。由实际粗面折回式的 Stieltjes 反演，零像的谱密度等于 $\mathcal S$ 的任一对角元上边虚部乘 $-2/(\pi (L+h)b_d(L+h)^2)$，非零像在此解析且实轴为实。可对任意紧子段使用一致的边值反演，故无奇异部分。代入上式并用 $L=\tau+O(e^2)$ 得 (2)，缩小 $h_0$ 后密度严格正。最后取 $h=\Delta x$，则 $b_0^2=v_*^2((\log x)^2+\pi^2)$，在每个固定 $x>0$ 代入 (1)–(2)。在 $0<x\le R_*$ 上以常数倍 $1/((\log x)^2+\pi^2)$ 支配，负半轴只有第二极点在紧窗内。由此得 (3)。
