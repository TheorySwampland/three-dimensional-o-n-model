# 一枚有界局部制备的热损失

**条件定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$ 取 [W](../normalization.md)。采用[物理单磁测试](../weakform/probe.md)的
$$
  H_0=P_u,\quad p=P_v,\quad k=P_y,\quad Q_0=P_{y^2},\quad
  d=\Delta-1/2,\quad \alpha=1-2d .
$$
令 $\mathcal M=M(W_0)$，$W_0=\{u>0,\ v<0\}$，$J,\Delta_W$ 为楔模共轭和模算子。以 $T(x)$ 表物理平移。以下只问**一个固定的自伴收缩**，它可取在右楔内一只严格紧支局部窗中，对平移按算子范数光滑。既不要求这枚算子的真空向量恰好在一次空间内，也不要求对整个有界制备族给任何一致常数。

## 要测的积分

对 $b\ne0$、$s>0$，记
$$
        A_b=e^{-ibH_0}e^{-iQ_0/b},\qquad
        U_b(s)=A_{be^s}^* A_b,\qquad J_b=A_b J A_b^* .
$$
对向量 $\eta$ 写
$$
  \mathcal J[\eta]=
      \sum_{n\ge1}e^{-\alpha n}
           \int_0^\infty \|(U_b(n)-U_{-b}(n))\eta\|^2
                                             \frac{db}{b^2} .
$$
取下节给出的 $X$，$\xi=X\Omega$。下列任意一个数有限，即有全阶磁共形。
$$
           \boxed{\qquad \mathcal J[\xi]\quad\text{或}\quad
                             \mathcal J[\Delta_W^{1/4}\xi].\qquad}   \tag{1}
$$
第二项等价于
$$
     \sum_{n\ge1} e^{-\alpha n}
          \lim_{b\downarrow0}
            \frac{\langle A_b\xi,(J_b-J_{be^n}) A_b\xi\rangle}{2b}
                              <\infty
