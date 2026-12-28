# 单调磁弧的非磁斜率是近一次小量

**原格研究推导，待复核。** C208 在 [C207](crossing.md#结论) 的情形下工作，先固定 $\epsilon_0\ll1$ 用于该页角度。以下 $h$ 始终为 C205 的正向行，另写
$$
          z=\langle e,h_{\rm det}(Z_t^0)\rangle
$$
为 [C183](detector.md#结论) 的探针，$Z=Z_t^0$。取
$$
              J=I(C_*R),\qquad R=\sup_{[0,T]}|h|+H^{-6}
$$
如 C206，$C_*$ 充分大。调整单位磁向量 $m$ 的号使 $M=\langle m,V\rangle>0$ 在 $J$，$s=\int M\,dt$ 作参数，点上方的点记 $s$ 导数。取 $J$ 中的一个闭段 $K$，用 $s$ 计长度。记
$$
 \begin{gathered}
      a=\sup_K z,\qquad u=X/M,\qquad
           k=\langle m,Dm\rangle,\qquad n=\langle m,D e\rangle,\\
     Z^0=\Pi Z,\qquad b(s)=\mathcal T(Z^0)(m,e,e),\qquad
                  \mathcal T=4\pi \mathcal T_0 .
 \end{gathered}
$$
这里 $\Pi$ 取积荷中性部分，$D=D_*$ 仍为实际矩阵。$b$ 不是报告倍率。

## 结论

固定任意小的 $\epsilon>0$，在对应的固定邻域和门槛下有 $z\asymp h>0$。若 $K$ 长度至少为 $a^{\epsilon/2}$，则
$$
 \boxed{\begin{aligned}
     \sup_K |b|&\le C_\epsilon a^{1-\epsilon},\\
      |u|+|\dot z|&\le C_\epsilon a^{1-\epsilon},\\
          |k|+|n|+|\dot M|&\le C_\epsilon a^{2-\epsilon}.
 \end{aligned}}                                                       \tag{1}
$$
后两行去掉 $K$ **右端**长 $C_\epsilon a\log(\mathrm e/a)$ 的部分。取固定长度真实穿越时可以先在两端留一点余量。没有按 $a$ 对 $K$ 中各处的活动作下盖。这里 $u$ 是速度之比，无须 $M$ 大于活动的某个固定幂。

## 使余量能除以速度

在 [C206 (1)](cone.md#结论) 所得开段上直接用[对称矩阵的两端估计 (2)](../occupation/sign.md#两端估计)，如 C207 的证明。因换用的 $p$ 不超过初始 $p$，取大一些的 $C_*$ 后，在 $J$ 上有
$$
             v\ge p^{-7},\qquad M\asymp v,\qquad |u|\le1/4,\qquad
                        v\le C h^2 .
$$
故 $h\gtrsim p^{-7/2}$。这里 $p$ 取 C205 的原函数值，$p^{-100}/v\le p^{-93}$，更高的原始余量也可用。以下的所有阶均可吸收这样的尾。

在趋于基点的缩邻域列，任取 $J$ 内一列时刻。由 [C205](strip.md#在两个速度范围读伸缩矩阵)，只可能是该页 (5) 的情形，因 $|q|<c h/8$。又 $M=o(v+h^2)$ 故 $v=o(h^2)$。该处 $r=h^{1+o(1)}$，$r$ 的任一固定倍数对数窗有可比的 $|e_i|$。在此窗还可取
$$
                       w_j=o(h^2).
$$
说明这个较强的上盖。先用 $|V'|\le o(1)v+O(p^{-4000})$ 得窗内 $w_j\le r^{2-o(1)}$。由 [C199](every.md#计数和带权表) 同一窗口的读法得 $P_{\rm hi}V=O(h v)+O(p^{-100})$，$\|P_A D\|\le C h$ 在中心用 C205 (2)，在窗口内以 $\int w$ 的变化保持。于是 $|V'|\le C h v+O(p^{-100})$，积分这一对数段确实只损 $1+o(1)$。需要稍小折扣指数的表可先在更大的固定倍数窗口直接用此式，再用窗口外的指数尾。

所以 [C153](jacobian.md#两种导数精度)、[C183](detector.md#结论)、[C194](orbit.md#结论) 都能应用。后两页所用的 C176 起层只用同一份共同参照、各对数窗口和 C168 上盖，见 [C199](every.md#结论)。固定小 $\xi>0$ 后有
$$
 \begin{aligned}
     z&=h(1+o(1)),&\quad
       k&=O_\xi(z^{2-\xi}),&
                   |P_{\rm hi}V|&\le C z v,\\
      \|Z-Z^0\|&\le C z,&
       n&=-b z+O_\xi(z^{2-\xi}),&
                      \dot z&=u+O(z).
 \end{aligned}                                                       \tag{2}
$$
核实 $n$。C194 (1) 用输入 $z e$。其中 $\|D e\|+\|D m\|\le C z$，故 [Codazzi 三槽 (2)](../extended/codazzi.md#结论) 只另付 $O(z^2)$。换回 $Z^0$ 时已乘一份 $z$，亦然。若从最近报告时刻换到当前时刻，$D,\mathcal T,z$ 只变 $O(v)$。$z$ 的导数则直接在连续时间由 C183 取。$k$ 用 $\widetilde F=0$。由此在固定精度的全部式子中可用最坏列固定邻域，保留 $z\asymp h$。$Q$ 所固定的 $c>0$ 与 C206 给
$$
                    c_0\le -d/z\le C_0 .                            \tag{3}
$$

## 沿磁位移反解非磁角度

由 $V'=-DV+O(v^2)$、$D$ 的对称性及 (2)，
$$
 \begin{aligned}
        \dot M&=-k-nu+O(z^2),\\
       \dot X&=-n-d u+O(z^2),\\
        \dot u&=A(s)\big(L(s)u+(1-u^2)b+E\big),\\
    A(s)&=z/M\ge c_1/a,\qquad L(s)=(k-d)/z\asymp1,\qquad
                                    |E|\le C_\xi a^{1-\xi}.
 \end{aligned}                                                       \tag{4}
$$
这里 $O(z^2)$ 中的激发项由交叉块 $O(z)$ 再乘激发速比 $O(z)$。$A$ 只有下盖。$L$ 的正性是使用正自三点的地方。$|b|$ 及 $|\dot b|$ 共同有界，由 [表速度 (2)](../extended/flow.md#结论) 及 $M\asymp v$。

设 $K$ 右端为 $s_1$。向左积分 (4)，核用
$$
   W_s(t)=\exp\left(-\int_s^t AL\right) A(t),\qquad
             g(s)=\int_s^{s_1} W_s(t)(1-u(t)^2)\,dt .
$$
因 $0<c_2\le L\le C_2$，积分 $\int W_s$ 共同有界，$\int (t-s)W_s(t)\,dt\le C a$，在 $s_1-s\ge a$ 还有 $g(s)\ge c_3>0$。这仅用 $W_s$ 等于负指数因子的负导数除以 $L$。在
$$
               K^-=\{s\in K:s_1-s\ge C_4 a\log(\mathrm e/a)\}
$$
取 $C_4$ 足够大，端值贡献小于 $a^2$。将 $b(t)$ 换为 $b(s)$ 得
$$
 \boxed{\qquad u(s)=-g(s)b(s)+O_\xi(a^{1-\xi}),\qquad
                     0<c_3\le g(s)\le C_3.\qquad}                 \tag{5}
$$
该式不假定 $z$ 在核作用的时间内与端点值接近。

## 用单调段数限制混合读数

对预定任意有限阶 $N$，在表的严格间距上定义
$$
      f_0(U)=\mathcal T(U)(m,e,e),\qquad
          f_{j+1}(U)=D f_j(U)\,\mathcal V(U)m
                           \qquad(\Pi U=U,\ j<N).
$$
$\mathcal V$ 取[折回的全纯表方程](../extended/flow.md#结论)。所用函数和各自的一次导数有共同上界，只须预留有限次空间损失。由 (2) 及中性表上 $\Pi\mathcal V(U)e=0$，有
$$
                \dot Z^0=\mathcal V(Z^0)m+O(a),\qquad
            \partial_s f_j(Z^0)=f_{j+1}(Z^0)+O_N(a).
$$
这里未用 $u$ 的改进，因 $|u|\le1/4$。在 $K^-$ 内任一长度 $\lambda\le1$ 的小段，逐次积分，得 $b$ 与一个次数小于 $N$ 的实多项式 $P$ 的上一致误差至多 $C_N(\lambda^N+a\lambda)$。

取 $0<\xi<\epsilon/2$，$\lambda=a^{\epsilon/2}/2$，$N>2/\epsilon$。在该小段有
$$
             \dot z=-g P+O_\epsilon(a^{1-\xi}).
$$
按多项式的实零点将小段分成至多 $N$ 份同号段。若恒为零无需分开。每段 $\dot z$ 的有号积分模至多 $2a$，故
$$
             \int |P|\le C_\epsilon(a+\lambda a^{1-\xi}).
$$
按固定次数多项式的范数等价，$\sup |P|\le C_\epsilon(a/\lambda+a^{1-\xi})$。让小段走遍 $K^-$，得 $|b|\le C_\epsilon a^{1-\epsilon}$。剩余的右端只用 $b$ 的 Lipschitz 界。再代入 (2)、(4) 及 (5)，即得 (1)。