$$
由[模中点与两份共轭](../weakform/probe.md#两个模共轭)。因 $X$ 自伴，$\xi$ 在右楔标准实空间，故该处的中点等式适用。没有平面压强、角向域或曲率符号条件；尚未在 XY 上得到 (1)。

## 制备

固定实非负非零紧支 Gevrey 磁窗 $f$，支在 $u>2,\ v<-2$；另取实非负 Gevrey 函数 $h$，支在原点一个充分小的邻域，积分一。二者可取相同的阶 $1<\sigma<1/\Delta$。以第一实磁分量 $\phi$ 定义
$$
          B(t)=\int h(x)\operatorname{Ad}T(x)
                           \big(\sin(t\phi(f))\big)\,dx .
$$
这是自伴收缩，积分按弱算子意义取。[强局域性](../modular/local.md)保证它在一个固定局部代数内，支撑的 $u,v$ 两侧可取 $u>1,\ v<-1$。因卷积核 $h$ 光滑，$B(t)$ 按算子范数对平移光滑，每一阶导数上界与 $t$ 无关。

用 $C_\rho$ 实现
$$
           (u,v,y)\longmapsto (u,\rho v,\sqrt\rho\, y)
                                    \qquad(\rho>0).
$$
这是物理伸缩和楔推进的乘积。因此保持楔，和 $\Delta_W$ 交换，而且
$$
           C_\rho^* H_0 C_\rho=H_0,\qquad
           C_\rho^*p C_\rho=\rho^{-1}p,\qquad
           C_\rho^* Q_0 C_\rho=Q_0 .                               \tag{2}
$$
最后一式由[光面测度的二次矩](../action/moment.md#无穷远不留权)的缩放律，也可由 $v=-c y^2$ 的切楔族在该变换下不变及模群唯一性得到。

置
$$
   \rho_j=2^{-j^2},\quad a_j=2^{-j^3},\quad t_j=1/j,\qquad
   X=\operatorname{Ad}e^{-ip}\left(
                 \sum_{j=1}^\infty a_j C_{\rho_j}B(t_j)C_{\rho_j}^*
                             \right).
                                                                    \tag{3}
$$
因为 $\sum a_j<1$，$X$ 是按范数收敛的自伴收缩。末次平移将所有窗移至 $v<-1$，而 $u$ 保持严格正，整个支撑闭包包含在右楔内的一个有界开集，亦可取一个稍大的轴平行光坐标盒。每一阶平移导数至多额外付 $C_l \rho_j^{-l}$，和仍可收敛。式 (3) 的全部参数都与热损失积分中的 $n,b$ 无关。

## 一个图闭包的后果

取 $E_0=\operatorname{Dom}\sqrt{H_0}$，记
$$
          \mathcal D=\{\eta\in E_0:\mathcal J[\eta]<\infty\}.
$$
由 (2)，$\mathcal D$ 线性，且在 $C_\rho$ 和 $p$ 的全部有界谱乘子下不变，因 $p$ 与 $H_0,Q_0$ 强交换。若其 $E_0$ 图闭包中含有以下两份输入之一在某一正紧 $p$ 段上的截断，且磁迹在一份正测度的纤维上非零，即有共形。
$$
                    \xi_0=\phi(h*f)\Omega,\qquad
                         \xi_1=\Delta_W^{1/4}\xi_0 .
$$
这是[单磁输入的闭包条件](../weakform/trace.md#结论)和[横向自由分解 (4)](../weakform/probe.md#横向自由因子)的直接应用。具体地，取逼近列，仍截在该 $p$ 段。因 $H_0=p^{-1}(k^2/4+H)$，其中 $H=\mathsf M^2/4$，取子列后在几乎处处 $(p,k)$ 上按 $\operatorname{Dom}\sqrt H$ 的图范数收敛。每个逼近在几乎处处同一组纤维上满足质量版的加权积分有限。若纤维不在 $R$ 域，可先对它用[正时极限的流动截断](../weakform/outward.md#流动截断的配对)，见[图闭包的处理](../weakform/trace.md)。即给有界半径截断后的同类有限积分轨道，初值按实际能量图收敛。因而极限纤维在所需闭包中。

由[磁迹计算 (6)](../weakform/probe.md)，在 $k=0$、充分小的正 $p$ 处两份输入的磁迹都非零；$h*f$ 非负非零且严格支在楔内，第一份的磁迹按 $u^{-d}e^{ivp}$ 积分，第二份按 $u^{-d}e^{vp}$ 积分，均再乘一个非零的 $p$ 因子。由连续性可固定一段 $0<c<C<\infty$ 使上述正测度条件满足。记 $P=\mathbf1_{[c,C]}(p)$。

## 分开各尺度

写 $v_0(t)=B(t)\Omega,\ v_1(t)=\Delta_W^{1/4}B(t)\Omega$。两份都有
$$
 \begin{aligned}
          v_i(t)/t&\longrightarrow \xi_i\quad\text{于 }E_0
                                                        \quad(t\downarrow0),\\
       \|\mathbf1_{p\ge L}v_i(t)\|_{E_0}
                    &\le C' t\, e^{-c' L^{1/\sigma}}
                                      \quad(0<t\le1,\ L\ge1).
 \end{aligned}                                                      \tag{4}
$$
对 $i=0$，$\sin(t\phi(f))\Omega/t\to\phi(f)\Omega$ 按谱定理在原空间成立，且原范数有界。卷积乘上 $h$ 的 Fourier 变换，在联合谱上有 Gevrey 快降，乘 $(1+H_0)^{1/2}$ 后仍有相同阶，得到 (4)。

对 $i=1$，用支撑的共同余量，将窗先平移 $(-u_*,v_*,0)$，取 $0<u_*,v_*<1$。这样搬动的 $B(t)\Omega/t$ 与相应磁窗向量仍在楔标准实空间，前者按原范数趋于后者。对其实差 $w$，
$\|\Delta_W^{1/4}w\|^2=\langle w,Jw\rangle\le\|w\|^2$。
移回原来位置时，模中点将平移变为 $e^{-u_*H_0-v_*p}$，由[楔带中点的证明](../weakform/probe.md#两个模共轭)即可。故在 $E_0$ 中收敛，且 $p$ 尾甚至指数下降。两份 $E_0$ 范数亦均为 $O(t)$。

若 (1) 中第 $i$ 份有限，先把 (3) 的末次平移撤去。$i=0$ 时直接乘 $e^{ip}$。$i=1$ 时，$\Delta_W^{1/4}\xi$ 是 $\sum_j a_j C_{\rho_j}v_1(t_j)$ 乘 $e^{-p}$，模中点换元由有限和再按楔实空间的闭性传到极限。故可以先将 $p$ 截在任意给定正紧段，随后在该段上乘 $e^p$。不要求随截段移动有一致界。

因此每个 $j$ 上的向量
$$
       z_j=\frac1{a_j t_j}\,
                  P C_{\rho_j}^*
                        \sum_{l\ge1} a_l C_{\rho_l}v_i(t_l)
$$
属于 $\mathcal D$。确实在撤平移之前只用 $[c/\rho_j,C/\rho_j]$ 的 $p$ 段，随后用 (2)。主项为 $P v_i(t_j)/t_j$。$l>j$ 的尾部在 $E_0$ 范数至多
$$
             C'(a_j t_j)^{-1}\sum_{l>j}a_l t_l=o(1).
$$
$l<j$ 时，用 (2) 将 $P$ 移到该项的输入端，实际只取 $p\ge c\rho_l/\rho_j\ge c\,2^{2j-1}$。由 (4)，这些项的总误差至多
$$
             C'' j\,2^{j^3}\exp(-c''2^{(2j-1)/\sigma})=o(1).
$$
故 $z_j\to P\xi_i$ 于 $E_0$，应用前一节的图闭包结论，证得 (1)。
